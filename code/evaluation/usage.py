"""Build usage_report.md from the usage logs of a run (agent + judge) and the creative catalogue.

Usage: python code/evaluation/usage.py --run-id full-v1 [--out code/evaluation/usage_report.md]
"""
from __future__ import annotations

import argparse
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent.config import CODE_DIR, RUNS_DIR  # noqa: E402
from agent.llm import PRICES, call_cost  # noqa: E402


def read(path: Path) -> list[dict]:
    if not path.is_file():
        return []
    return [json.loads(l) for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]


def table(records: list[dict], title: str, n_cases: int | None) -> list[str]:
    agg = defaultdict(lambda: {"calls": 0, "cache_hits": 0, "in": 0, "cached_in": 0, "out": 0, "reasoning": 0, "usd": 0.0})
    for r in records:
        if r.get("error"):
            continue
        k = (r.get("role", "?"), r["provider"], r["model"])
        a = agg[k]
        a["calls"] += 1
        a["cache_hits"] += 1 if r.get("cached") else 0
        a["in"] += r.get("input_tokens", 0) or 0
        a["cached_in"] += r.get("cached_input_tokens", 0) or 0
        a["out"] += r.get("output_tokens", 0) or 0
        a["reasoning"] += r.get("reasoning_tokens", 0) or 0
        if not r.get("cached"):  # a replay from the local cache was not billed again
            a["usd"] += r.get("cost_usd") if r.get("cost_usd") is not None else call_cost(f"{r['provider']}:{r['model']}", r)
    lines = [f"### {title}", "",
             "| role | provider | model | calls | replayed from cache | input tokens | of which cached | output tokens | of which reasoning | cost USD |",
             "|---|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    tot = {"calls": 0, "in": 0, "out": 0, "usd": 0.0}
    for (role, prov, model), a in sorted(agg.items()):
        lines.append(f"| {role} | {prov} | {model} | {a['calls']} | {a['cache_hits']} | {a['in']:,} | {a['cached_in']:,} | "
                     f"{a['out']:,} | {a['reasoning']:,} | {a['usd']:.4f} |")
        for k in ("calls", "in", "out"):
            tot[k] += a[k]
        tot["usd"] += a["usd"]
    lines.append(f"| **total** | | | {tot['calls']} | | {tot['in']:,} | | {tot['out']:,} | | **{tot['usd']:.4f}** |")
    if n_cases:
        lines += ["", f"Per request (n={n_cases}): {tot['calls'] / n_cases:.2f} calls, {tot['in'] / n_cases:,.0f} input tokens, "
                      f"{tot['out'] / n_cases:,.0f} output tokens, ${tot['usd'] / n_cases:.5f}."]
    return lines + [""]


def billed(records: list[dict]) -> tuple[int, int, int, float]:
    calls = ins = outs = 0
    usd = 0.0
    for r in records:
        if r.get("error"):
            continue
        calls += 1
        ins += r.get("input_tokens", 0) or 0
        outs += r.get("output_tokens", 0) or 0
        if not r.get("cached"):
            usd += r.get("cost_usd") if r.get("cost_usd") is not None else call_cost(f"{r['provider']}:{r['model']}", r)
    return calls, ins, outs, usd


def assembled_report(run_id: str, meta: dict, n: int, final_judge: list[dict], catalogue: list[dict],
                     verify_runs: list[str] = ()) -> list[str]:
    """Usage for a first pass plus evaluator-driven repair passes that together produced output.csv."""
    parts = []
    md = [f"# Token usage and cost: run `{run_id}`", "",
          f"`output.csv` ({n} requests) was produced by a full first pass and an evaluator-driven repair pass, merged "
          "case by case (`code/main.py --assemble`). Every model call made for these runs is counted below, including "
          "first-pass answers that the repair pass later replaced and every evaluator run. Costs use the official "
          "per-1M-token rates in `code/agent/llm.py` (input, cached input, output); free-tier Gemini calls cost $0.", "",
          "Prices used: " + "; ".join(f"`{k}` ${v[0]}/${v[1]}/${v[2]}" for k, v in PRICES.items()) + ".", "",
          "| run | prompt | cases run | cases in output.csv |", "|---|---|---:|---:|"]
    for src in meta["assembled_from"]:
        ran = len(list((RUNS_DIR / src["run_id"] / "cases").glob("*.json")))
        md.append(f"| `{src['run_id']}` | `{src['prompt_sha']}` | {ran} | {src['cases']} |")
    md.append("")
    for src in meta["assembled_from"]:
        r = src["run_id"]
        ran = len(list((RUNS_DIR / r / "cases").glob("*.json")))
        recs = read(RUNS_DIR / r / "usage.jsonl")
        parts.append(recs)
        md += table(recs, f"Agent pass `{r}` (agent loop; role `vision` = inspect_media calls)", ran)
        jrecs = read(RUNS_DIR / r / "judge_usage.jsonl")
        if jrecs:
            parts.append(jrecs)
            md += table(jrecs, f"Evaluator runs on `{r}` (LLM judge; every judging pass, including the scan "
                               "that selected the repair cases)", None)
    parts.append(final_judge)
    md += table(final_judge, f"Evaluator on the merged run `{run_id}` (unchanged records replay from cache at no cost)", n)
    md += table(catalogue, "Creative catalogue (built once before the run; Gemini free tier)", None)
    tot = [billed(p) for p in parts]
    calls, ins, outs, usd = (sum(t[i] for t in tot) for i in range(4))
    md += ["### Overall (agent + evaluator, all passes)", "",
           f"- model calls: {calls:,}; input tokens: {ins:,}; output tokens: {outs:,}; total tokens: {ins + outs:,}",
           f"- estimated total cost: ${usd:.4f}",
           f"- per request (n={n}): {calls / n:.2f} calls, {(ins + outs) / n:,.0f} tokens, ${usd / n:.5f}", "",
           "Calls marked as replayed from cache were answered from the local response cache; their tokens are "
           "listed from the original call and were billed once."]
    if verify_runs:
        md += ["", "### Verification runs (not part of output.csv)", "",
               "Sample gates against the published answers and bounded re-checks of the live prompt. They produced no "
               "output.csv row and are totalled separately.", "",
               "| run | prompt | cases | calls | input tokens | output tokens | cost |", "|---|---|---|---:|---:|---:|---:|"]
        vt = [0, 0, 0, 0.0]
        for r in verify_runs:
            vmeta = json.loads((RUNS_DIR / r / "run.json").read_text(encoding="utf-8"))
            c, i, o, u = billed(read(RUNS_DIR / r / "usage.jsonl"))
            vt = [vt[0] + c, vt[1] + i, vt[2] + o, vt[3] + u]
            md.append(f"| `{r}` | `{vmeta['prompt_sha']}` | {vmeta['cases']} | {c:,} | {i:,} | {o:,} | ${u:.4f} |")
        md += [f"| **total** | | | {vt[0]:,} | {vt[1]:,} | {vt[2]:,} | ${vt[3]:.4f} |", "",
               f"- all spend, output.csv runs plus verification runs: ${usd + vt[3]:.4f}"]
        ledger = CODE_DIR / ".cache" / "spend_ledger.jsonl"
        if ledger.is_file():
            spent = sum(json.loads(line).get("usd", 0) for line in ledger.read_text(encoding="utf-8").splitlines() if line.strip())
            md.append(f"- every paid call of the challenge, including earlier tuning and pilot runs not listed above "
                      f"(local spend ledger, guarded by a hard cap): ${spent:.4f}")
    return md


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--out", default=None)
    ap.add_argument("--verify-runs", default="", help="comma-separated gate/check runs listed separately")
    args = ap.parse_args()
    run_dir = RUNS_DIR / args.run_id
    meta = json.loads((run_dir / "run.json").read_text(encoding="utf-8"))
    n = len(list((run_dir / "cases").glob("*.json")))
    agent = read(run_dir / "usage.jsonl")
    judge = read(run_dir / "judge_usage.jsonl")
    catalogue = read(RUNS_DIR / "catalogue" / "usage.jsonl")
    if meta.get("assembled_from"):
        md = assembled_report(args.run_id, meta, n, judge, catalogue,
                              [r for r in args.verify_runs.split(",") if r and (RUNS_DIR / r / "run.json").is_file()])
        out = Path(args.out) if args.out else CODE_DIR / "evaluation" / "usage_report.md"
        out.write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
        print("wrote", out)
        return
    md = [f"# Token usage and cost: run `{args.run_id}`", "",
          f"This report covers the full-dataset run that produced the submitted output.csv ({n} requests), "
          f"its evaluation, and the one-time creative catalogue the agent reads. Agent model `{meta['model']}` "
          f"with reasoning effort `{meta.get('reasoning')}`. Costs use the official per-1M-token rates in "
          "`code/agent/llm.py` (input, cached input, output); free-tier Groq and Gemini calls cost $0.", "",
          "Prices used: " + "; ".join(f"`{k}` ${v[0]}/${v[1]}/${v[2]}" for k, v in PRICES.items()) + ".", "",
          *table(agent, "Agent (per-case tool loop)", n),
          *table(judge, "Evaluator (LLM judge, one call per case)", n),
          *table(catalogue, "Creative catalogue (built once before the run; Gemini free tier)", None),
          "Calls marked as replayed from cache were answered from the local response cache (for example after a "
          "resumed crash); their tokens are listed from the original call and were billed once."]
    out = Path(args.out) if args.out else (CODE_DIR / "evaluation" / "usage_report.md" if meta["cases"] == "scored"
                                           else run_dir / "usage_report.md")
    out.write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    print("wrote", out)


if __name__ == "__main__":
    main()
