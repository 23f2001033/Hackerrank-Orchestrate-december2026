"""Run the campaign-allocation agent and write output.csv.

Examples:
  python code/main.py                                  # all 500 scored cases -> output.csv at repo root
  python code/main.py --cases samples --run-id dev1    # the 37 worked samples -> code/runs/dev1/output_samples.csv
  python code/main.py --cases <case id>,<case id> --run-id try

A run is resumable: finished cases are stored in code/runs/<run-id>/cases/ and skipped on restart.
Changing the model or the prompt requires a new run id.

Repair pass (evaluator-driven): after the evaluator, the cases it fails can be rerun with the improved
agent and merged over the first pass. Later runs override earlier ones, case by case:
  python code/main.py --cases @code/runs/full-v1/repair_cases.txt --run-id repair-v2
  python code/main.py --assemble full-v1,repair-v2 --run-id final-v2      # -> output.csv
The assembled run records which run produced each case (run.json "case_source").
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")  # avoids OpenBLAS memory errors with worker threads
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from agent.config import OUTPUT_PATH, PROMPT_DIR, RUNS_DIR, TRACE_DIR  # noqa: E402
from agent.data import get_dataset  # noqa: E402
from agent.llm import LLMClient, UsageLog  # noqa: E402
from agent.loop import run_case  # noqa: E402
from agent.writer import hold_record, verify_csv, write_csv  # noqa: E402

DEFAULT_MODEL = "openai:gpt-6-luna"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--cases", default="scored", help="scored | samples | comma-separated case ids")
    ap.add_argument("--model", default=DEFAULT_MODEL, help="provider:model, e.g. gemini:gemini-3.5-flash")
    ap.add_argument("--run-id", default=None)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--max-turns", type=int, default=10)
    ap.add_argument("--reasoning", default="medium", help="reasoning effort for reasoning models (low|medium|high|none)")
    ap.add_argument("--output", default=None, help="CSV path (default: repo output.csv for scored runs)")
    ap.add_argument("--assemble", default=None, help="comma-separated run ids, later ones override earlier ones")
    args = ap.parse_args()

    ds = get_dataset()
    if args.assemble:
        return assemble([r.strip() for r in args.assemble.split(",") if r.strip()], args.run_id, ds, args.output)
    if args.cases.startswith("@"):
        case_ids = [c.strip() for c in Path(args.cases[1:]).read_text(encoding="utf-8").split() if c.strip()]
    elif args.cases == "scored":
        case_ids = ds.scored_case_ids()
    elif args.cases == "samples":
        case_ids = ds.sample_case_ids()
    else:
        case_ids = [c.strip() for c in args.cases.split(",") if c.strip()]
    prompt_hash = hashlib.sha256((PROMPT_DIR / "agent.md").read_bytes()).hexdigest()[:10]
    run_id = args.run_id or f"{args.cases if args.cases in ('scored', 'samples') else 'adhoc'}-{time.strftime('%Y%m%d-%H%M%S')}"
    run_dir = RUNS_DIR / run_id
    case_dir = run_dir / "cases"
    case_dir.mkdir(parents=True, exist_ok=True)
    manifest = run_dir / "run.json"
    reasoning = args.reasoning or None  # "none" is sent explicitly: some models reason by default
    meta = {"run_id": run_id, "model": args.model, "prompt_sha": prompt_hash, "cases": args.cases, "reasoning": reasoning}
    if manifest.is_file():
        old = json.loads(manifest.read_text(encoding="utf-8"))
        if (old["model"], old["prompt_sha"], old.get("reasoning")) != (args.model, prompt_hash, reasoning):
            print(f"run {run_id} was started with {old['model']} / prompt {old['prompt_sha']}; "
                  "use a new --run-id for a different model or prompt", file=sys.stderr)
            return 2
    else:
        manifest.write_text(json.dumps({**meta, "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
                                       indent=1), encoding="utf-8", newline="\n")

    client = LLMClient(usage=UsageLog(run_dir / "usage.jsonl", run_id))
    todo = [c for c in case_ids if not (case_dir / f"{c}.json").is_file()]
    print(f"run {run_id}: {len(case_ids)} cases, {len(todo)} to do, model {args.model}, prompt {prompt_hash}", flush=True)

    def work(cid: str) -> dict:
        t0 = time.time()
        for attempt in range(2):
            res = run_case(ds.case(cid), client, args.model, max_turns=args.max_turns,
                           trace_path=TRACE_DIR / run_id / f"{cid}.json", run_id=run_id, reasoning_effort=reasoning)
            if res["status"] != "llm_error" or "spend cap" in json.dumps(res):
                break
            res["retried"] = True
        res["seconds"] = round(time.time() - t0, 1)
        (case_dir / f"{cid}.json").write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8", newline="\n")
        return res

    done = 0
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        futures = {pool.submit(work, c): c for c in todo}
        for f in as_completed(futures):
            done += 1
            try:
                r = f.result()
                print(f"[{done}/{len(todo)}] {r['case_id']} {r['status']} turns={r['turns']} "
                      f"submits={r['submit_attempts']} in={r['usage']['input_tokens']} cached={r['usage'].get('cached_input_tokens', 0)} "
                      f"out={r['usage']['output_tokens']} ${r['usage'].get('cost_usd', 0):.4f} "
                      f"{r['seconds']}s", flush=True)
            except Exception as e:  # keep the run going; the case stays unfinished and can be resumed
                print(f"[{done}/{len(todo)}] {futures[f]} CRASH {type(e).__name__}: {e}", flush=True)

    rows, missing, failed = [], [], []
    for cid in case_ids:
        p = case_dir / f"{cid}.json"
        if not p.is_file():
            missing.append(cid)
            continue
        res = json.loads(p.read_text(encoding="utf-8"))
        plan = res.get("plan")
        if res.get("status") != "ok" or not plan:
            failed.append(cid)
            plan = hold_record(float(ds.requests.loc[cid, "budget_usd"]),
                               "No allocation: the agent did not complete a valid plan for this case, "
                               "so the full budget is held.")
        rows.append((cid, plan))
    if missing:
        print(f"{len(missing)} cases unfinished (rerun the same command to resume): {missing[:10]}")
        return 1
    out = Path(args.output) if args.output else (OUTPUT_PATH if args.cases == "scored" else run_dir / "output_samples.csv")
    write_csv(rows, out)
    problems = verify_csv(out, case_ids)
    print(f"wrote {out} ({len(rows)} rows); agent failures: {len(failed)} {failed[:10]}")
    print("contract check:", "OK" if not problems else problems[:10])
    return 0 if not problems else 3


def assemble(sources: list[str], run_id: str | None, ds, output: str | None) -> int:
    """Merge finished runs case by case (later runs override earlier ones) and write output.csv."""
    if not run_id:
        print("--assemble needs --run-id for the merged run", file=sys.stderr)
        return 2
    case_ids = ds.scored_case_ids()
    run_dir = RUNS_DIR / run_id
    if run_dir.exists():
        shutil.rmtree(run_dir)
    if (TRACE_DIR / run_id).exists():
        shutil.rmtree(TRACE_DIR / run_id)
    (run_dir / "cases").mkdir(parents=True)
    (TRACE_DIR / run_id).mkdir(parents=True)
    metas = {r: json.loads((RUNS_DIR / r / "run.json").read_text(encoding="utf-8")) for r in sources}
    source_of: dict[str, str] = {}
    for r in sources:
        for p in (RUNS_DIR / r / "cases").glob("*.json"):
            if p.stem in case_ids:
                source_of[p.stem] = r
    rows, missing, failed = [], [], []
    for cid in case_ids:
        r = source_of.get(cid)
        if r is None:
            missing.append(cid)
            continue
        res = json.loads((RUNS_DIR / r / "cases" / f"{cid}.json").read_text(encoding="utf-8"))
        res["source_run"] = r
        (run_dir / "cases" / f"{cid}.json").write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8", newline="\n")
        tr = TRACE_DIR / r / f"{cid}.json"
        if tr.is_file():
            shutil.copy2(tr, TRACE_DIR / run_id / f"{cid}.json")
        plan = res.get("plan")
        if res.get("status") != "ok" or not plan:
            failed.append(cid)
            plan = hold_record(float(ds.requests.loc[cid, "budget_usd"]),
                               "No allocation: the agent did not complete a valid plan for this case, "
                               "so the full budget is held.")
        rows.append((cid, plan))
    if missing:
        print(f"{len(missing)} cases missing from {sources}: {missing[:10]}")
        return 1
    counts = {r: sum(1 for v in source_of.values() if v == r) for r in sources}
    models = sorted({m["model"] for m in metas.values()})
    meta = {"run_id": run_id, "model": models[0] if len(models) == 1 else ",".join(models),
            "prompt_sha": "+".join(f"{r}:{metas[r]['prompt_sha']}" for r in sources if counts[r]),
            "reasoning": ",".join(sorted({str(m.get("reasoning")) for m in metas.values()})), "cases": "scored",
            "assembled_from": [{"run_id": r, "prompt_sha": metas[r]["prompt_sha"], "cases": counts[r]} for r in sources],
            "case_source": {c: source_of[c] for c in case_ids},
            "assembled": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    (run_dir / "run.json").write_text(json.dumps(meta, indent=1), encoding="utf-8", newline="\n")
    out = Path(output) if output else OUTPUT_PATH
    write_csv(rows, out)
    problems = verify_csv(out, case_ids)
    print(f"assembled {run_id} from {counts}; wrote {out} ({len(rows)} rows); agent failures: {len(failed)}")
    print("contract check:", "OK" if not problems else problems[:10])
    return 0 if not problems else 3


if __name__ == "__main__":
    sys.exit(main())
