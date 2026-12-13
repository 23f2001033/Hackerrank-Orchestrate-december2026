"""Evaluate a run: fact checks, LLM judge, twin-pair consistency and (for samples) the published answers.

Writes evaluation.md with one verdict per case. For the scored run it goes to
code/evaluation/evaluation.md; for other runs to code/runs/<run-id>/evaluation.md.

Usage:
  python code/evaluation/main.py --run-id full-v1                 # facts + judge
  python code/evaluation/main.py --run-id samples-v1 --no-judge   # facts (+ gold comparison) only
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent.config import CODE_DIR, PROMPT_DIR, RUNS_DIR, TRACE_DIR  # noqa: E402
from agent.data import get_dataset  # noqa: E402
from agent.llm import LLMClient, LLMError, UsageLog  # noqa: E402
from agent.tools import creative_text  # noqa: E402
from evaluation.facts import check_record  # noqa: E402

JUDGE_SCHEMA = {
    "type": "object", "additionalProperties": False,
    "properties": {
        **{axis: {"type": "object", "additionalProperties": False,
                  "properties": {"verdict": {"type": "string", "enum": ["pass", "warn", "fail"]},
                                 "reason": {"type": "string"}},
                  "required": ["verdict", "reason"]} for axis in ("evidence", "reasoning", "decision")},
        "overall": {"type": "string", "enum": ["pass", "warn", "fail"]},
        "outcome_type": {"type": "string", "enum": ["funded", "evidence_backed_hold", "agent_failure"]},
        "key_issue": {"type": "string"},
    },
    "required": ["evidence", "reasoning", "decision", "overall", "outcome_type", "key_issue"],
}
OUTPUT_KEYS = ("allocations", "unallocated_budget_usd", "decision_metrics", "creative_recommendations",
               "comparisons", "evidence_refs", "rationale")


def load_run(run_id: str) -> tuple[dict, dict]:
    run_dir = RUNS_DIR / run_id
    meta = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    results = {}
    for p in sorted((run_dir / "cases").glob("*.json")):
        r = json.loads(p.read_text(encoding="utf-8"))
        results[r["case_id"]] = r
    return meta, results


def trace_steps(run_id: str, case_id: str) -> str:
    p = TRACE_DIR / run_id / f"{case_id}.json"
    if not p.is_file():
        return "no trace"
    t = json.loads(p.read_text(encoding="utf-8"))
    tools = Counter(c["name"] for s in t["turns"] for c in s.get("tool_calls", []))
    return (f"{len(t['turns'])} turns; tools: " + ", ".join(f"{k}×{v}" for k, v in tools.items())
            + f"; submit attempts {t.get('submit_attempts')}; status {t.get('status')}")


def consulted_text(view, record: dict, trace_path: Path | None = None) -> str:
    """The creative and reference-delivery records behind the analyst's claims, as the agent's tools showed them."""
    blob = json.dumps(record, ensure_ascii=False)
    own = set(view.deliveries.delivery_id)
    parts = []
    for ad in sorted(set(re.findall(r"\bad_\d+\b", blob)), key=lambda x: int(x[3:]))[:10]:
        parts.append(creative_text(view, ad))
    for d in sorted(set(re.findall(r"\bdelivery_\d+\b", blob)) - own)[:6]:
        parts.append(view.reference_delivery_text(d))
    if trace_path is not None and trace_path.is_file():
        t = json.loads(trace_path.read_text(encoding="utf-8"))
        for s in t.get("turns", []):
            for c in s.get("tool_calls", []):
                if c.get("name") == "inspect_media":
                    parts.append(f"{c.get('result')}\n(asked: {c.get('arguments')})")
    return "\n\n".join(parts) if parts else "none"


def judge_case(client: LLMClient, model: str, view, result: dict, facts: dict,
               trace_path: Path | None = None) -> dict:
    plan = result.get("plan") or {}
    record = {k: plan.get(k) for k in OUTPUT_KEYS}
    extra = {k: plan.get(k) for k in ("constraints", "decision_status", "hold_reason")}
    user = (f"# Request\n{view.request_text()}\n\n# Brief\n{view.brief_text()}\n\n# {view.evidence_text()}\n\n"
            f"# Analyst record\n{json.dumps(record, ensure_ascii=False)}\n\n"
            f"# Analyst's constraint list and status\n{json.dumps(extra, ensure_ascii=False)}\n\n"
            f"# Records the analyst consulted through tools (creative descriptions, reference deliveries)\n"
            f"{consulted_text(view, record, trace_path)}\n\n"
            f"# Fact-check findings\nerrors: {facts['errors']}\nflags: {facts['flags']}\nnotes: {facts['notes']}")
    msgs = [{"role": "system", "content": (PROMPT_DIR / "judge.md").read_text(encoding="utf-8")},
            {"role": "user", "content": user}]
    r = client.chat(model, msgs, max_tokens=6000, reasoning_effort="low",
                    response_format={"type": "json_schema", "json_schema": {"name": "verdict", "schema": JUDGE_SCHEMA,
                                                                            "strict": True}},
                    meta={"case_id": view.case_id, "role": "judge"})
    return json.loads(r["message"]["content"])


def twin_report(ds, results: dict) -> tuple[list[str], dict]:
    """Pairs of cases with identical request fields (strict) or identical question (loose)."""
    req = ds.requests.loc[[c for c in results if c in ds.requests.index]]
    cols = [c for c in req.columns if c not in ("_kind",)]
    lines, by_case = [], {}
    for label, keys in (("strict", cols), ("loose", ["question"])):
        groups = req.reset_index().groupby(keys)["case_id"].apply(list)
        pairs = [g for g in groups if len(g) == 2]
        same = 0
        for a, b in pairs:
            pa = json.dumps((results[a].get("plan") or {}).get("allocations"), sort_keys=True)
            pb = json.dumps((results[b].get("plan") or {}).get("allocations"), sort_keys=True)
            if pa == pb:
                same += 1
            if label == "strict":
                by_case[a], by_case[b] = (b, pa == pb), (a, pa == pb)
        lines.append(f"- {label} twin pairs: {len(pairs)}; identical allocations in {same}, different in {len(pairs) - same}")
    return lines, by_case


def residual_risk(verdicts: dict, results: dict, case_ids: list[str]) -> list[str]:
    """Accepted risks: every WARN with its reason, plus the documented judge corrections and gate misses."""
    if not verdicts:
        return []
    out = ["", "## Residual risk", "",
           f"Final: {sum(v.get('overall') == 'pass' for v in verdicts.values())} pass / "
           f"{sum(v.get('overall') == 'warn' for v in verdicts.values())} warn / "
           f"{sum(v.get('overall') == 'fail' for v in verdicts.values())} fail; agent status "
           f"{sum(r.get('status') == 'ok' for r in results.values())}/{len(results)} ok. "
           "WARN cases were re-judged by a second model family (see cross_judge.md); a stricter grader could still "
           "flip some of them. Accepted risk.", "", "### WARN cases", ""]
    for cid in case_ids:
        v = verdicts.get(cid, {})
        if v.get("overall") == "warn":
            out.append(f"- {cid}: {(v.get('key_issue') or '').strip()}")
    notes = Path(__file__).resolve().parent / "judge_corrections.md"
    if notes.is_file():
        out += ["", notes.read_text(encoding="utf-8").strip()]
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--judge-model", default="openai:gpt-6-luna")
    ap.add_argument("--no-judge", action="store_true")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default=None)
    ap.add_argument("--gate-run", default=None, help="sample run with the same agent setup, compared with the published answers")
    args = ap.parse_args()

    ds = get_dataset()
    meta, results = load_run(args.run_id)
    run_dir = RUNS_DIR / args.run_id
    client = LLMClient(usage=UsageLog(run_dir / "judge_usage.jsonl", args.run_id))
    case_ids = sorted(results, key=lambda c: int(c.split("_")[1]))

    facts = {cid: check_record(ds.case(cid), results[cid].get("plan") or {}) for cid in case_ids}
    verdicts: dict[str, dict] = {}
    if not args.no_judge:
        def work(cid):
            if results[cid].get("status") != "ok":
                return cid, {"overall": "fail", "outcome_type": "agent_failure",
                             "key_issue": f"agent status {results[cid].get('status')}: {results[cid].get('last_errors')}",
                             **{a: {"verdict": "fail", "reason": "no valid record"} for a in ("evidence", "reasoning", "decision")}}
            try:
                return cid, judge_case(client, args.judge_model, ds.case(cid), results[cid], facts[cid],
                                       TRACE_DIR / args.run_id / f"{cid}.json")
            except (LLMError, json.JSONDecodeError) as e:
                return cid, {"overall": "unjudged", "key_issue": f"judge error: {e}"}
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            verdicts = dict(pool.map(work, case_ids))

    gold_lines = []
    samples_csv = run_dir / "output_samples.csv"
    if samples_csv.is_file():
        from evaluation.gold import compare
        rows = compare(samples_csv)
        gold = {r["case_id"]: r for r in rows}
        gold_lines = [f"- allocations match the published answer: {sum(r['alloc_match'] for r in rows)}/{len(rows)}",
                      f"- metric rows match: {sum(r['metrics_match'] for r in rows)}/{len(rows)}"]
    else:
        gold = {}
    twin_lines, twins = twin_report(ds, results)
    gate_lines = []
    for gate in [g for g in (args.gate_run or "").split(",") if g]:
        if not (RUNS_DIR / gate / "output_samples.csv").is_file():
            continue
        from evaluation.gold import compare
        gmeta = json.loads((RUNS_DIR / gate / "run.json").read_text(encoding="utf-8"))
        grows = compare(RUNS_DIR / gate / "output_samples.csv")
        if not gate_lines:
            gate_lines = ["", "## Sample gate (published answers)", ""]
        gate_lines += [f"Run `{gate}`: model `{gmeta['model']}`, reasoning {gmeta.get('reasoning')}, "
                       f"prompt `{gmeta['prompt_sha']}`.",
                       f"- allocations match: {sum(r['alloc_match'] for r in grows)}/{len(grows)}",
                       f"- metric rows match: {sum(r['metrics_match'] for r in grows)}/{len(grows)}",
                       *[f"- {r['case_id']} differs" for r in grows if not (r['alloc_match'] and r['metrics_match'])], ""]

    overall = Counter(v.get("overall", "n/a") for v in verdicts.values())
    outcome = Counter(v.get("outcome_type", "n/a") for v in verdicts.values())
    status = Counter(r.get("status") for r in results.values())
    flagged = sum(1 for f in facts.values() if f["flags"] or f["errors"])
    md = [f"# Evaluation: run `{args.run_id}`", "",
          f"Agent model `{meta['model']}` (reasoning {meta.get('reasoning')}), prompt `{meta['prompt_sha']}`; "
          f"judge `{args.judge_model if not args.no_judge else 'not run'}`.", "",
          *([("Assembled run: " + "; ".join(f"`{a['run_id']}` (prompt `{a['prompt_sha']}`) supplies {a['cases']} cases"
                                           for a in meta["assembled_from"])
              + ". The repair pass reran every case the evaluator failed on the first pass with the improved agent; "
                "each case below names its source run."), ""] if meta.get("assembled_from") else []),
          "## How cases are reviewed", "",
          "1. **Contract checks** (same rules as the agent's submit step): fields, IDs, budget sum, caps, eligibility.",
          "2. **Fact checks**: every reported metric is recomputed from the visible records; each allocation is checked "
          "against eligibility, the scope cap, the ad limit in force on `as_of`, confirmed outcomes and the secondary "
          "limit; every citation must exist and predate the cutoff. Differences are flags for the judge, not overrides.",
          "3. **LLM judge** scores evidence, reasoning and decision with the fact-check findings in view and separates "
          "evidence-backed holds from agent failures.",
          "4. **Twin pairs**: cases with identical request text but different evidence are compared.", "",
          "## Summary", "",
          f"- cases: {len(case_ids)}; agent status: {dict(status)}",
          f"- cases with fact-check flags or errors: {flagged}",
          f"- judge overall: {dict(overall)}" if verdicts else "- judge: not run",
          f"- outcome types: {dict(outcome)}" if verdicts else "",
          *gold_lines, *twin_lines, *gate_lines, *residual_risk(verdicts, results, case_ids), "", "## Verdict per case", ""]
    for cid in case_ids:
        v, f, res = verdicts.get(cid, {}), facts[cid], results[cid]
        plan = res.get("plan") or {}
        md.append(f"### {cid}: {v.get('overall', 'facts-only').upper()}")
        if v:
            md.append(f"- outcome: {v.get('outcome_type')}; decision status by agent: {plan.get('decision_status')}")
            for axis in ("evidence", "reasoning", "decision"):
                if isinstance(v.get(axis), dict):
                    md.append(f"- {axis}: **{v[axis]['verdict']}**: {v[axis]['reason']}")
            if v.get("key_issue"):
                md.append(f"- key issue: {v['key_issue']}")
        if res.get("source_run"):
            md.append(f"- source run: {res['source_run']}")
        md.append(f"- steps: {trace_steps(args.run_id, cid)}")
        md.append(f"- facts: {'; '.join(f['notes'])}" + (f"; errors: {f['errors'][:3]}" if f["errors"] else ""))
        for fl in f["flags"][:4]:
            md.append(f"  - flag: {fl}")
        if cid in gold:
            g = gold[cid]
            md.append(f"- published answer: allocation {'matches' if g['alloc_match'] else 'differs'}, "
                      f"metrics {'match' if g['metrics_match'] else 'differ'}")
        if cid in twins:
            md.append(f"- twin {twins[cid][0]}: allocation {'identical' if twins[cid][1] else 'different'}")
        md.append("")
    out = Path(args.out) if args.out else (CODE_DIR / "evaluation" / "evaluation.md" if meta["cases"] == "scored"
                                           else run_dir / "evaluation.md")
    out.write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    (run_dir / "verdicts.json").write_text(json.dumps({"verdicts": verdicts, "facts": facts}, ensure_ascii=False,
                                                      indent=1), encoding="utf-8", newline="\n")
    print(f"wrote {out}; overall {dict(overall)}; flagged {flagged}/{len(case_ids)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
