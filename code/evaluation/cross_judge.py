"""Second-opinion judge from a different model family, to expose blind spots shared by agent and judge.

The main judge and the agent are both gpt-6-luna. This re-judges a risk-weighted subset with Gemini using
the same judge prompt and inputs: every case the repair pass changed, every WARN, every case with a
fact-check flag, and a seeded random control sample of PASS cases. It writes evaluation/cross_judge.md
(agreement table) and runs/<run-id>/cross_judge.json. It never changes output.csv or the main verdicts.

Usage: python code/evaluation/cross_judge.py --run-id final-v2 [--control 15]
"""
from __future__ import annotations

import argparse
import json
import os
import random
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from agent.config import CODE_DIR, RUNS_DIR, TRACE_DIR  # noqa: E402
from agent.data import get_dataset  # noqa: E402
from agent.llm import LLMClient, LLMError, UsageLog  # noqa: E402
from evaluation.facts import check_record  # noqa: E402
from evaluation.main import judge_case, load_run  # noqa: E402

MODELS = ["gemini:gemini-3.5-flash", "gemini:gemini-3.8-flash", "gemini:gemini-3.1-flash-lite",
          "gemini:gemini-3.5-flash-lite"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--control", type=int, default=15)
    ap.add_argument("--workers", type=int, default=3)
    args = ap.parse_args()
    ds = get_dataset()
    meta, results = load_run(args.run_id)
    run_dir = RUNS_DIR / args.run_id
    main_v = json.loads((run_dir / "verdicts.json").read_text(encoding="utf-8"))
    verdicts, facts = main_v["verdicts"], main_v["facts"]

    groups: dict[str, str] = {}
    for cid, r in results.items():
        if r.get("source_run") and r["source_run"] != meta["assembled_from"][0]["run_id"]:
            groups[cid] = "repaired"
    for cid, v in verdicts.items():
        if v.get("overall") in ("warn", "fail"):
            groups.setdefault(cid, v["overall"])
    for cid, f in facts.items():
        if f.get("flags") or f.get("errors"):
            groups.setdefault(cid, "fact-flag")
    passes = sorted((c for c, v in verdicts.items() if v.get("overall") == "pass" and c not in groups),
                    key=lambda c: int(c.split("_")[1]))
    for cid in random.Random(20261213).sample(passes, min(args.control, len(passes))):
        groups[cid] = "control-pass"

    client = LLMClient(usage=UsageLog(run_dir / "judge_usage.jsonl", args.run_id))
    exhausted: set[str] = set()

    def work(cid: str) -> tuple[str, dict]:
        view = ds.case(cid)
        for model in MODELS:
            if model in exhausted:
                continue
            try:
                out = judge_case(client, model, view, results[cid], check_record(view, results[cid].get("plan") or {}),
                                 TRACE_DIR / args.run_id / f"{cid}.json")
                return cid, {**out, "model": model}
            except LLMError as e:
                if "429" in str(e) or "quota" in str(e).lower() or "RESOURCE_EXHAUSTED" in str(e):
                    exhausted.add(model)
                    continue
                return cid, {"overall": "unjudged", "key_issue": f"judge error: {str(e)[:200]}", "model": model}
            except json.JSONDecodeError as e:
                return cid, {"overall": "unjudged", "key_issue": f"bad JSON: {e}", "model": model}
        return cid, {"overall": "unjudged", "key_issue": "all Gemini daily quotas exhausted", "model": "-"}

    order = sorted(groups, key=lambda c: (["repaired", "fail", "fact-flag", "warn", "control-pass"].index(groups[c]),
                                          int(c.split("_")[1])))
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        second = dict(pool.map(work, order))
    (run_dir / "cross_judge.json").write_text(json.dumps({"groups": groups, "verdicts": second}, indent=1,
                                                         ensure_ascii=False), encoding="utf-8", newline="\n")

    judged = [c for c in order if second[c].get("overall") in ("pass", "warn", "fail")]
    agree = [c for c in judged if second[c]["overall"] == verdicts[c].get("overall")]
    stricter = [c for c in judged if (second[c]["overall"], verdicts[c].get("overall")) in
                (("fail", "pass"), ("fail", "warn"), ("warn", "pass"))]
    looser = [c for c in judged if c not in agree and c not in stricter]
    md = [f"# Cross-model judge: run `{args.run_id}`", "",
          f"Main judge: `openai:gpt-6-luna` (same model as the agent). Second judge: Gemini ({', '.join(m.split(':')[1] for m in MODELS)}, "
          "first model with quota left), same judge prompt and inputs. Subset: every repaired case, every WARN or FAIL, every "
          f"fact-check flag, and {args.control} randomly chosen PASS cases (seed 20261213) as a control.", "",
          f"- cases judged: {len(judged)} of {len(order)}; same overall verdict: {len(agree)}; "
          f"second judge stricter: {len(stricter)}; second judge more lenient: {len(looser)}",
          f"- by group: " + "; ".join(
              f"{g} {sum(1 for c in judged if groups[c] == g and c in agree)}/{sum(1 for c in judged if groups[c] == g)} agree"
              for g in ["repaired", "fail", "fact-flag", "warn", "control-pass"] if any(groups[c] == g for c in judged)),
          "", "A disagreement is a prompt to read the case, not an automatic verdict: both judges can be wrong. Cases where the "
          "second judge is stricter are listed with its key issue.", "",
          "| case | group | gpt-6-luna | Gemini | Gemini model | Gemini key issue (when they differ) |", "|---|---|---|---|---|---|"]
    for c in order:
        s = second[c]
        issue = (s.get("key_issue") or "").replace("|", "/").replace("\n", " ")[:220] if s.get("overall") != verdicts[c].get("overall") else ""
        md.append(f"| {c} | {groups[c]} | {verdicts[c].get('overall')} | {s.get('overall')} | {s.get('model', '').split(':')[-1]} | {issue} |")
    out = CODE_DIR / "evaluation" / "cross_judge.md"
    out.write_text("\n".join(md) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {out}: judged {len(judged)}/{len(order)}, agree {len(agree)}, stricter {len(stricter)}, looser {len(looser)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
