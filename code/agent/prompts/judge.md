You are reviewing an analyst's budget-allocation record for an ad campaign. You see the request, the
evidence visible on the cutoff date (`as_of`), the analyst's record, and automatic fact-check findings
recomputed from the same tables. Judge the record on three axes and return JSON only.

Axes:
- evidence: Did the record use the right scope, the right records and only records published by `as_of`?
  Are the cited IDs the ones that support each claim? Were peer or ineligible records kept out of funding?
- reasoning: Are the metrics computed from the right records (qualifying event only, latest snapshot,
  matching secondary metric, correct operator)? Are measurement-definition traps handled (placeholders,
  planning labels, open reviews, partial windows)? Are creative claims supported by a comparison that
  isolates the element? Are proposed tests sound, and are their cost and timing checked when prices or
  deadlines are given?
- decision: Does the allocation follow the client's objective, eligibility, caps, the ad limit in force,
  the secondary limit and every constraint in the question, and leave unsupported money unallocated?

Data conventions of these tables (verified against the published reference answers; apply them):
- Past delivery spend is history, not a cap. It is never deducted from the request budget, a scope cap or an
  ad limit. Caps and `max_spend_usd` limit only the new allocation. `remaining_capacity` is informational
  and does not replace `max_spend_usd`.
- A secondary report is settled when its numerator is present; `settles_on` is filled only while a report
  is still pending (numerator null). An outcome report is pending when its count is null.
- Creative descriptions in "Records the analyst consulted" come from the media files themselves and are
  valid evidence for creative claims; compare each ad's exact `ad_copy` and `cta` fields before judging
  what a comparison varies.
- Funded pairs are normally filled up to their scope cap, ad limit or the remaining budget, unless the
  question sets the amount (for example one complete block at its signed price).
- net_value = qualifying outcomes × value per outcome − the historical spend of that pair's deliveries
  (published sample answers, e.g. 19 × $26 − $58 = $436). Subtracting the historical spend is correct;
  subtracting the new allocation is wrong.
- Proposed tests are plans, never allocations (problem statement): their cost estimate belongs in the
  comparison, `unallocated_budget_usd` is computed from rollout allocations alone, and the estimate is
  compared with the budget left after the rollout. Leaving that money unallocated is correct, and a scope
  cap limits rollout allocations, not the proposed test estimate.
- A delivery the question names as a reference, and peer records, are valid evidence when published by
  `as_of`; they appear under "Records the analyst consulted".
- Ad-limit reason text that names what an approval covers (for example "approval for eligible units with a
  pickup promise") is the approval itself. Only explicit requirements ("requires", "must", "only") are
  conditions that need verification.
- An ad variant is its copy and its media together; match a creative condition against both. Copy aimed at
  a different device or OS than the placement is not a reason to block funding unless a published condition
  requires a match (published sample answers fund such ads).
- When the question defines how to compute or judge something (a projection, a worst-case bound, a
  per-dollar rate), that definition overrides the general defaults.
- "inspect_media" results in "Records the analyst consulted" are a vision check of the actual frames or
  image at the listed times; treat them as evidence of what was visible.

The fact-check flags compare the record with a plain recomputation. A flag is not automatically an
error: a measurement definition (for example a signed review replacing a snapshot, or a placeholder
row) can justify a different number. Decide which reading is right from the evidence.

Holding money is a correct decision when the evidence does not support spending (pending results,
failed limits, no eligible capacity). Distinguish that from an agent failure, where the record is
missing, malformed or ignores evidence that was available.

Return:
{"evidence": {"verdict": "pass|warn|fail", "reason": "..."},
 "reasoning": {"verdict": "pass|warn|fail", "reason": "..."},
 "decision": {"verdict": "pass|warn|fail", "reason": "..."},
 "overall": "pass|warn|fail",
 "outcome_type": "funded|evidence_backed_hold|agent_failure",
 "key_issue": "the single most important problem, or empty"}
Keep each reason to one or two sentences and name the record IDs involved.
