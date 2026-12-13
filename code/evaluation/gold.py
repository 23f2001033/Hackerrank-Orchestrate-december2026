"""Compare agent output on the worked samples with the published sample_output.csv.

Used as the development gate: every mismatch must be explained before the full run.
Usage: python code/evaluation/gold.py <path to output_samples.csv>
"""
from __future__ import annotations

import json
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent.config import DATASET_DIR  # noqa: E402


def _alloc(cell: str) -> dict:
    return {(a["ad_variant_id"], a["scope"]["scope_id"]): float(a["allocation_usd"]) for a in json.loads(cell)}


def _metrics(cell: str) -> dict:
    out = {}
    for m in json.loads(cell):
        key = (m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id"))
        out[key] = ((m.get("primary") or {}).get("value"), (m.get("secondary") or {}).get("value"),
                    (m.get("secondary") or {}).get("meets_limit"))
    return out


def _close(a, b) -> bool:
    if a is None or b is None:
        return a is None and b is None
    try:
        return abs(float(a) - float(b)) <= 0.011
    except (TypeError, ValueError):
        return a == b


def compare(pred_csv: Path, gold_csv: Path = DATASET_DIR / "sample_output.csv") -> list[dict]:
    pred = pd.read_csv(pred_csv, dtype=str, keep_default_na=False).set_index("case_id")
    gold = pd.read_csv(gold_csv, dtype=str, keep_default_na=False).set_index("case_id")
    rows = []
    for cid in pred.index:
        if cid not in gold.index:
            continue
        pa, ga = _alloc(pred.loc[cid, "allocations_json"]), _alloc(gold.loc[cid, "allocations_json"])
        pm, gm = _metrics(pred.loc[cid, "decision_metrics_json"]), _metrics(gold.loc[cid, "decision_metrics_json"])
        metric_diffs = []
        for k, gv in gm.items():
            pv = pm.get(k)
            if pv is None:
                metric_diffs.append(f"{k[0]}@{k[1]} missing")
            elif not (_close(pv[0], gv[0]) and _close(pv[1], gv[1]) and pv[2] == gv[2]):
                metric_diffs.append(f"{k[0]}@{k[1]} pred={pv} gold={gv}")
        rows.append({
            "case_id": cid,
            "alloc_match": pa == ga,
            "unalloc_pred": pred.loc[cid, "unallocated_budget_usd"], "unalloc_gold": gold.loc[cid, "unallocated_budget_usd"],
            "alloc_pred": pa, "alloc_gold": ga,
            "metrics_match": not metric_diffs, "metric_diffs": metric_diffs,
            "extra_metric_rows": len(set(pm) - set(gm)),
        })
    return rows


def main() -> None:
    rows = compare(Path(sys.argv[1]))
    ok_a = sum(r["alloc_match"] for r in rows)
    ok_m = sum(r["metrics_match"] for r in rows)
    print(f"allocations match: {ok_a}/{len(rows)}   metrics match: {ok_m}/{len(rows)}")
    for r in rows:
        if not (r["alloc_match"] and r["metrics_match"]):
            print(f"\n{r['case_id']}: alloc_match={r['alloc_match']} metrics_match={r['metrics_match']}")
            if not r["alloc_match"]:
                print(f"  pred {r['alloc_pred']} unalloc {r['unalloc_pred']}\n  gold {r['alloc_gold']} unalloc {r['unalloc_gold']}")
            for d in r["metric_diffs"][:6]:
                print("  ", d)


if __name__ == "__main__":
    main()
