"""Format and consistency checks for one allocation record.

These checks never choose an answer. They report problems (errors must be fixed, warnings
should be reviewed) and the agent decides how to fix them. The same checks run again in the
evaluator and before output.csv is written.
"""
from __future__ import annotations

import math
import re

from .data import CaseView

STATUSES = {"confirmed", "pending", "unavailable", "partial_window", "projected"}
OUTPUT_FIELDS = ["allocations", "unallocated_budget_usd", "decision_metrics", "creative_recommendations",
                 "comparisons", "evidence_refs", "rationale"]
ID_RE = re.compile(r"^(case|scope|delivery|outcome-report|secondary-report|ad-limit|ab-test|arm|video-segment|ad|campaign)_[0-9]+$")


def _num(v) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def known_ids(view: CaseView) -> set[str]:
    ids = {view.case_id, view.request["campaign_id"]}
    ids |= set(view.scopes.scope_id) | set(view.deliveries.delivery_id) | set(view.outcomes.report_id)
    ids |= set(view.secondary.report_id) | set(view.limits.limit_id) | set(view.ads.ad_id)
    ids |= set(view.ab.comparison_id) | set(view.ab.arm_id) | set(view.segments.segment_report_id)
    return ids


def reference_ids(view: CaseView) -> set[str]:
    """IDs reachable through deliveries named in the question (own archive or peer records)."""
    t, out = view.ds.t, set()
    p = view.peer_frames()
    for name, col in (("scopes", "scope_id"), ("deliveries", "delivery_id"), ("ads", "ad_id"),
                      ("outcomes", "report_id"), ("secondary", "report_id"), ("segments", "segment_report_id")):
        out |= set(p[name][col])
    for d in set(re.findall(r"delivery_\d+", view.request.get("question", ""))):
        text = view.reference_delivery_text(d)
        if text.startswith("REFERENCE"):
            out |= set(re.findall(r"\b(?:scope|delivery|outcome-report|secondary-report|ad|video-segment)_\d+\b", text))
    return out


def _scope_id(obj) -> str | None:
    sc = obj.get("scope") if isinstance(obj, dict) else None
    return sc.get("scope_id") if isinstance(sc, dict) else None


def limit_in_force(view: CaseView, ad: str, scope: str) -> dict | None:
    """Latest ad-limit version effective on or before as_of (rows published after as_of are not visible)."""
    L = view.limits[(view.limits.ad_id == ad) & (view.limits.scope_id == scope) & (view.limits.effective_on <= view.as_of)]
    if L.empty:
        return None
    row = L.sort_values(["effective_on", "reported_on"]).iloc[-1]
    cap = row.max_spend_usd
    return {"limit_id": row.limit_id, "effective_on": row.effective_on,
            "max_spend_usd": None if cap is None or (isinstance(cap, float) and math.isnan(cap)) else float(cap)}


def review_points(view: CaseView, plan: dict) -> list[str]:
    """Things worth a second look before accepting; the agent may change the plan or explain why not."""
    notes = []
    try:
        allocs = [a for a in plan.get("allocations") or [] if isinstance(a, dict) and isinstance(a.get("scope"), dict)]
        un = float(plan.get("unallocated_budget_usd") or 0)
        scopes = view.scopes.set_index("scope_id")
        per_scope: dict[str, float] = {}
        for a in allocs:
            per_scope[a["scope"]["scope_id"]] = per_scope.get(a["scope"]["scope_id"], 0) + float(a.get("allocation_usd") or 0)
        for a in allocs:
            ad, sc, amt = a.get("ad_variant_id"), a["scope"]["scope_id"], float(a.get("allocation_usd") or 0)
            if sc not in scopes.index:
                continue
            cap = scopes.loc[sc, "max_spend_usd"]
            scope_room = float("inf") if cap is None or (isinstance(cap, float) and math.isnan(cap)) else float(cap) - per_scope[sc]
            lim = limit_in_force(view, ad, sc)
            ad_room = float("inf") if not lim or lim["max_spend_usd"] is None else lim["max_spend_usd"] - amt
            room = min(scope_room, ad_room, un)
            if room >= 1:
                notes.append(f"{ad} in {sc} is funded with ${amt:g}, yet ${room:g} more fits under its scope cap, the ad "
                             f"limit in force and the unallocated budget. Past spend is not a limit. Either raise it, or "
                             f"keep it and state the specific evidence-based reason in hold_reason.")
    except Exception:
        pass
    notes += _self_consistency(view, plan)
    return notes


def _self_consistency(view: CaseView, plan: dict) -> list[str]:
    """Compare the allocation with the agent's own candidate table (its own claims, not ours)."""
    notes = []
    try:
        lower_better = view.request["objective"] == "cost_per_outcome"
        cands = [c for c in plan.get("candidates") or [] if isinstance(c, dict)]
        funded = {(a.get("ad_variant_id"), _scope_id(a)) for a in plan.get("allocations") or [] if isinstance(a, dict)}
        fundable = [c for c in cands if c.get("fundable") is True and isinstance(c.get("primary_value"), (int, float))]
        if not funded and fundable:
            names = ", ".join(f"{c.get('ad_variant_id')}@{c.get('scope_id')}" for c in fundable[:6])
            notes.append(f"Your candidate table marks {names} as fundable, but nothing is allocated. Fund them in rank "
                         "order, or correct the table if a stated condition really blocks them.")
        by_scope: dict[str, list[dict]] = {}
        for c in fundable:
            by_scope.setdefault(c.get("scope_id"), []).append(c)
        for sc, cs in by_scope.items():
            got = [c for c in cs if (c.get("ad_variant_id"), sc) in funded]
            left = [c for c in cs if (c.get("ad_variant_id"), sc) not in funded]
            for u in left:
                for f in got:
                    better = u["primary_value"] < f["primary_value"] if lower_better else u["primary_value"] > f["primary_value"]
                    if better:
                        notes.append(f"In {sc} your table rates {u.get('ad_variant_id')} ({u['primary_value']}) better than "
                                     f"funded {f.get('ad_variant_id')} ({f['primary_value']}) and marks both fundable, but "
                                     f"{u.get('ad_variant_id')} gets nothing. Fund the better one first, or correct the table.")
                        break
    except Exception:
        pass
    return notes


def check_plan(view: CaseView, plan: dict) -> tuple[list[str], list[str]]:
    try:
        return _check_plan(view, plan)
    except Exception as e:  # malformed structure: report it to the agent instead of crashing
        return [f"plan structure could not be read ({type(e).__name__}: {e}); follow the field shapes exactly"], []


def _check_plan(view: CaseView, plan: dict) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    if not isinstance(plan, dict):
        return ["submit_plan arguments must be an object"], []
    warnings: list[str] = []
    for f in OUTPUT_FIELDS:
        if f not in plan:
            errors.append(f"missing field `{f}`")
    if errors:
        return errors, warnings
    budget = float(view.request["budget_usd"])
    scopes = view.scopes.set_index("scope_id")
    case_ads = set(view.ads.ad_id)
    ids = known_ids(view) | reference_ids(view)

    # allocations
    allocs = plan["allocations"]
    if not isinstance(allocs, list):
        errors.append("`allocations` must be a list")
        allocs = []
    total, per_scope, seen = 0.0, {}, set()
    for i, a in enumerate(allocs):
        if not isinstance(a, dict):
            errors.append(f"allocations[{i}] must be an object")
            continue
        ad, sc, amt = a.get("ad_variant_id"), _scope_id(a), a.get("allocation_usd")
        if sc is None:
            errors.append(f"allocations[{i}]: scope must be an object like {{\"scope_id\": \"<scope id>\"}}")
        if ad not in case_ads:
            errors.append(f"allocations[{i}]: {ad} is not an ad of this campaign")
        if sc not in scopes.index:
            errors.append(f"allocations[{i}]: {sc} is not one of this case's scopes")
        elif str(scopes.loc[sc, "eligible"]) not in ("1", "1.0", "True"):
            errors.append(f"allocations[{i}]: {sc} is marked ineligible; money cannot go there")
        if not _num(amt) or amt <= 0:
            errors.append(f"allocations[{i}]: allocation_usd must be a positive number (drop zero rows)")
            continue
        if (ad, sc) in seen:
            errors.append(f"allocations[{i}]: duplicate row for {ad} in {sc}; merge them")
        seen.add((ad, sc))
        total += amt
        per_scope[sc] = per_scope.get(sc, 0) + amt
        if not float(amt).is_integer():
            warnings.append(f"allocations[{i}]: {amt} is not a whole dollar amount")
    for sc, amt in per_scope.items():
        cap = scopes.loc[sc, "max_spend_usd"] if sc in scopes.index else None
        if cap is not None and not (isinstance(cap, float) and math.isnan(cap)) and amt > float(cap) + 1e-6:
            errors.append(f"{sc}: allocations total {amt} exceed the scope cap {cap}")
    un = plan["unallocated_budget_usd"]
    if not _num(un):
        errors.append("`unallocated_budget_usd` must be a number")
    else:
        if un < -1e-6:
            errors.append("`unallocated_budget_usd` cannot be negative")
        if abs(total + un - budget) > 0.01:
            errors.append(f"allocations ({total:g}) + unallocated ({un:g}) must equal the budget ({budget:g}); "
                          "test costs are not subtracted from unallocated")

    # decision metrics
    dms = plan["decision_metrics"]
    if not isinstance(dms, list):
        errors.append("`decision_metrics` must be a list")
        dms = []
    for i, m in enumerate(dms):
        if not isinstance(m, dict):
            errors.append(f"decision_metrics[{i}] must be an object")
            continue
        if m.get("ad_variant_id") not in ids:
            errors.append(f"decision_metrics[{i}]: unknown ad {m.get('ad_variant_id')}")
        if _scope_id(m) not in ids:
            errors.append(f"decision_metrics[{i}]: scope must be {{\"scope_id\": ...}} with a known scope, got {m.get('scope')!r}")
        for part in ("primary", "secondary"):
            p = m.get(part)
            if not isinstance(p, dict):
                errors.append(f"decision_metrics[{i}].{part} must be an object")
                continue
            for k in ("name", "value", "unit", "status"):
                if k not in p:
                    errors.append(f"decision_metrics[{i}].{part} is missing `{k}`")
            if p.get("status") not in STATUSES:
                errors.append(f"decision_metrics[{i}].{part}.status must be one of {sorted(STATUSES)}")
            if p.get("value") is not None and not _num(p.get("value")):
                errors.append(f"decision_metrics[{i}].{part}.value must be a number or null")
            if p.get("status") == "pending" and p.get("value") is not None:
                warnings.append(f"decision_metrics[{i}].{part}: pending status with a non-null value")
        s = m.get("secondary") or {}
        if isinstance(s, dict):
            for k in ("operator", "limit", "meets_limit"):
                if k not in s:
                    errors.append(f"decision_metrics[{i}].secondary is missing `{k}`")
            if s.get("meets_limit") not in (True, False, None):
                errors.append(f"decision_metrics[{i}].secondary.meets_limit must be true, false or null")
            if _num(s.get("value")) and _num(s.get("limit")) and s.get("meets_limit") in (True, False):
                op = s.get("operator")
                ok = s["value"] <= s["limit"] if op == "<=" else s["value"] >= s["limit"] if op == ">=" else None
                if ok is not None and ok != s["meets_limit"]:
                    errors.append(f"decision_metrics[{i}]: meets_limit={s['meets_limit']} contradicts "
                                  f"{s['value']} {op} {s['limit']}")

    # comparisons
    comps = plan["comparisons"]
    if not isinstance(comps, list):
        errors.append("`comparisons` must be a list")
        comps = []
    for i, c in enumerate(comps):
        if not isinstance(c, dict):
            errors.append(f"comparisons[{i}] must be an object")
            continue
        for k in ("arms", "varied", "held_fixed"):
            if not isinstance(c.get(k), list) or not all(isinstance(x, str) for x in c.get(k, [])):
                errors.append(f"comparisons[{i}].{k} must be a list of strings")
        if c.get("status") == "analyzed":
            if c.get("comparison_id") not in ids:
                errors.append(f"comparisons[{i}]: analyzed comparison_id {c.get('comparison_id')} is not in the evidence")
            if not c.get("finding"):
                errors.append(f"comparisons[{i}]: analyzed comparison needs `finding`")
        elif c.get("status") == "proposed":
            if c.get("comparison_id") is not None:
                errors.append(f"comparisons[{i}]: proposed comparison_id must be null")
            if not c.get("decision_rule"):
                errors.append(f"comparisons[{i}]: proposed comparison needs `decision_rule`")
            for k in ("estimated_cost_usd", "available_for_test_usd"):
                if k in c and c[k] is not None and not _num(c[k]):
                    errors.append(f"comparisons[{i}].{k} must be a number or null")
            for k in ("fits_budget", "fits_deadline"):
                if k in c and c[k] not in (True, False, None):
                    errors.append(f"comparisons[{i}].{k} must be true, false or null")
        else:
            errors.append(f"comparisons[{i}].status must be `analyzed` or `proposed`")

    # creative recommendations
    recs = plan["creative_recommendations"]
    if not isinstance(recs, list):
        errors.append("`creative_recommendations` must be a list")
        recs = []
    for i, r in enumerate(recs):
        if not isinstance(r, dict) or not r.get("element") or not r.get("proposed_change"):
            errors.append(f"creative_recommendations[{i}] needs `element` and `proposed_change`")
        elif r.get("ad_variant_id") is not None and r.get("ad_variant_id") not in ids:
            errors.append(f"creative_recommendations[{i}]: unknown ad {r.get('ad_variant_id')}")

    # evidence
    refs = plan["evidence_refs"]
    if not isinstance(refs, list) or not refs:
        errors.append("`evidence_refs` must be a non-empty list")
        refs = []
    for i, r in enumerate(refs):
        if not isinstance(r, dict) or not r.get("source_id") or not r.get("detail"):
            errors.append(f"evidence_refs[{i}] needs `source_id` and `detail`")
        elif r["source_id"] not in ids:
            errors.append(f"evidence_refs[{i}]: {r['source_id']} is not a record visible to this case "
                          "(cite IDs exactly as shown; records published after as_of cannot be cited)")
    if not isinstance(plan["rationale"], str) or len(plan["rationale"].strip()) < 20:
        errors.append("`rationale` must be a short paragraph")
    eligible = {sc for sc, e in zip(view.scopes.scope_id, view.scopes.eligible) if str(e) in ("1", "1.0", "True")}
    delivered = {(r.ad_id, r.scope_id) for r in view.deliveries.itertuples() if r.scope_id in eligible}
    reported = {(m.get("ad_variant_id"), _scope_id(m)) for m in dms if isinstance(m, dict)}
    missing = sorted(delivered - reported)
    if missing:
        errors.append("decision_metrics needs a row for every (ad, scope) pair with deliveries in an eligible scope "
                      "(also failing, pending and zero-cap ones); missing: " + ", ".join(f"{a}@{s}" for a, s in missing[:20]))
    return errors, warnings
