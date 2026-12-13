"""Independent recomputation of the 37 published sample answers, straight from the SQLite tables.

Imports nothing from the agent or the evaluator. Rules (plain, no LLM):
  * a case sees its own scopes; deliveries with delivery_date <= as_of; reports with reported_on <= as_of
  * per delivery, the latest snapshot of the request's success_event and of its secondary_metric
  * per (ad, scope): spend, outcomes and secondary counts summed over its deliveries
  * metric rows for every delivered (ad, scope) pair in an eligible scope
  * allocation: fundable = confirmed outcomes > 0 and settled secondary meeting the limit; rank by the
    objective; fill each pair up to min(scope cap left, ad limit in force on as_of, budget left), whole dollars
It checks the dataset conventions the agent's prompt teaches, using the published answers as ground truth.

Usage: python code/evaluation/independent_gate.py
"""
from __future__ import annotations

import csv
import json
import math
import os
import sqlite3
import sys
from collections import defaultdict
from pathlib import Path

DATA = Path(os.environ.get("CAMPAIGN_DATASET_DIR", Path(__file__).resolve().parents[2] / "dataset"))
csv.field_size_limit(10**9)


def table(db: str, name: str) -> list[dict]:
    con = sqlite3.connect(DATA / db)
    con.row_factory = sqlite3.Row
    return [dict(r) for r in con.execute(f"select * from {name}")]


def num(x):
    return None if x in (None, "") else float(x)


def main() -> int:
    scopes, dels = table("case_scopes.sqlite", "case_scopes"), table("delivery_report.sqlite", "delivery_report")
    outs, secs = table("outcome_reports.sqlite", "outcome_reports"), table("secondary_reports.sqlite", "secondary_reports")
    lims = table("ad_limits.sqlite", "ad_limits")
    reqs = list(csv.DictReader(open(DATA / "sample_marketing_requests.csv", encoding="utf-8")))
    gold = {r["case_id"]: r for r in csv.DictReader(open(DATA / "sample_output.csv", encoding="utf-8"))}
    ok_alloc = ok_metric = rows_total = rows_ok = 0
    diffs = []
    for rq in reqs:
        cid, as_of, budget = rq["case_id"], rq["as_of"], float(rq["budget_usd"])
        sc = {s["scope_id"]: s for s in scopes if s["case_id"] == cid}
        dd = [d for d in dels if d["scope_id"] in sc and d["delivery_date"] <= as_of]
        pair = defaultdict(lambda: {"spend": 0.0, "out": 0.0, "out_pending": False, "num": 0.0, "den": 0.0, "sec_pending": False})
        for d in dd:
            p = pair[(d["ad_id"], d["scope_id"])]
            p["spend"] += d["spend_usd"] or 0.0
            o = sorted((r for r in outs if r["delivery_id"] == d["delivery_id"] and r["event"] == rq["success_event"]
                        and r["reported_on"] <= as_of), key=lambda r: r["reported_on"])
            if not o or o[-1]["count"] is None:
                p["out_pending"] = True
            else:
                p["out"] += o[-1]["count"]
            s = sorted((r for r in secs if r["delivery_id"] == d["delivery_id"] and r["metric"] == rq["secondary_metric"]
                        and r["reported_on"] <= as_of), key=lambda r: r["reported_on"])
            if not s or s[-1]["numerator"] is None:
                p["sec_pending"] = True
            else:
                p["num"] += s[-1]["numerator"]
                p["den"] += s[-1]["denominator"] or 0
        value = (num(rq["outcome_value_usd"]) or 0.0) - (num(rq["incentive_cost_usd"]) or 0.0)
        lim_pct, op = float(rq["secondary_limit_pct"]), rq["secondary_operator"]
        metrics, cands = {}, []
        for (ad, sid), p in pair.items():
            if not int(sc[sid]["eligible"] or 0):
                continue
            prim = None
            if not p["out_pending"]:
                if rq["objective"] == "cost_per_outcome":
                    prim = round(p["spend"] / p["out"], 2) if p["out"] else None
                elif rq["objective"] == "max_confirmed_outcomes":
                    prim = p["out"]
                else:
                    prim = round(p["out"] * value - p["spend"], 2)
            rate = None if p["sec_pending"] or not p["den"] else round(p["num"] / p["den"] * 100, 2)
            meets = None if rate is None else (rate <= lim_pct if op == "<=" else rate >= lim_pct)
            metrics[(ad, sid)] = (prim, rate, meets)
            if prim is not None and p["out"] > 0 and meets:
                key = {"cost_per_outcome": prim, "max_confirmed_outcomes": -prim}.get(rq["objective"], -prim / max(p["spend"], 1e-9))
                cands.append((key, ad, sid))
        left, scope_left, alloc = budget, {s: num(v["max_spend_usd"]) for s, v in sc.items()}, {}
        for _, ad, sid in sorted(cands):
            versions = sorted((l for l in lims if l["scope_id"] == sid and l["ad_id"] == ad and l["reported_on"] <= as_of
                               and l["effective_on"] <= as_of), key=lambda l: (l["effective_on"], l["reported_on"]))
            ad_cap = num(versions[-1]["max_spend_usd"]) if versions else math.inf
            cap = min(left, scope_left[sid] if scope_left[sid] is not None else math.inf, ad_cap)
            amt = math.floor(cap)
            if amt >= 1:
                alloc[(ad, sid)] = float(amt)
                left -= amt
                scope_left[sid] = (scope_left[sid] or 0) - amt if scope_left[sid] is not None else None
        g = gold[cid]
        galloc = {(a["ad_variant_id"], a["scope"]["scope_id"]): float(a["allocation_usd"]) for a in json.loads(g["allocations_json"])}
        gmet = {(m["ad_variant_id"], m["scope"]["scope_id"]): (m["primary"].get("value"), m["secondary"].get("value"),
                                                                 m["secondary"].get("meets_limit"))
                for m in json.loads(g["decision_metrics_json"])}
        a_ok = alloc == galloc
        bad_rows = []
        for k, gv in gmet.items():
            rows_total += 1
            mv = metrics.get(k)
            same = mv is not None and all((x is None and y is None) or (x is not None and y is not None and
                                          (abs(float(x) - float(y)) < 0.011 if not isinstance(x, bool) else x == y))
                                          for x, y in zip(mv, gv))
            rows_ok += same
            if not same:
                bad_rows.append(f"{k}: ours {mv} gold {gv}")
        extra = set(metrics) - set(gmet)
        m_ok = not bad_rows and not extra
        ok_alloc += a_ok
        ok_metric += m_ok
        if not (a_ok and m_ok):
            diffs.append(f"{cid}: alloc {'ok' if a_ok else f'ours {alloc} gold {galloc}'}; "
                         f"metric diffs {bad_rows[:3]} extra rows {sorted(extra)[:3]}")
    print(f"allocations {ok_alloc}/{len(reqs)}; cases with all metric rows matching {ok_metric}/{len(reqs)}; "
          f"metric rows matching {rows_ok}/{rows_total}")
    for d in diffs:
        print(" ", d)
    return 0


if __name__ == "__main__":
    sys.exit(main())
