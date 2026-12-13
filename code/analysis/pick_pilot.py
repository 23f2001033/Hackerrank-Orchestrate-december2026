"""Pick a pilot set of scored cases that covers the hard request types (analysis only; not used by the agent).

Usage: python code/analysis/pick_pilot.py > code/runs/pilot_cases.txt
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent.config import DATASET_DIR  # noqa: E402

R = pd.read_csv(DATASET_DIR / "marketing_requests.csv")
q = R.question.str.lower()
groups = {
    "twins": None,
    "bundle_or_block": q.str.contains(r"bundle|block|no partial|cannot be prorated"),
    "creative_compliance": q.str.contains(r"visible|placement review|keep .* on screen|compliance"),
    "ge_floor": R.secondary_operator.eq(">="),
    "net_value_no_unit_value": (R.objective == "net_value") & R.outcome_value_usd.isna(),
    "shared_or_dated_cap": q.str.contains(r"shared cap|published and effective"),
    "test_pricing": q.str.contains(r"per arm|setup fee|readout"),
    "peer_or_reference": q.str.contains(r"delivery_\d+|peer|benchmark"),
    "min_outcomes": q.str.contains(r"at least \d+ (?:confirmed|qualifying|final)"),
}
picked = []
cols = [c for c in R.columns if c != "case_id"]
pairs = [g for g in R.fillna("NA").groupby(cols).case_id.apply(list) if len(g) == 2]
for a, b in pairs[:5]:
    picked += [(a, "twins"), (b, "twins")]
for name, mask in groups.items():
    if mask is None:
        continue
    n = 0
    for cid in R.case_id[mask]:
        if cid not in {c for c, _ in picked}:
            picked.append((cid, name))
            n += 1
        if n == 3:
            break
for cid, why in picked:
    print(cid, why)
