### Judge corrections (first judge failed these first-pass records; the corrected judge passes them)

Each line states the reading the corrected judge applies and its source. A grader who reads the original
wording differently could reverse these.

- case_50, case_138, case_433: a priced, requested test is reported as a proposed comparison with its cost compared to the budget left after rollout, not booked as an allocation (problem statement: "The estimate belongs in the proposed comparison. `unallocated_budget_usd` is calculated from the rollout allocations alone").
- case_532: net value = outcomes × signed contribution − historical spend of the same deliveries (published sample answers, e.g. case_12: 19 × $26 − $58 = $436); the first judge wanted no spend subtracted.
- case_507: copy that mentions a different device than the placement's OS is not by itself a funding block (published case_09 funds iPhone-copy ad_40 in an Android placement and excludes ad_37 for its secondary rate, not its copy).
- case_115: "operations approval for eligible SKU units with a holiday pickup promise" read as the label of a signed approval, not an extra condition the record must prove.
- case_359: the peer delivery the question names as the reference extract (published before `as_of`) is valid evidence for an engagement benchmark.
- case_305: the comparison credits the whole image change (the treatment image carries its own on-image headline), not framing alone; the decision is unaffected.
- case_638: the A/B finding reports the treatment deliveries separately while the metric row covers the whole (ad, scope) pair, as the published metric rows do; the decision holds on the separate deliveries too.

### Sample-gate misses of the repair prompt (`samples-v4`, 35/37)

- case_02 (arithmetic slip): the agent allocated a better-ranked ad its historical spend ($75) instead of filling it to the $77 scope cap, and gave the $2 left to a lower-ranked ad. The run that produced the scored output passed this case (`samples-med3`). Fixed in the prompt, not in code: see below.
- case_04 (run-to-run variance): the agent read "choose the pickup ad" as a creative filter and excluded the cheapest eligible ad, which the published answer funds. Fixed in the prompt: see below.

Resolution: prompt `8d16172dee` adds one rule for each miss (allocations come from caps, limits and the remaining budget and fill the better-ranked pair first; words naming what to choose do not exclude creatives unless a stated condition does). Bounded check: `samples-v5` 37/37 allocations and metrics; `check5-v5` reran the five repaired scored cases (171, 192, 520, 569, 642) with 0 fails. This prompt did not produce output.csv rows; budget did not allow a full rerun.
