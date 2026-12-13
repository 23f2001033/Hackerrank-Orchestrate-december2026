"""Write and verify output.csv exactly as the output contract requires."""
from __future__ import annotations

import csv
import io
import json
from pathlib import Path

HEADER = ["case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
          "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale"]
FIELD_MAP = {"allocations_json": "allocations", "decision_metrics_json": "decision_metrics",
             "creative_recommendations_json": "creative_recommendations", "comparisons_json": "comparisons",
             "evidence_refs_json": "evidence_refs"}


def _compact(v) -> str:
    return json.dumps(v if v is not None else [], ensure_ascii=False, separators=(",", ":"))


def _money(v) -> str:
    v = float(v)
    return str(int(v)) if v.is_integer() else f"{v:.2f}"


def hold_record(budget: float, reason: str) -> dict:
    """Used only when the agent itself failed: no money is committed and the failure is stated."""
    return {"allocations": [], "unallocated_budget_usd": budget, "decision_metrics": [],
            "creative_recommendations": [], "comparisons": [],
            "evidence_refs": [], "rationale": reason}


def write_csv(rows: list[tuple[str, dict]], path: Path) -> None:
    buf = io.StringIO(newline="")
    w = csv.writer(buf, lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
    w.writerow(HEADER)
    for case_id, plan in rows:
        w.writerow([case_id] + [
            _compact(plan.get(FIELD_MAP[h])) if h in FIELD_MAP else
            _money(plan.get("unallocated_budget_usd", 0)) if h == "unallocated_budget_usd" else
            " ".join(str(plan.get("rationale", "")).split())
            for h in HEADER[1:]])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(buf.getvalue().encode("utf-8"))


def verify_csv(path: Path, expected_ids: list[str]) -> list[str]:
    """Contract checks on the written file. Returns a list of problems (empty = valid)."""
    problems = []
    raw = path.read_bytes()
    if b"\r\n" in raw:
        problems.append("file contains CRLF line endings")
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError:
        return ["file is not valid UTF-8"]
    rows = list(csv.reader(io.StringIO(text, newline="")))
    if not rows or rows[0] != HEADER:
        problems.append(f"header mismatch: {rows[0] if rows else None}")
    body = rows[1:]
    ids = [r[0] for r in body]
    if len(body) != len(expected_ids):
        problems.append(f"{len(body)} rows, expected {len(expected_ids)}")
    if set(ids) != set(expected_ids) or len(set(ids)) != len(ids):
        problems.append("case_id coverage mismatch or duplicates")
    for r in body:
        if len(r) != len(HEADER):
            problems.append(f"{r[0]}: {len(r)} columns")
            continue
        for i, h in enumerate(HEADER):
            if h.endswith("_json"):
                if "\n" in r[i]:
                    problems.append(f"{r[0]}.{h}: JSON spans lines")
                try:
                    v = json.loads(r[i])
                    if not isinstance(v, list) or not all(isinstance(x, dict) for x in v):
                        problems.append(f"{r[0]}.{h}: not an array of objects")
                except json.JSONDecodeError:
                    problems.append(f"{r[0]}.{h}: invalid JSON")
        try:
            float(r[2])
        except ValueError:
            problems.append(f"{r[0]}: unallocated_budget_usd is not a number")
    return problems
