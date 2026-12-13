"""Read-only access to the campaign dataset, seen as of a case's cutoff date.

This module only retrieves and formats records. It never decides which record counts:
that judgment belongs to the agent. The single rule applied here is the cutoff itself:
a row whose publication date (`reported_on`) is after the case's `as_of` did not exist yet
on that day, so it is not shown. Rows published by `as_of` are shown even when they take
effect later (`effective_on`) or settle later (`settles_on`); interpreting those dates is
the agent's job.
"""
from __future__ import annotations

import re
import sqlite3
from functools import lru_cache
from pathlib import Path

import pandas as pd

from .config import DATASET_DIR

TABLES = {
    "scopes": ("case_scopes.sqlite", "case_scopes"),
    "deliveries": ("delivery_report.sqlite", "delivery_report"),
    "outcomes": ("outcome_reports.sqlite", "outcome_reports"),
    "secondary": ("secondary_reports.sqlite", "secondary_reports"),
    "limits": ("ad_limits.sqlite", "ad_limits"),
    "ab": ("ab_tests.sqlite", "ab_tests"),
    "segments": ("video_segment_metrics.sqlite", "video_segment_metrics"),
    "ads": ("ads.sqlite", "ads"),
}


class Dataset:
    """All tables loaded once; request rows from the scored and sample CSVs."""

    def __init__(self, dataset_dir: Path = DATASET_DIR):
        self.dir = Path(dataset_dir)
        self.t: dict[str, pd.DataFrame] = {}
        for name, (db, table) in TABLES.items():
            with sqlite3.connect(self.dir / db) as con:
                self.t[name] = pd.read_sql(f"SELECT * FROM {table}", con)
        frames = []
        for fname, kind in (("marketing_requests.csv", "scored"), ("sample_marketing_requests.csv", "sample")):
            path = self.dir / fname
            if path.is_file():
                df = pd.read_csv(path, dtype=str, keep_default_na=False)
                df["_kind"] = kind
                frames.append(df)
        self.requests = pd.concat(frames, ignore_index=True).set_index("case_id")
        self.briefs = self._load_briefs()

    def _load_briefs(self) -> dict[str, str]:
        briefs = {}
        for path in sorted((self.dir / "campaign_briefs").glob("*.md")):
            text = path.read_text(encoding="utf-8")
            m = re.search(r"Campaign ID\*\*\s*`([^`]+)`", text)
            if m:
                briefs[m.group(1)] = text.strip()
        return briefs

    def case(self, case_id: str) -> "CaseView":
        if case_id not in self.requests.index:
            raise KeyError(f"unknown case_id {case_id}")
        return CaseView(self, case_id)

    def scored_case_ids(self) -> list[str]:
        return list(self.requests.index[self.requests["_kind"] == "scored"])

    def sample_case_ids(self) -> list[str]:
        return list(self.requests.index[self.requests["_kind"] == "sample"])


@lru_cache(maxsize=1)
def get_dataset() -> Dataset:
    return Dataset()


def _cell(v) -> str:
    if v is None or (isinstance(v, float) and pd.isna(v)) or v is pd.NA:
        return "null"
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    s = str(v).replace("\r\n", "\n").replace("\n", " / ").replace("|", "/")
    return s


def table(df: pd.DataFrame, cols: list[str] | None = None) -> str:
    """Compact pipe table; nulls shown as `null`."""
    if df is None or df.empty:
        return "(none)"
    cols = cols or list(df.columns)
    lines = [" | ".join(cols)]
    for row in df[cols].itertuples(index=False):
        lines.append(" | ".join(_cell(v) for v in row))
    return "\n".join(lines)


class CaseView:
    """Everything one case may see, cut at its `as_of` date."""

    def __init__(self, ds: Dataset, case_id: str):
        self.ds, self.case_id = ds, case_id
        self.request = ds.requests.loc[case_id].to_dict()
        self.as_of = self.request["as_of"]
        t = ds.t
        self.scopes = t["scopes"][t["scopes"].case_id == case_id].copy()
        scope_ids = set(self.scopes.scope_id)
        self.deliveries = t["deliveries"][t["deliveries"].scope_id.isin(scope_ids)
                                          & (t["deliveries"].delivery_date <= self.as_of)].copy()
        self.delivery_ids = set(self.deliveries.delivery_id)
        self.outcomes = self._visible(t["outcomes"][t["outcomes"].delivery_id.isin(self.delivery_ids)])
        self.secondary = self._visible(t["secondary"][t["secondary"].delivery_id.isin(self.delivery_ids)])
        self.limits = self._visible(t["limits"][t["limits"].scope_id.isin(scope_ids)])
        self.ab = self._visible(t["ab"][t["ab"].delivery_id.isin(self.delivery_ids)])
        self.segments = self._visible(t["segments"][t["segments"].delivery_id.isin(self.delivery_ids)])
        ads = t["ads"]
        self.ads = ads[(ads.campaign_id == self.request["campaign_id"]) | ads.ad_id.isin(self.deliveries.ad_id)].copy()

    def _visible(self, df: pd.DataFrame) -> pd.DataFrame:
        return df[df.reported_on <= self.as_of].copy()

    # ---------- rendering for the agent ----------
    def request_text(self) -> str:
        r = self.request
        keys = ["campaign_id", "as_of", "decision_deadline", "budget_usd", "objective", "success_event",
                "outcome_value_usd", "incentive_cost_usd", "secondary_metric", "secondary_operator",
                "secondary_limit_pct"]
        fields = "\n".join(f"- {k}: {r.get(k) if r.get(k) not in ('', None) else 'null'}" for k in keys)
        return f"case_id: {self.case_id}\n{fields}\n\nQuestion:\n{r['question']}"

    def brief_text(self) -> str:
        return self.ds.briefs.get(self.request["campaign_id"], "(no brief found for this campaign)")

    def evidence_text(self) -> str:
        out = [f"EVIDENCE for {self.case_id} as visible on as_of={self.as_of}. Records published after as_of do not exist yet and are not shown."]
        out.append("\n## SCOPES (this case's placements)\n" + table(
            self.scopes, ["scope_id", "country", "region", "audience", "platform", "channel", "device", "os",
                          "language", "age_band", "eligible", "max_spend_usd"]))
        out.append("\n## DELIVERIES\n" + table(
            self.deliveries.sort_values(["scope_id", "ad_id", "delivery_date", "delivery_id"]),
            ["delivery_id", "scope_id", "ad_id", "delivery_date", "impressions", "clicks", "interactions",
             "video_starts", "spend_usd"]))
        dmap = self.deliveries[["delivery_id", "ad_id", "scope_id"]]
        out.append(self._outcomes_block(self.outcomes.merge(dmap, on="delivery_id", how="left")))
        out.append("\n## SECONDARY REPORTS (numerator null = not settled yet; settles_on is filled only while a report "
                   "is pending, so a row with a numerator and settles_on null is settled)\n" + table(
            self.secondary.merge(dmap, on="delivery_id", how="left").sort_values(["scope_id", "ad_id", "delivery_id", "metric", "reported_on"]),
            ["report_id", "delivery_id", "ad_id", "scope_id", "metric", "numerator", "denominator", "window_days",
             "reported_on", "settles_on"]))
        out.append("\n## AD LIMITS (all versions published by as_of; check effective_on)\n" + table(
            self.limits.sort_values(["scope_id", "ad_id", "effective_on", "reported_on"]),
            ["limit_id", "scope_id", "ad_id", "max_spend_usd", "remaining_capacity", "effective_on",
             "reported_on", "reason"]))
        if len(self.ab):
            out.append("\n## A/B COMPARISONS\n" + table(
                self.ab.sort_values(["comparison_id", "arm_id", "delivery_id"]),
                ["comparison_id", "arm_id", "delivery_id", "assignment_method", "changed_element", "held_fixed",
                 "reported_on"]))
        if len(self.segments):
            out.append("\n## VIDEO SEGMENTS (ms from the start of the original video)\n" + table(
                self.segments.sort_values(["delivery_id", "segment_start_ms"]),
                ["segment_report_id", "delivery_id", "segment_start_ms", "segment_end_ms", "playbacks_at_start",
                 "playbacks_at_end", "cta_clicks", "reported_on"]))
        out.append("\n## ADS (copy lines separated by ' / '; several media files mean a carousel)\n" + table(
            self.ads.sort_values("ad_id"), ["ad_id", "ad_source", "cta", "media_path", "ad_copy"]))
        return "\n".join(out)

    @staticmethod
    def _outcomes_block(outcomes: pd.DataFrame) -> str:
        if outcomes.empty:
            return "\n## OUTCOME REPORTS\n(none)"
        defs = {d: f"M{i + 1}" for i, d in enumerate(outcomes.measurement_definition.fillna("(none)").unique())}
        o = outcomes.assign(definition=outcomes.measurement_definition.fillna("(none)").map(defs))
        cols = ["report_id", "delivery_id"] + [c for c in ("ad_id", "scope_id") if c in o.columns] + \
               ["event", "stage", "count", "reported_on", "settles_on", "definition"]
        sort = [c for c in ("scope_id", "ad_id") if c in o.columns] + ["delivery_id", "event", "reported_on"]
        body = table(o.sort_values(sort), cols)
        legend = "\n".join(f"{k}: {d}" for d, k in defs.items())
        return f"\n## OUTCOME REPORTS (count null = not settled yet)\n{body}\n\nMeasurement definitions:\n{legend}"

    # ---------- lookups used by tools ----------
    def reference_delivery_text(self, delivery_id: str) -> str:
        """A delivery named in the question: this case's own, or a peer-brand record."""
        t = self.ds.t
        d = t["deliveries"][t["deliveries"].delivery_id == delivery_id]
        if d.empty:
            return f"No delivery {delivery_id} exists."
        scope = t["scopes"][t["scopes"].scope_id == d.scope_id.iloc[0]]
        owner = scope.case_id.iloc[0] if len(scope) else None
        if owner is not None and not pd.isna(owner) and owner != self.case_id:
            return f"Delivery {delivery_id} belongs to another case and is not part of this request's evidence."
        if d.delivery_date.iloc[0] > self.as_of:
            return f"Delivery {delivery_id} had not run by as_of={self.as_of}."
        origin = "this case's own placement" if owner == self.case_id else "a peer brand's placement (no case owner)"
        ads = t["ads"][t["ads"].ad_id.isin(d.ad_id)]
        parts = [f"REFERENCE delivery {delivery_id}: {origin}. Records published after as_of={self.as_of} are not shown.",
                 "\n## SCOPE\n" + table(scope.drop(columns=["case_id"])),
                 "\n## DELIVERY\n" + table(d),
                 self._outcomes_block(self._visible(t["outcomes"][t["outcomes"].delivery_id == delivery_id])),
                 "\n## SECONDARY REPORTS\n" + table(self._visible(t["secondary"][t["secondary"].delivery_id == delivery_id])),
                 "\n## AD\n" + table(ads, ["ad_id", "campaign_id", "brand", "ad_source", "cta", "media_path", "ad_copy"])]
        seg = self._visible(t["segments"][t["segments"].delivery_id == delivery_id])
        if len(seg):
            parts.append("\n## VIDEO SEGMENTS\n" + table(seg))
        return "\n".join(parts)

    def peer_frames(self) -> dict[str, pd.DataFrame]:
        """Peer-brand records (scopes with no case owner) visible on this case's as_of date."""
        t = self.ds.t
        ps = t["scopes"][t["scopes"].case_id.isna()]
        pd_ = t["deliveries"][t["deliveries"].scope_id.isin(ps.scope_id) & (t["deliveries"].delivery_date <= self.as_of)]
        return {"scopes": ps, "deliveries": pd_,
                "ads": t["ads"][(t["ads"].ad_source == "peer") | t["ads"].ad_id.isin(pd_.ad_id)],
                "outcomes": self._visible(t["outcomes"][t["outcomes"].delivery_id.isin(pd_.delivery_id)]),
                "secondary": self._visible(t["secondary"][t["secondary"].delivery_id.isin(pd_.delivery_id)]),
                "segments": self._visible(t["segments"][t["segments"].delivery_id.isin(pd_.delivery_id)])}

    def peer_ads_text(self) -> str:
        p = self.peer_frames()
        d = p["deliveries"].merge(p["scopes"][["scope_id", "country", "region", "audience", "platform"]], on="scope_id")
        runs = d.groupby("ad_id").apply(
            lambda g: "; ".join(f"{r.delivery_id} ({r.region}, {r.platform}, {r.delivery_date})" for r in g.itertuples()),
            include_groups=False).to_dict()
        ads = p["ads"].assign(deliveries=lambda x: x.ad_id.map(runs).fillna("none visible"))
        return ("PEER-BRAND ADS (other advertisers; context only, never fundable here). "
                "Use get_reference_delivery for a delivery's reports.\n"
                + table(ads.sort_values(["brand", "ad_id"]), ["ad_id", "brand", "cta", "media_path", "ad_copy", "deliveries"]))

    def ad_row(self, ad_id: str) -> dict | None:
        """Ads visible to this case: its campaign's ads, ads it delivered, and peer ads it can reference."""
        ads = self.ds.t["ads"]
        row = ads[ads.ad_id == ad_id]
        if row.empty:
            return None
        r = row.iloc[0].to_dict()
        if r["campaign_id"] != self.request["campaign_id"] and ad_id not in set(self.deliveries.ad_id) \
                and r.get("ad_source") != "peer":
            return None
        return r
