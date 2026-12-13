"""Tools the agent can call. They fetch records, describe creatives and do arithmetic.

None of them decides anything: eligibility, which report counts, rankings and allocations are
all chosen by the agent and checked later by the evaluator.
"""
from __future__ import annotations

import ast
import base64
import json
import math
import operator
import subprocess
from pathlib import Path
from typing import Any, Callable

from .config import CATALOGUE_PATH, DATASET_DIR
from .data import CaseView

# ---------------------------------------------------------------- calculator
_BIN = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod, ast.Pow: operator.pow}
_CMP = {ast.Lt: operator.lt, ast.LtE: operator.le, ast.Gt: operator.gt, ast.GtE: operator.ge,
        ast.Eq: operator.eq, ast.NotEq: operator.ne}
_FUNCS = {"min": min, "max": max, "round": round, "abs": abs, "sum": lambda *a: sum(a[0] if len(a) == 1 else a),
          "floor": math.floor, "ceil": math.ceil}


def _eval(node: ast.AST) -> Any:
    if isinstance(node, ast.Expression):
        return _eval(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        v = _eval(node.operand)
        return -v if isinstance(node.op, ast.USub) else v
    if isinstance(node, ast.BinOp) and type(node.op) in _BIN:
        if isinstance(node.op, ast.Pow) and abs(_eval(node.right)) > 10:
            raise ValueError("exponent too large")
        return _BIN[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.Compare) and len(node.ops) == 1 and type(node.ops[0]) in _CMP:
        return _CMP[type(node.ops[0])](_eval(node.left), _eval(node.comparators[0]))
    if isinstance(node, (ast.List, ast.Tuple)):
        return [_eval(e) for e in node.elts]
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in _FUNCS and not node.keywords:
        return _FUNCS[node.func.id](*[_eval(a) for a in node.args])
    raise ValueError(f"unsupported expression element: {ast.dump(node)[:60]}")


def calculate(items: list[dict]) -> str:
    """Evaluate labelled arithmetic expressions. Supports + - * / // % **, comparisons,
    min, max, round, abs, sum, floor, ceil."""
    out = []
    for it in items[:60]:
        label, expr = str(it.get("label", "")), str(it.get("expr", ""))
        try:
            v = _eval(ast.parse(expr, mode="eval"))
            if isinstance(v, float):
                v = round(v, 6)
            out.append(f"{label}: {expr} = {v}")
        except Exception as e:  # report, never crash the loop
            out.append(f"{label}: {expr} -> ERROR {e}")
    return "\n".join(out) if out else "no expressions given"


# ---------------------------------------------------------------- creative catalogue
_catalogue: dict | None = None


def load_catalogue() -> dict:
    global _catalogue
    if _catalogue is None:
        _catalogue = json.loads(CATALOGUE_PATH.read_text(encoding="utf-8")) if CATALOGUE_PATH.is_file() else {}
    return _catalogue


def creative_text(view: CaseView, ad_id: str) -> str:
    row = view.ad_row(ad_id)
    if row is None:
        return f"{ad_id} is not an ad of this campaign, not delivered in this case, and not a peer ad."
    cat = load_catalogue()
    paths = [p.strip() for p in str(row.get("media_path") or "").replace("\r", "").split("\n") if p.strip()]
    lines = [f"ad_id: {ad_id}", f"source: {row.get('ad_source')}", f"brand: {row.get('brand')}",
             f"cta: {row.get('cta') if row.get('cta') is not None else 'null'}",
             "copy (exact lines):"] + [f"  {l}" for l in str(row.get("ad_copy") or "(no copy)").splitlines()]
    if not paths:
        lines.append("media: none")
    for p in paths:
        entry = cat.get(p)
        lines.append(f"\nmedia: {p}")
        if not entry:
            lines.append("  (no catalogue description; use inspect_media to look at it)")
            continue
        lines.append(f"  kind: {entry.get('kind')}  duration_s: {entry.get('duration_s')}")
        if entry.get("summary"):
            lines.append(f"  summary: {entry['summary']}")
        prev_text = None
        for seg in entry.get("timeline", []):
            text = (seg.get("on_screen_text") or "").strip()
            shown = "(same as before)" if text and text == prev_text else (text or "-")
            prev_text = text
            lines.append(f"  [{seg.get('t')}] {seg.get('visual')} | text: {shown} | audio: {seg.get('audio') or '-'}")
        for k in ("on_screen_text", "language", "people", "brand_elements", "details"):
            if entry.get(k):
                lines.append(f"  {k}: {entry[k]}")
    return "\n".join(lines)


# ---------------------------------------------------------------- media inspection
VISION_PROMPT = ("You are checking an ad creative for a media buyer. Answer the question only from what is "
                 "visible or readable in the frames below. For each observation name the frame time. Quote "
                 "on-screen text exactly. Say 'not visible' when the frames do not show it. Be brief.")


def _frame_jpeg(path: Path, t: float | None) -> bytes:
    cmd = ["ffmpeg", "-loglevel", "error"] + (["-ss", f"{t:.2f}"] if t is not None else []) + [
        "-i", str(path), "-frames:v", "1", "-vf", "scale='min(768,iw)':-2", "-f", "image2pipe", "-vcodec", "mjpeg", "-"]
    out = subprocess.run(cmd, capture_output=True, timeout=60)
    if out.returncode != 0 or not out.stdout:
        raise RuntimeError(f"could not read a frame from {path.name}: {out.stderr.decode(errors='ignore')[:200]}")
    return out.stdout


def inspect_media(view: CaseView, ask: Callable[[list], str], args: dict) -> str:
    """Show a vision model the frames of an ad's image or of a video window and ask one question."""
    ad_id, question = str(args.get("ad_id", "")), str(args.get("question", "")).strip()
    row = view.ad_row(ad_id)
    if row is None:
        return f"{ad_id} is not an ad of this campaign, not delivered in this case, and not a peer ad."
    if not question:
        return "ERROR: give a question about what is visible."
    paths = [p.strip() for p in str(row.get("media_path") or "").replace("\r", "").split("\n") if p.strip()][:3]
    if not paths:
        return f"{ad_id} has no media; judge it on its copy and CTA."
    cat, n = load_catalogue(), max(1, min(int(args.get("frames") or 4), 6))
    content, notes = [], []
    for p in paths:
        f = DATASET_DIR / p
        if not f.is_file():
            notes.append(f"{p}: file missing")
            continue
        dur = (cat.get(p) or {}).get("duration_s")
        if f.suffix.lower() in (".mp4", ".mov", ".webm", ".m4v") and dur:
            a = max(0.0, float(args.get("start_s") or 0.0))
            b = min(float(dur) - 0.05, float(args.get("end_s") or dur))
            if b <= a:
                b = min(float(dur) - 0.05, a + 1.0)
            times = [round(a + (b - a) * (i + 0.5) / n, 2) for i in range(n)]
            for t in times:
                content.append({"type": "input_text", "text": f"{p} frame at {t:.2f}s"})
                content.append({"type": "input_image", "detail": "high",
                                "image_url": "data:image/jpeg;base64," + base64.b64encode(_frame_jpeg(f, t)).decode()})
            notes.append(f"{p}: frames at " + ", ".join(f"{t:.2f}s" for t in times) + f" (window {a:.2f}-{b:.2f}s of {dur}s)")
        else:
            content.append({"type": "input_text", "text": f"{p} (image)"})
            content.append({"type": "input_image", "detail": "high",
                            "image_url": "data:image/jpeg;base64," + base64.b64encode(_frame_jpeg(f, None)).decode()})
            notes.append(f"{p}: image")
    if not content:
        return "ERROR: " + "; ".join(notes)
    answer = ask([{"type": "input_text", "text": f"Ad {ad_id}. Question: {question}"}] + content)
    return f"inspect_media {ad_id}\n" + "\n".join(notes) + "\n\n" + answer + \
        "\n(Vision answer from the frames listed; audio is not included, see get_creative for audio.)"


# ---------------------------------------------------------------- registry
TOOL_SPECS: list[dict] = [
    {"type": "function", "function": {
        "name": "get_case_evidence",
        "description": "All records for this case as visible on its as_of date: placements (scopes) with "
                       "eligibility and caps, deliveries, outcome reports, secondary reports, ad limits with "
                       "their reason text, A/B comparison arms, video segment metrics and the campaign's ads.",
        "parameters": {"type": "object", "properties": {}, "required": []}}},
    {"type": "function", "function": {
        "name": "get_brief",
        "description": "The campaign brief: goal, primary metric, qualifying outcome, budget and testing allowance.",
        "parameters": {"type": "object", "properties": {}, "required": []}}},
    {"type": "function", "function": {
        "name": "get_reference_delivery",
        "description": "Records for a delivery named in the question (a past or peer-brand report), with its "
                       "scope, owner, outcome definitions and ad, as visible on this case's as_of date.",
        "parameters": {"type": "object", "properties": {"delivery_ids": {"type": "array", "items": {"type": "string"},
                                                                          "description": "all deliveries you need, in one call"}},
                       "required": ["delivery_ids"]}}},
    {"type": "function", "function": {
        "name": "list_peer_ads",
        "description": "Ads from other (peer) brands with their deliveries. Use when the question mentions "
                       "another brand, a peer benchmark or a peer creative. Peer records are context only.",
        "parameters": {"type": "object", "properties": {}, "required": []}}},
    {"type": "function", "function": {
        "name": "get_creative",
        "description": "An ad's exact copy lines, CTA and a second-by-second description of its image or video "
                       "(what is on screen, on-screen text, audio, language).",
        "parameters": {"type": "object", "properties": {"ad_id": {"type": "string"}}, "required": ["ad_id"]}}},
    {"type": "function", "function": {
        "name": "inspect_media",
        "description": "Look at an ad's actual image, or at frames from a time window of its video, and answer "
                       "one precise question about what is visible (framing, product or clip visibility, "
                       "on-image text, address, people, order of scenes). Use the window that played "
                       "(video segment bounds, in seconds) when it matters. Returns the frame times seen.",
        "parameters": {"type": "object", "properties": {
            "ad_id": {"type": "string"},
            "question": {"type": "string"},
            "start_s": {"type": "number", "description": "video window start in seconds from the original start"},
            "end_s": {"type": "number", "description": "video window end in seconds"},
            "frames": {"type": "integer", "description": "frames to sample in the window, 1-6 (default 4)"}},
            "required": ["ad_id", "question"]}}},
    {"type": "function", "function": {
        "name": "calculate",
        "description": "Evaluate arithmetic exactly. Use it for every number you report: sums of spend and "
                       "counts, cost per outcome, rates in percent, net value, budget remainders, test costs "
                       "and dates offsets. Operators + - * / // % ** < <= > >= ==, functions min max round abs "
                       "sum floor ceil.",
        "parameters": {"type": "object", "properties": {"items": {"type": "array", "items": {
            "type": "object", "properties": {"label": {"type": "string"}, "expr": {"type": "string"}},
            "required": ["label", "expr"]}}}, "required": ["items"]}}},
]


class ToolBox:
    """Binds the tools to one case so the agent can only see that case's world."""

    def __init__(self, view: CaseView, extra: dict[str, Callable[[dict], str]] | None = None):
        self.view = view
        self.handlers: dict[str, Callable[[dict], str]] = {
            "get_case_evidence": lambda a: view.evidence_text(),
            "get_brief": lambda a: view.brief_text(),
            "get_reference_delivery": lambda a: "\n\n".join(
                view.reference_delivery_text(str(d)) for d in (a.get("delivery_ids") or [a.get("delivery_id", "")])[:12]),
            "list_peer_ads": lambda a: view.peer_ads_text(),
            "get_creative": lambda a: creative_text(view, str(a.get("ad_id", ""))),
            "calculate": lambda a: calculate(a.get("items") or []),
        }
        self.handlers.update(extra or {})

    def specs(self, names: list[str] | None = None, extra_specs: list[dict] | None = None) -> list[dict]:
        specs = TOOL_SPECS + (extra_specs or [])
        return [s for s in specs if names is None or s["function"]["name"] in names]

    def call(self, name: str, arguments: str | dict) -> str:
        if name not in self.handlers:
            return f"ERROR: unknown tool {name}"
        try:
            args = json.loads(arguments) if isinstance(arguments, str) and arguments.strip() else (arguments or {})
        except json.JSONDecodeError as e:
            return f"ERROR: arguments are not valid JSON ({e})"
        try:
            return self.handlers[name](args if isinstance(args, dict) else {})
        except Exception as e:
            return f"ERROR: {type(e).__name__}: {e}"
