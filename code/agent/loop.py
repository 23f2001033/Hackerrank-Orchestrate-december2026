"""The per-case agent loop: the model calls tools until it submits a plan that passes the checks."""
from __future__ import annotations

import json
import time
from pathlib import Path

from .config import PROMPT_DIR
from .data import CaseView
from .llm import LLMClient, LLMError
from .tools import VISION_PROMPT, ToolBox, inspect_media
from .validate import check_plan, review_points

SUBMIT_SPEC = {"type": "function", "function": {
    "name": "submit_plan",
    "description": "Submit the final allocation record. Returns ACCEPTED, or the errors to fix. On a resubmission "
                   "send only the fields you change; every field you omit keeps its previous value.",
    "parameters": {"type": "object", "properties": {
        "candidates": {"type": "array", "items": {"type": "object"},
                       "description": "Every (ad, scope) pair considered: {ad_variant_id, scope_id, eligible, "
                                      "primary_value, primary_status, secondary_value, meets_limit, limit_in_force_usd, "
                                      "fundable, reason, rank}"},
        "constraints": {"type": "array", "items": {"type": "object"},
                        "description": "Every constraint with versions: {term, value, published_on, effective_on, source, applies, note}"},
        "decision_status": {"type": "string", "enum": ["funded", "partial_hold", "full_hold"]},
        "hold_reason": {"type": "string"},
        "allocations": {"type": "array", "items": {"type": "object"},
                        "description": "{ad_variant_id, scope: {scope_id}, allocation_usd}"},
        "unallocated_budget_usd": {"type": "number"},
        "decision_metrics": {"type": "array", "items": {"type": "object"}},
        "creative_recommendations": {"type": "array", "items": {"type": "object"}},
        "comparisons": {"type": "array", "items": {"type": "object"}},
        "evidence_refs": {"type": "array", "items": {"type": "object"}},
        "rationale": {"type": "string"},
    }, "required": ["candidates", "constraints", "decision_status", "allocations", "unallocated_budget_usd", "decision_metrics",
                    "creative_recommendations", "comparisons", "evidence_refs", "rationale"]}}}

KEEP_KEYS = ("role", "content", "tool_calls", "tool_call_id", "name", "responses_output")


def system_prompt() -> str:
    return (PROMPT_DIR / "agent.md").read_text(encoding="utf-8")


def _clean(msg: dict) -> dict:
    """Keep what providers accept back in history (tool_calls keep provider extras such as signatures)."""
    out = {k: msg[k] for k in KEEP_KEYS if k in msg and msg[k] is not None}
    out.setdefault("content", "")
    return out


def run_case(view: CaseView, client: LLMClient, model: str, *, max_turns: int = 10, max_tokens: int = 16000,
             trace_path: Path | None = None, run_id: str = "",
             reasoning_effort: str | None = None) -> dict:
    def ask_vision(content: list) -> str:
        r = client.chat(model, [{"role": "system", "content": VISION_PROMPT}, {"role": "user", "content": content}],
                        max_tokens=2000, reasoning_effort="low", meta={"case_id": view.case_id, "role": "vision"})
        return r["message"].get("content") or "(no answer)"

    tb = ToolBox(view, extra={"inspect_media": lambda a: inspect_media(view, ask_vision, a)})
    specs = tb.specs(["get_reference_delivery", "list_peer_ads", "get_creative", "inspect_media",
                      "calculate"]) + [SUBMIT_SPEC]
    messages: list[dict] = [
        {"role": "system", "content": system_prompt()},
        {"role": "user", "content": view.request_text() + "\n\n# Campaign brief\n" + view.brief_text()
         + "\n\n# " + view.evidence_text() + "\n\nWork through the steps, then call submit_plan."},
    ]
    trace: dict = {"case_id": view.case_id, "model": model, "run_id": run_id, "as_of": view.as_of,
                   "started": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "turns": []}
    usage = {"calls": 0, "input_tokens": 0, "output_tokens": 0, "reasoning_tokens": 0, "cached_input_tokens": 0,
             "cost_usd": 0.0}
    plan, status, attempts, nudges, reviewed = None, "agent_failure", 0, 0, False
    previous: dict | None = None
    last_errors: list[str] = []
    for turn in range(max_turns):
        try:
            r = client.chat(model, messages, tools=specs, max_tokens=max_tokens,
                            reasoning_effort=reasoning_effort,
                            meta={"case_id": view.case_id, "role": "agent", "turn": turn})
        except LLMError as e:
            trace["turns"].append({"turn": turn, "error": str(e)})
            status = "llm_error"
            break
        for k in ("input_tokens", "output_tokens", "reasoning_tokens", "cached_input_tokens", "cost_usd"):
            usage[k] += r["usage"].get(k, 0) or 0
        usage["calls"] += 1
        msg = _clean(r["message"])
        messages.append(msg)
        step = {"turn": turn, "assistant": msg.get("content") or "", "usage": r["usage"], "cached": r["cached"],
                "tool_calls": []}
        calls = msg.get("tool_calls") or []
        if not calls:
            nudges += 1
            note = "Call submit_plan now with the complete plan." if nudges < 3 else \
                "You must call the submit_plan tool; plain text answers are not recorded."
            messages.append({"role": "user", "content": note})
            step["nudge"] = note
            trace["turns"].append(step)
            continue
        accepted = False
        for tc in calls:
            name = tc["function"]["name"]
            raw = tc["function"].get("arguments") or "{}"
            if name == "submit_plan":
                attempts += 1
                try:
                    candidate = json.loads(raw) if isinstance(raw, str) else raw
                except json.JSONDecodeError as e:
                    candidate, errors, warnings = None, [f"arguments are not valid JSON: {e}"], []
                else:
                    if isinstance(candidate, dict) and isinstance(previous, dict):
                        candidate = {**previous, **candidate}  # resubmission: omitted fields carry over
                    previous = candidate if isinstance(candidate, dict) else previous
                    errors, warnings = check_plan(view, candidate)
                if not errors and not reviewed:
                    reviews = review_points(view, candidate)
                    reviewed = True
                    if reviews:
                        errors = ["REVIEW (no format error): " + r for r in reviews]
                if errors:
                    last_errors = errors
                    result = ("REJECTED. Fix these and call submit_plan again with only the changed fields:\n- "
                              + "\n- ".join(errors[:25]))
                    if warnings:
                        result += "\nWarnings:\n- " + "\n- ".join(warnings[:10])
                else:
                    plan, accepted, last_errors = candidate, True, []
                    result = "ACCEPTED" + ("\nWarnings (recorded):\n- " + "\n- ".join(warnings) if warnings else "")
                    trace["warnings"] = warnings
                step["tool_calls"].append({"name": name, "arguments": candidate if candidate is not None else raw,
                                           "result": result})
            else:
                result = tb.call(name, raw)
                step["tool_calls"].append({"name": name, "arguments": raw, "result": result})
            left = max_turns - turn - 1
            if name != "submit_plan" and left <= 2:
                result += f"\n\n[{left} turn(s) left: call submit_plan now with your best complete plan.]"
            messages.append({"role": "tool", "tool_call_id": tc.get("id", ""), "content": result})
        trace["turns"].append(step)
        if accepted:
            status = "ok"
            break
    trace.update({"status": status, "submit_attempts": attempts, "usage": usage, "last_errors": last_errors,
                  "finished": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())})
    if trace_path:
        trace_path.parent.mkdir(parents=True, exist_ok=True)
        trace_path.write_text(json.dumps(trace, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    return {"case_id": view.case_id, "status": status, "plan": plan, "usage": usage,
            "turns": len(trace["turns"]), "submit_attempts": attempts, "last_errors": last_errors}
