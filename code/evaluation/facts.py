"""Fact checks for one allocation record, recomputed independently from the tables.

These checks do not decide anything for the agent. They give the judge and evaluation.md
objective findings: does a reported metric match a plain recomputation from the visible records,
is money placed only in eligible scopes within the caps and the ad limit in force, does every
citation exist and predate the cutoff. A mismatch is a flag for review, not automatically an error:
some measurement definitions (signed reviews, placeholders) are meant to override the plain reading,
and the judge weighs that.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent.data import CaseView  # noqa: E402
from agent.validate import check_plan, limit_in_force  # noqa: E402


def _nan(v) -> bool:
    return v is None or (isinstance(v, float) and math.isnan(v))


def plain_metrics(view: CaseView) -> dict[tuple[str, str], dict]:
    """Plain recomputation per (ad, scope): latest visible qualifying snapshot per delivery, pooled."""
    r = view.request
    out = {}
    for (ad, sc), d in view.deliveries.groupby(["ad_id", "scope_id"]):
        ids = set(d.delivery_id)
        o = view.outcomes[view.outcomes.delivery_id.isin(ids) & (view.outcomes.event == r["success_event"])]
        o = o.sort_values("reported_on").groupby("delivery_id").tail(1)
        x = view.secondary[view.secondary.delivery_id.isin(ids) & (view.secondary.metric == r["secondary_metric"])]
        x = x.sort_values("reported_on").groupby("delivery_id").tail(1)
        spend = round(float(d.spend_usd.sum()), 2)
        pending_o = len(o) < len(ids) or o["count"].isna().any()
        cnt = None if pending_o or o.empty else float(o["count"].sum())
        pending_x = len(x) < len(ids) or x.numerator.isna().any() or x.denominator.isna().any()
        rate = None
        if not pending_x and not x.empty and float(x.denominator.sum()) > 0:
            rate = round(100 * float(x.numerator.sum()) / float(x.denominator.sum()), 2)
        out[(ad, sc)] = {"spend": spend, "outcomes": cnt, "rate": rate,
                         "outcome_reports": list(o.report_id), "secondary_reports": list(x.report_id)}
    return out


def check_record(view: CaseView, plan: dict) -> dict:
    """Return {'errors': [...], 'flags': [...], 'notes': [...]} for one case."""
    errors, warnings = check_plan(view, plan)
    flags, notes = list(warnings), []
    r = view.request
    objective = r["objective"]
    plain = plain_metrics(view)
    eligible = {s for s, e in zip(view.scopes.scope_id, view.scopes.eligible) if str(e) in ("1", "1.0")}

    # metric rows vs plain recomputation
    reported = {}
    for m in plan.get("decision_metrics") or []:
        if not isinstance(m, dict):
            continue
        key = (m.get("ad_variant_id"), (m.get("scope") or {}).get("scope_id") if isinstance(m.get("scope"), dict) else None)
        reported[key] = m
        p = plain.get(key)
        if p is None:
            continue
        prim = (m.get("primary") or {}).get("value")
        sec = (m.get("secondary") or {}).get("value")
        exp = None
        if p["outcomes"] is not None:
            if objective == "cost_per_outcome" and p["outcomes"] > 0:
                exp = round(p["spend"] / p["outcomes"], 2)
            elif objective == "max_confirmed_outcomes":
                exp = p["outcomes"]
            elif objective == "net_value" and r.get("outcome_value_usd") not in ("", None):
                inc = float(r["incentive_cost_usd"]) if r.get("incentive_cost_usd") not in ("", None) else 0.0
                exp = round(p["outcomes"] * (float(r["outcome_value_usd"]) - inc) - p["spend"], 2)
        if exp is not None and prim is not None and abs(float(prim) - exp) > 0.011:
            flags.append(f"{key[0]}@{key[1]}: primary {prim} differs from plain recomputation {exp} "
                         f"(latest visible {r['success_event']} = {p['outcomes']}, spend {p['spend']})")
        if p["rate"] is not None and sec is not None and abs(float(sec) - p["rate"]) > 0.011:
            flags.append(f"{key[0]}@{key[1]}: secondary {sec} differs from plain recomputation {p['rate']}")
    missing = [k for k in plain if k[1] in eligible and k not in reported]
    if missing:
        flags.append(f"no metric row for delivered eligible pairs: {missing[:6]}")

    # allocations
    budget = float(r["budget_usd"])
    for a in plan.get("allocations") or []:
        if not isinstance(a, dict) or not isinstance(a.get("scope"), dict):
            continue
        key = (a.get("ad_variant_id"), a["scope"].get("scope_id"))
        amt = float(a.get("allocation_usd") or 0)
        lim = limit_in_force(view, *key)
        if lim and lim["max_spend_usd"] is not None and amt > lim["max_spend_usd"] + 1e-6:
            flags.append(f"{key[0]}@{key[1]}: ${amt:g} exceeds the ad limit in force {lim['limit_id']} "
                         f"(${lim['max_spend_usd']:g}, effective {lim['effective_on']})")
        p = plain.get(key)
        if p is None:
            notes.append(f"{key[0]}@{key[1]}: funded without delivery history in this scope")
        else:
            if p["outcomes"] in (None, 0):
                flags.append(f"{key[0]}@{key[1]}: funded but plain recomputation shows no confirmed outcomes")
            op, limv = r["secondary_operator"], float(r["secondary_limit_pct"])
            if p["rate"] is None:
                flags.append(f"{key[0]}@{key[1]}: funded but its secondary metric is pending or missing")
            elif (op == "<=" and p["rate"] > limv) or (op == ">=" and p["rate"] < limv):
                flags.append(f"{key[0]}@{key[1]}: funded but secondary {p['rate']} fails {op} {limv}")
    total = sum(float(a.get("allocation_usd") or 0) for a in plan.get("allocations") or [] if isinstance(a, dict))
    notes.append(f"allocated ${total:g} of ${budget:g}; unallocated ${plan.get('unallocated_budget_usd')}")
    return {"errors": errors, "flags": flags, "notes": notes}
