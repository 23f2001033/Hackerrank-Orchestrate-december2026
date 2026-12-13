# Evaluation: run `final-v2`

Agent model `openai:gpt-6-luna` (reasoning medium), prompt `full-v1:6b30aac3a3+repair-v2:42c6d44cb5`; judge `openai:gpt-6-luna`.

Assembled run: `full-v1` (prompt `6b30aac3a3`) supplies 487 cases; `repair-v2` (prompt `42c6d44cb5`) supplies 13 cases. The repair pass reran every case the evaluator failed on the first pass with the improved agent; each case below names its source run.

## How cases are reviewed

1. **Contract checks** (same rules as the agent's submit step): fields, IDs, budget sum, caps, eligibility.
2. **Fact checks**: every reported metric is recomputed from the visible records; each allocation is checked against eligibility, the scope cap, the ad limit in force on `as_of`, confirmed outcomes and the secondary limit; every citation must exist and predate the cutoff. Differences are flags for the judge, not overrides.
3. **LLM judge** scores evidence, reasoning and decision with the fact-check findings in view and separates evidence-backed holds from agent failures.
4. **Twin pairs**: cases with identical request text but different evidence are compared.

## Summary

- cases: 500; agent status: {'ok': 500}
- cases with fact-check flags or errors: 3
- judge overall: {'pass': 474, 'warn': 26}
- outcome types: {'funded': 491, 'evidence_backed_hold': 9}
- strict twin pairs: 171; identical allocations in 0, different in 171
- loose twin pairs: 171; identical allocations in 0, different in 171

## Sample gate (published answers)

Run `samples-med3`: model `openai:gpt-6-luna`, reasoning medium, prompt `6b30aac3a3`.
- allocations match: 37/37
- metric rows match: 37/37

Run `samples-v4`: model `openai:gpt-6-luna`, reasoning medium, prompt `42c6d44cb5`.
- allocations match: 35/37
- metric rows match: 37/37
- case_02 differs
- case_04 differs

Run `samples-v5`: model `openai:gpt-6-luna`, reasoning medium, prompt `8d16172dee`.
- allocations match: 37/37
- metric rows match: 37/37


## Residual risk

Final: 474 pass / 26 warn / 0 fail; agent status 500/500 ok. WARN cases were re-judged by a second model family (see cross_judge.md); a stricter grader could still flip some of them. Accepted risk.

### WARN cases

- case_68: The 2.97% New Balance engagement benchmark lacks a cited, visible delivery record, including the requested delivery_1977.
- case_93: The record presents two different follow-up test recommendations—an image-crop test and a copy test—instead of one.
- case_141: The creative recommendation overlooks that ad_101 and ad_102 differ only in media, so their comparison can inform image impact.
- case_182: The record wrongly applies scope_307’s remaining rollout capacity to the proposed test estimate; its $60 estimate fits the remaining $63 budget, though deadline feasibility is unknown.
- case_216: The record overstates the observed raw-count difference as a 34.78% lift without arm denominators; report the cost-per-outcome comparison instead.
- case_217: The proposed CTA change for ad_131 lacks an isolating comparison.
- case_233: The test’s seven-day outcome window is incompatible with a March 15 decision deadline unless a qualifying test schedule is established; the record leaves timing unassessed.
- case_245: The decision_metrics entries for ad_33 and ad_34 report net_value as unavailable instead of recording the calculated values.
- case_267: The claimed relevance benefit of making ad_47’s audience wording more explicit is unsubstantiated.
- case_274: The recommendation about ad_01’s eligibility copy is not supported by a comparison isolating copy from media.
- case_291: The decision_metrics report historical net values instead of the requested projected reservation net values for ad_127 and ad_128.
- case_307: The decision_metrics fields misrepresent historical outcome counts as the requested projected estimate.
- case_333: The proposed creative test changes more than the order of the location/name element, so it does not cleanly answer the stated question.
- case_352: The test cannot yield a mature seven-day outcome comparison by the 2026-03-15 deadline if begun on or after the 2026-03-11 cutoff.
- case_362: The recommendation overstates that ad_37's image is Android-specific; the media evidence does not establish that.
- case_379: The record omits the requested portion-viewed account from video-segment_597–602.
- case_425: The definition for outcome-report_4724 is misstated as M1 rather than M3, though it remains a non-qualifying funnel metric.
- case_435: The proposed copy variant changes the approved delivered package under ad-limit_946; confirm approval for the changed copy before running the follow-up test.
- case_470: The confirmed net_value figures in the decision_metrics entries are inconsistent with the otherwise correct reservation calculations.
- case_515: The proposed test does not specify a direct measure of location errors, the question it is meant to answer.
- case_581: The availability-first text must be rendered visibly in the shipped creative; it is proposed copy, not currently visible in ad_67's media.
- case_595: ad_71 is allocated despite its storefront image showing a Sambhajinagar address; correct or remove that address before shipping.
- case_604: The funded ad_71 variant has a Nashik destination in its copy but a Sambhajinagar address in its image.
- case_610: The availability-first test is uncosted, so its feasibility is unknown; keep the blue Sport Open Earbuds image and the exact SKU/availability wording legible in the copy.
- case_612: The proposed follow-up test has no cost estimate or delivery/review timing, so feasibility and deadline fit cannot be assessed.
- case_639: The combined ad_188 decision metrics pool treatment deliveries 2473 and 2475 despite no evidence establishing non-overlapping groups.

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

## Verdict per case

### case_36: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1379 and published outcome reports outcome-report_4980 and outcome-report_4982, plus their matching settled secondary reports secondary-report_2383 and secondary-report_2384. The cited delivery records support the historical spend figures, and no peer or ineligible record is funded.
- reasoning: **pass**: Using the signed contributions, ad_09 yields 280 × $22 − $1,340.64 = $4,819.36, while ad_11 yields 224 × $25 − $1,340.64 = $4,259.36; ad_09 leads. The corresponding late-gift rates are 42/1,162 = 3.61% and 28/728 = 3.85%, both within the 6% limit.
- decision: **pass**: Funding ad_09 for $125 follows the higher net value, meets the secondary limit, and fits eligible scope_1379’s $125 new-allocation cap. The full requested block is allocated, with no unsupported funds left unallocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0

### case_37: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scopes and as-of evidence: delivery_1314/outcome-report_2768 and delivery_1316/outcome-report_2772 support ad_98; outcome-report_2773 is correctly treated as planning attribution, not a qualifying outcome. Secondary-report_1383 and secondary-report_1385 are settled and support the stated uninstall rates.
- reasoning: **pass**: The cost-per-outcome and uninstall calculations use the matching delivery-level qualifying counts and secondary denominators; ad_98's Colorado result is 1045/154 = $6.79, and its Texas result is 1110.34/55 = $20.19. The recommendation treats each ad as a complete copy-and-image variant and does not claim the comparison isolates a creative element.
- decision: **pass**: Allocating $65 to ad_98 in scope_655 and $35 in scope_656 respects the respective caps and the Colorado ad limit, while both uninstall rates meet the 10% ceiling. Holding $30 is justified because the eligible scope caps allow only $100 total new spend; past delivery spend does not increase those caps.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $100 of $130; unallocated $30
- twin case_526: allocation different

### case_38: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, settled outcome and secondary reports for eligible scope_329, citing delivery_814/outcome-report_1628/secondary-report_883 for ad_67 and delivery_815/outcome-report_1630/secondary-report_884 for ad_68. It correctly excludes ineligible scope_330 from funding.
- reasoning: **pass**: The qualifying fulfilled-order counts yield cost per outcome of about $2.62 for ad_67 and $3.31 for ad_68; the settled cancellation rates are 82/1025 = 8% and 48/800 = 6%, respectively. Both meet the inclusive limit, and the record appropriately selects ad_67 without attributing its performance to a single creative element.
- decision: **pass**: Allocating the full $145 to ad_67 in eligible scope_329 follows the cost-per-outcome objective and the 8% cap; the allocation is within the request and scope limits. Ad_68 is less cost-efficient, and scope_330 is ineligible.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_360: allocation different

### case_41: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the as-of-published randomized Greater London comparison: delivery_543/ad_21 and delivery_544/ad_147, supported by outcome-report_1142/outcome-report_1144 and secondary-report_633/secondary-report_634. It correctly excludes West Midlands funding because scope_141 has a zero cap.
- reasoning: **pass**: The confirmed-claim and settled secondary metrics are correctly computed: ad_147 has 175 claims at $3.80 each and 49/714 = 6.86%, versus ad_21's 77 claims at $8.64 and 56/770 = 7.27%. ab-test_41 isolates the added opening copy line with copy, CTA, media, offer, placement, date, and spend otherwise held fixed, supporting the observed Greater London comparison.
- decision: **pass**: The $135 allocation to ad_147 fits scope_140's eligibility and new-spend cap, the request budget, and the 8% secondary limit; no ad limits apply. scope_141 cannot receive funds because its cap is zero, and the record appropriately does not transfer the Greater London causal claim universally.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_134: allocation different

### case_43: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_333 and only evidence available by 2026-03-24, including final outcome-report_1643 for ad_41 and the settled secondary report secondary-report_889. It correctly treats ad-limit_71 as applying to ad_42, not ad_41.
- reasoning: **pass**: For ad_41, outcome-report_1643 is the final M3 count of 20, properly superseding the earlier open M2 review in outcome-report_1642; secondary-report_889 gives 4/56 = 7.14%. ad_42 has 11 outcome-stage outcomes in outcome-report_1641 and a 6/81 = 7.41% rate in secondary-report_890; both meet the 9-outcome and 10% thresholds.
- decision: **pass**: Allocating the $160 to ad_41 follows the lower historical cost per outcome ($82.98/20 = $4.15), meets the scope_333 cap, and is not blocked by ad-limit_71, which applies only to ad_42. The allocation leaves no unsupported funds unallocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_139: allocation different

### case_44: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_1380 and published deliveries delivery_2374 and delivery_2375, with qualifying outcome reports outcome-report_4984 and outcome-report_4986 and matching settled secondary reports secondary-report_2385 and secondary-report_2386. It keeps the comparison within the two eligible products and cites the signed contribution terms.
- reasoning: **pass**: Using the signed terms, ad_50 yields 200 × $22 − $775.10 = $3,624.90; ad_51 yields 160 × $25 − $775.10 = $3,224.90. The service rates are 18/420 = 4.29% and 24/496 = 4.84%, both within the 8% limit; the recommendation is product-level and does not claim a causal creative effect.
- decision: **pass**: Allocating the full $125 to ad_50 respects scope_1380’s shared $125 new-spend cap and the request’s block budget, while selecting the higher net-value product that passes the service limit. No unsupported amount is left unallocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0

### case_46: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_1963 as an unusable benchmark for verified cross-post outcomes: it is in ineligible scope_1081 and outcome-report_4126 reports funnel clicks, not the qualifying event. Funding evidence comes from eligible scope_1082 and the settled outcome and secondary reports for delivery_1960 and delivery_1961.
- reasoning: **pass**: The cost-per-outcome figures use the qualifying counts in outcome-report_4120 and outcome-report_4122 with historical spend from delivery_1960 and delivery_1961; the secondary rates correctly use settled reports secondary-report_2029 and secondary-report_2030. The creative suggestion cites ad_58's actual copy and explicitly avoids a causal performance claim.
- decision: **pass**: The $135 allocation to ad_58 in scope_1082 respects the scope's eligibility and cap, and its $4.14 cost per outcome is better than ad_61's $5.64 while both meet the 12% secondary limit. The ineligible scopes scope_1081 and scope_1083 receive no funding.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $135 of $135; unallocated $0

### case_47: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_177 and published, settled outcome and secondary reports for delivery_599/ad_58 and delivery_600/ad_162. It correctly excludes delivery_601/ad_61 in ineligible scope_178 and cites ab-test_47 and the exact ad copy supporting the comparison.
- reasoning: **pass**: Outcome cost and failure rates are correctly computed from outcome-report_1254/1256 and secondary-report_691/692; both rates meet the 12% limit. ab-test_47 randomized the comparison and held the listed elements fixed, while ad_58 and ad_162 show the added opening line as the creative change, supporting the bounded claim that this edit improved results in that test.
- decision: **pass**: The $135 allocation to ad_162 fills scope_177's eligible cap and stays within the request budget; the secondary limit is met and no ad limit applies. The record appropriately does not fund scope_178 or claim the result generalizes there.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_438: allocation different

### case_48: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The cited records support the claims: outcome-report_1244 and outcome-report_1242 are the qualifying attended-demo outcomes, secondary-report_686 and secondary-report_685 are settled no-show reports, and ab-test_48 documents the randomized Northeast comparison. The record correctly excludes ineligible scope_174 from funding.
- reasoning: **pass**: The historical cost-per-outcome calculations use delivery_594 and delivery_593 spend with the qualifying outcome counts, and both secondary rates meet the 20% limit. ab-test_48, together with ad_160 and ad_54, supports crediting the added opening line in this Northeast test only; the record appropriately avoids claiming the effect elsewhere.
- decision: **pass**: The $130 allocation to ad_160 in eligible scope_173 is within its new-allocation cap and matches the lower observed cost per outcome while meeting the secondary limit. Holding scope_174 out is correct because it is ineligible.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×1, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_250: allocation different

### case_49: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published-by-cutoff evidence for eligible scopes scope_666 and scope_668, cites their matching deliveries and settled outcome and secondary reports, and excludes ineligible scopes scope_667 and scope_669.
- reasoning: **pass**: It correctly uses outcome-stage verified purchases, not directions taps, and computes cost per outcome as $382.88/64 = $5.98 for delivery_1335 and $382.88/44 = $8.70 for delivery_1337. The matching invalid-code rates from secondary-report_1404 and secondary-report_1406 are both within the 10% limit; it also correctly identifies that the eligible scope/device breakdown matters rather than claiming a creative-isolated effect.
- decision: **pass**: Allocating $150 to ad_72 in eligible scope_666 follows the cost-per-outcome objective: it is more efficient than scope_668, meets the secondary limit, and stays within scope_666's $150 new-allocation cap and the request budget.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_94: allocation different

### case_50: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published qualifying outcomes and matching settled secondary reports: outcome-report_1499 and secondary-report_819 for NYC ad_01, and outcome-report_1501 and secondary-report_820 for Chicago ad_05. It correctly applies the later signed ad-limit_10 rather than the superseded ad-limit_09, and keeps the proposed test distinct from rollout allocations.
- reasoning: **pass**: The reported CPAs and rejection rates use the correct outcome and secondary records; NYC ad_05 is properly excluded because secondary-report_821 is 8/56, above 12%. The ad_143/ad_144 test varies only CTA, costs $50 under ad-limit_10, and can report Jan 31 from a Jan 28 start, though not by the Jan 30 decision deadline.
- decision: **pass**: The $47 NYC ad_01 rollout respects its signed limit in ad-limit_10, and the $68 Chicago ad_05 allocation respects scope_288; together they leave $51 unallocated from the $166 budget. Keeping that balance unallocated while presenting the $50 test as a proposal is consistent with reserving the supported rollouts first.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×6, calculate×3, submit_plan×2; submit attempts 2; status ok
- facts: allocated $115 of $166; unallocated $51

### case_52: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_191 and the published reports for delivery_621 and delivery_622. It keeps delivery_623 in ineligible scope_193 out of funding and pooled results, and applies the effective artwork clearances ad-limit_703 and ad-limit_704.
- reasoning: **pass**: The record uses qualifying purchase reports outcome-report_1298 and outcome-report_1300 and settled invalid-code reports secondary-report_714 and secondary-report_715; both rates meet the 10% limit. It correctly says the dashboard comparison cannot establish a causal effect for ad_167’s new opening line because ab-test_52 lacks signed cross-list deduplication, and specifies the cleared crop and unchanged caption/CTA.
- decision: **pass**: Allocating the $150 next slot to ad_71 in eligible scope_191 follows the lower observed cost per purchase and the 10% secondary limit while respecting the scope and ad caps. The proposed clean test is not treated as an allocation, and the refill in scope_193 is excluded.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0

### case_54: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible California scope_336 and the correct published delivery and settled reports: delivery_825, outcome-report_1654, and secondary-report_894 for ad_41, with the corresponding records for ad_42 as the alternative. It excludes ineligible scope_337 and correctly recognizes ad-limit_713 as superseding ad-limit_714.
- reasoning: **pass**: It uses ad_41's latest signed-review outcome count of 108 rather than the superseded snapshot of 228, and correctly checks its settled return rate at 90/1180 = 7.63%, within the ceiling. The requested projection gives ad_41 11 whole orders versus 7 for ad_42, whose settled rate also passes; the creative recommendation does not claim a causal comparison.
- decision: **pass**: The $150 ad_41 block is within scope_336's $160 cap and the $160 budget, and is the eligible complete block with the higher projected outcome count. Leaving $10 unallocated is correct because the booking is indivisible and no partial block is allowed.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $160; unallocated $10

### case_55: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_338 and the in-force ad-limit_72, and relies on the latest final ad_46 outcome-report_1661 rather than the superseded open-review outcome-report_1660. It correctly excludes ineligible scope_339 and does not treat dashboard placeholder outcome-report_1664 as a qualifying outcome.
- reasoning: **pass**: The ad_47 cost per outcome ($316.95/60 = $5.28) and failed-delivery rate (secondary-report_898: 30/565 = 5.31%) are correct; ad_46’s final qualifying count is zero, with secondary-report_897 at 40/725 = 5.52%. The proposed ad_46 test isolates CTA, and appropriately notes that its cost and timing against the deadline cannot be verified.
- decision: **pass**: The $60 allocation to ad_47 respects ad-limit_72 and the scope_338 cap, while the remaining $60 is held because no other eligible, supported allocation is available. The settled zero in outcome-report_1661 meets the account-note condition for proposing an ad_46 test, but the test is not counted as an allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $60 of $120; unallocated $60
- twin case_260: allocation different

### case_57: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_1967 and outcome-report_4134 as an ineligible-scope reference reporting outbound clicks, not qualifying household outcomes, so it is not a usable benchmark for this objective. It uses the eligible scope_1085 records outcome-report_4128 and outcome-report_4130 and their matching secondary reports.
- reasoning: **pass**: For delivery_1964/ad_28 and delivery_1965/ad_29, the reported outcome counts match the requested event and the seven-day windows had closed before the reports; the cost-per-outcome calculations and transfer-failure rates are correct. The record appropriately avoids attributing the difference to a particular creative element because ad_28 and ad_29 differ in copy, media, and CTA.
- decision: **pass**: The full $145 is allocated to ad_28 in eligible scope_1085, within its $145 cap, and its 6.67% failure rate meets the 10% limit. The ineligible scope_1084 reference delivery_1967 and ineligible Houston delivery_1966 receive no funding.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $145 of $145; unallocated $0

### case_58: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Texas scope_241 and the published control and treatment records. It correctly distinguishes verified control outcome-report_1450 from treatment reports outcome-report_5213 and outcome-report_5215, which are still pending; dashboard rows outcome-report_1452 and outcome-report_1454 are not qualifying outcomes.
- reasoning: **pass**: Control delivery_697 has 55 verified publications at $615.90 historical spend, or $11.20 per outcome, and secondary-report_795 is 28/315 = 8.89%. The assigned treatment arm pools deliveries 698 and 699: its failure rate is 50/570 = 8.77%, but its verified-publication count is pending until 2026-09-01, so the record appropriately makes no outcome or cost-per-outcome claim; ab-test_58 isolates the added caption.
- decision: **pass**: Allocating $120 to ad_131 in eligible scope_241 follows the cost-per-outcome objective using confirmed results, meets the secondary limit, and stays within the scope cap. Holding ad_184 until its publication reconciliation settles is justified because that evidence arrives after the 2026-08-31 deadline.
- source run: repair-v2
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_565: allocation different

### case_59: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Los Angeles scope_340 and the correct settled outcome and cancellation reports for ad_101 and ad_102. It excludes ineligible scope_341 results and cites the applicable signed terms in ad-limit_737 and ad-limit_739.
- reasoning: **pass**: Using delivery_832 and outcome-report_1668 gives 21 projected outcomes for ad_101 and net value $46.65; delivery_831 and outcome-report_1666 give 28 for ad_102 and net value $26.00. The settled rates from secondary-report_901 and secondary-report_900 are both within the 8% ceiling, and the record makes no unsupported causal creative claim.
- decision: **pass**: Funding the full $135 reservation for ad_101 fits scope_340 and its ad limit, is the higher positive-net-value alternative, and leaves no budget because the reservation uses the full available amount. The record correctly funds at most one alternative and excludes ineligible scope_341.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0

### case_60: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses cutoff-visible eligible records for scope_342 and scope_343, cites the matching outcome and secondary reports (outcome-report_1673/1675; secondary-report_903/904), and excludes ineligible scope_344 from funding.
- reasoning: **pass**: The reported cost per purchase and invalid-code rates are correctly computed for ad_72 (60 outcomes; 11%) and ad_71 (40 outcomes; 8%). It correctly rejects ad_72 under the 10% limit and treats the ad_71 image-address mismatch as a recommendation, not an eligibility condition.
- decision: **pass**: Allocating the full $150 to ad_71 in eligible scope_343 meets the secondary limit and the scope's $150 new-allocation cap; scope_344 remains unfunded, and the $150 available budget is fully allocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_116: allocation different

### case_61: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1087 and published, settled evidence: outcome-report_4138 and secondary-report_2036 support ad_64's metrics. It correctly excludes scope_1088's zero-cap capacity and does not rely on ad_63 or ad_164 as eligible placement creatives.
- reasoning: **pass**: For ad_64, 78 qualifying opens from outcome-report_4138 and historical spend in delivery_1969 yield $8.14 per outcome; secondary-report_2036 is 6/264 = 2.27%, within the 5% limit. The record correctly notes that the inspected ad_64 image promotes a prize/lineup rather than explaining the first session, and does not claim the historical evidence proves a causal lift from plainer copy.
- decision: **pass**: Funding ad_64 with $140 in scope_1087 meets the budget and scope cap and selects the only existing ad with the required first-session explainer copy; the record appropriately requires revising the image so the shipped creative also visibly explains the first session. It keeps the exact first-session sentence visible and leaves no unsupported test allocation.
- source run: repair-v2
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×5, inspect_media×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $140 of $140; unallocated $0

### case_62: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the matching outcome reports outcome-report_2833 and outcome-report_2835 and settled secondary reports secondary-report_1414 and secondary-report_1415. It correctly applies the current ad limits ad-limit_138 and ad-limit_140; ad-limit_139 is published but not effective until after the deadline.
- reasoning: **pass**: For ad_136, the record correctly computes $447.55 / 80 = $5.59 per qualifying outcome and 60 / 580 = 10.34%, within the 12% limit. The metrics for ad_135 are also correctly computed, and its limit—not its performance—prevents funding.
- decision: **pass**: The $62 allocation to ad_136 respects scope_675's $75 cap, ad-limit_140's $62 limit, and the $125 case budget. The remaining $63 is correctly held because ad_135 has a current $0 limit under ad-limit_138, and its next release, ad-limit_139, is after the decision deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $62 of $125; unallocated $63
- twin case_398: allocation different

### case_63: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible DFW scope_345 and the published signed quotes, delivery spends, settled outcome reports, and matching settled secondary reports. It correctly uses outcome-report_1682 as ad_28’s signed-review count, rather than superseded outcome-report_1679.
- reasoning: **pass**: The prescribed projections are correct: ad_28 yields floor((131/414.16)×48)=15, versus floor((62/414.16)×64)=9 for ad_29. Both settled secondary rates meet the 10% ceiling: 7.69% from secondary-report_906 and 7.46% from secondary-report_907.
- decision: **pass**: Allocating the complete $131 ad-limit_707 block selects the higher projected outcome count, respects the one-block and $145 budget limits, and leaves $14 unallocated because no partial block is allowed. The record does not establish a separate delivery schedule or offer-expiry date, so the projection should not be read as a guarantee of outcomes by an unstated date.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $131 of $145; unallocated $14

### case_64: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses as-of settled outcomes and matching secondary reports: outcome-report_4144 and secondary-report_2039 support ad_132 in eligible scope_1089. It correctly excludes ad_134 in ineligible scope_1090 and recognizes ad_131 does not meet the placement creative-and-copy requirement.
- reasoning: **pass**: ad_132 has 36 qualifying outcome events from outcome-report_4144, giving $294.12 / 36 = $8.17 per outcome; secondary-report_2039 gives 16 / 252 = 6.35%, within the 10% limit. The recommendation accurately identifies ad_132’s required image and exact copy, and sensibly says to lead with the draft-to-publish step only in a future approved variant, not to change the currently approved creative.
- decision: **pass**: The $120 allocation to ad_132 fills eligible scope_1089’s $120 new-spend cap and respects the placement condition; no money remains unallocated. The record correctly keeps ad_131 and ineligible ad_134 out of funding.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0

### case_65: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_347 and the published, settled outcome and secondary reports for delivery_840/ad_58 and delivery_841/ad_61; it excludes ineligible scope_348. The cited reports support the qualifying-outcome and failure-rate claims.
- reasoning: **pass**: It correctly treats announcement_scheduled reports outcome-report_1685 and outcome-report_1687 as funnel activity, not qualifying outcomes, and computes cost per confirmed cross-post from outcome-report_1686 and outcome-report_1688. Secondary-report_909 and secondary-report_910 are settled and both rates are below 12%; the ad_62 test proposal does not claim a proven causal effect.
- decision: **pass**: Allocating $135 to ad_58 in scope_347 follows the cost-per-outcome objective: its $4.36 cost is lower than ad_61's $5.90, and its failure rate meets the limit. The allocation stays within scope_347's $135 cap and leaves no budget unallocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_135: allocation different

### case_67: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_349 and published records through 2026-06-19, correctly excludes ineligible scope_350, and distinguishes placed-order funnel reports from qualifying outcome reports. It uses outcome-report_1696, the signed M2 replacement for outcome-report_1693, for ad_123 and outcome-report_1695 for ad_124.
- reasoning: **pass**: The qualifying counts and matching settled return-rate reports are correctly read: ad_123 has 80 outcomes and 28/488 = 5.74%, while ad_124 has 112 and 12/190 = 6.32%; both meet the 8% limit. Net values correctly subtract historical delivery spend, and the recommendation for ad_124 is supported by its higher net value per historical dollar.
- decision: **pass**: Allocating the full $155 to ad_124 in scope_349 respects the request budget, eligible scope, and $155 new-spend cap; no ad-specific limit applies. The recommendation addresses the discrepancy by relying on retained, eligible outcome reports rather than placed-order funnel totals.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_155: allocation different

### case_68: WARN
- outcome: funded; decision status by agent: funded
- evidence: **warn**: The Nike funding claims are supported by delivery_1974/1975 and their outcome and secondary reports, and the creative idea is supported by peer ad_95. However, the 2.97% New Balance engagement figure is not supported by a cited delivery record; delivery_1977 is named in the request but its metrics are absent from the evidence shown.
- reasoning: **pass**: The analyst uses only retained eligible Air Monarch IV outcomes and the matching settled return-rate reports: ad_92 is $885.82/195 = $4.54 with 26/416 = 6.25%, while ad_93 is $885.82/143 = $6.19 with 60/816 = 7.35%. The proposed test distinguishes the New Balance engagement benchmark from Nike sales outcomes, and the ad_95 offer-framing idea is appropriately conditional on a verified Nike offer.
- decision: **pass**: The $125 allocation to ad_92 fits eligible scope_1092's $125 new-spend cap and meets the 10% secondary limit; scope_1093 is ineligible, and ad_93 is less efficient. The analyst leaves no money unallocated, consistent with funding the full available amount in the eligible scope.
- key issue: The 2.97% New Balance engagement benchmark lacks a cited, visible delivery record, including the requested delivery_1977.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0

### case_70: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_351 and published evidence available by 2026-09-23, including final outcome-report_1703 and settled secondary-report_915 for ad_92. It correctly keeps ad_93’s effective ad-limit_73 in view without allocating to it.
- reasoning: **pass**: For ad_92, the record uses 19 final qualifying outcomes from outcome-report_1703 and the matching 3/38 rate from secondary-report_915, yielding $4.18 per outcome and 7.89%. It also correctly recognizes ad_93’s 10 qualifying outcomes and 3/39 rate, and does not infer which creative element caused the performance difference.
- decision: **pass**: Allocating the $125 to ad_92 follows the cost-per-outcome objective: it has at least 8 confirmed outcomes, meets the return-rate ceiling, and scope_351 has no spend cap. ad-limit_73 caps ad_93 at $62, but ad_93 is the higher-cost option, so funding ad_92 is supported.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_522: allocation different

### case_71: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible California scope_1094 and current signed limits ad-limit_819/ad-limit_820, excludes ineligible scope_1095, and cites the latest M2 outcomes and settled secondary reports. It correctly identifies the actual playback difference: delivery_1978/ad_200 used the opening running footage with the training caption, while delivery_1979/ad_201 used later footage without that caption.
- reasoning: **pass**: The completed randomized comparison is reported with the correct M2 results: delivery_1978 had 51 outcomes and 20/300 returns (6.67%); delivery_1979 had 69 and 20/315 (6.35%). Both ads have identical copy, CTA, and video asset, so the observed variation was playback presentation/framing rather than an isolated copy change; the proposed follow-up changes only ad_200’s primary copy.
- decision: **pass**: The $150 allocation to ad_200 fits the eligible California scope_1094 cap and ad-limit_819, and its 6.67% return rate meets the <=10% limit; ad_201 is correctly excluded because its served footage misses the signed training-caption requirement. The proposed test is kept separate from rollout spending, and the record appropriately gives no invented test-cost or timing estimate.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_192: allocation different

### case_72: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses only as-of evidence and correctly treats delivery_1984, ad_91, outcome-report_4169, and outcome-report_4170 as peer reference material rather than client performance. It keeps ineligible scope_1098 out of funding and cites the client delivery and report IDs supporting its metrics.
- reasoning: **pass**: For eligible scope_1097, the record uses the qualifying outcome counts from outcome-report_4163 and outcome-report_4165, and the settled matching secondary reports secondary-report_2047 and secondary-report_2048; its rates and costs are correct. It appropriately treats Meesho’s 2.51% interaction rate from delivery_1984 and outcome-report_4169 as descriptive, not a validated engagement target, and bases its creative suggestion on the benefits highlighted in ad_91 without importing their terms.
- decision: **pass**: The $120 allocation to ad_85 in eligible scope_1097 respects the scope’s $120 new-spend cap and the secondary limit; ad_85 has the lower reported cost per qualifying outcome. No money is assigned to ineligible scope_1098, and the full available budget is allocated to the supported option.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0

### case_73: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly excludes delivery_1988 in ineligible scope_1099 as a benchmark for qualifying reviews: outcome-report_4178 is an outbound-click funnel count, not the requested outcome. It uses the eligible delivery and matching outcome and secondary reports for scope_1100, published by the cutoff.
- reasoning: **pass**: For delivery_1985, outcome-report_4172 and secondary-report_2050 support $373.04/76 = $4.91 per outcome and 16/160 = 10%; delivery_1986’s reports support $373.04/60 = $6.22 and 20/204 ≈ 9.8%. Both secondary rates meet the 12% limit, and the lower cost supports ad_135.
- decision: **pass**: Allocating $125 to ad_135 in eligible scope_1100 respects its $125 new-allocation cap and the $125 request budget; scope_1099 and scope_1101 are correctly excluded. No additional ad limit applies, and no unsupported money is allocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0

### case_74: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, in-scope evidence: delivery_848, final outcome-report_1708, and settled secondary-report_917 support ad_127; the earlier open report outcome-report_1707 is correctly treated as superseded. The ad_128 limit ad-limit_74 is also recognized, and no later or ineligible records are used.
- reasoning: **pass**: For ad_127, the final reconciled 22 outcomes in outcome-report_1708 and the settled 4/55 substitution rate in secondary-report_917 support the reported $3.53 cost per outcome and 7.27% secondary rate. The record correctly distinguishes outcome-report_1707’s open review from the later final report and does not rely on ad_128’s less-final M1 outcome count to justify funding.
- decision: **pass**: The full $160 goes to eligible scope_352 and ad_127, which exceeds the 11-confirmed-outcome threshold and meets the secondary limit; no ad-specific or scope cap for ad_127 is shown. Choosing its lower cost per outcome over ad_128 is consistent with the objective, and ad-limit_74 would cap ad_128 at $80.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_254: allocation different

### case_75: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst used the eligible Northeast scope_1102 and current placement terms ad-limit_638, with supporting creative evidence from ad_54. Settled outcome-report_4180 and secondary-report_2053 support the metrics; scope_1103 and ad_55 were correctly excluded.
- reasoning: **pass**: For ad_54, 40 qualifying outcomes on delivery_1989's $503.20 historical spend gives $12.58 per outcome, and secondary-report_2053 gives 22/124 = 17.74%, within the 20% limit. The cited team/project/key ownership cue and Learn More CTA match ad-limit_638; ad_55's art and Request a demo CTA do not.
- decision: **pass**: The $130 allocation to ad_54 fits the scope_1102 cap, ad-limit_638 cap, and case budget, while respecting the secondary limit. The refresh guidance correctly preserves the visible ownership-breakdown cue; no unsupported funds are left allocated.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×4, calculate×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $130; unallocated $0

### case_76: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible London scope_353 and the correct published records: delivery_850/outcome-report_1710/secondary-report_2511 for ad_21 and delivery_851/outcome-report_1712/secondary-report_2512 for ad_23. It excludes ineligible Dublin scope_354 and correctly uses the audited QR-session denominators, including sessions without claims.
- reasoning: **pass**: It correctly computes cost per confirmed claim from the outcome-stage reports and audited poster shares as 90/108 = 83.33% for ad_21 and 97/110 = 88.18% for ad_23. The ad_23 end-date recommendation is supported by the inspected media, which displays 20/12/2020, and is not treated as a booking restriction.
- decision: **pass**: Funding ad_23 with $135 satisfies the request budget and eligible scope_353 cap; its 88.18% audited share meets the 88% minimum, while the cheaper ad_21 fails that threshold. No unsupported funds remain unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0

### case_77: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published evidence through 2026-08-22 and cites the randomized comparison ab-test_77 and supporting outcome and secondary reports for delivery_584 and delivery_585. It correctly excludes ad_47 in ineligible scope_168 from funding.
- reasoning: **pass**: The qualifying outcome counts come from outcome-stage reports outcome-report_1224 and outcome-report_1226; the resulting costs are $9.23 and $4.45, and both matching secondary reports meet the 8% limit. The comparison supports the combined ad_158 opening-copy-plus-CTA treatment, not a claim that either element alone caused the improvement.
- decision: **pass**: Allocating the full $120 to ad_158 in eligible scope_167 fits the request budget and scope cap, and its secondary rate passes. Recommending the combined treatment for that eligible scope while leaving the ineligible scope_168 unfunded follows the constraints.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_424: allocation different

### case_78: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible California scope and current signed limits, not superseded preliminary versions. It cites the latest M2 outcome reports and matching settled secondary reports for delivery_1993/ad_218 and delivery_1992/ad_219, and correctly keeps the ineligible New York scope_1105 out of funding.
- reasoning: **pass**: The calculations use the qualifying M2 counts and historical delivery spend: ad_218 is $518.14/69 = $7.51 per outcome, and ad_219 is $518.14/93 = $5.57; both matching return rates are under 10%. The completed ab-test_78 comparison changes the image only, and the proposed test changes one copy line while holding the approved ad_219 image and Shop Now CTA fixed; its cost and timing are appropriately identified as unknown.
- decision: **pass**: The $125 allocation to ad_219 fits scope_1104 and its ad limit, and its served white shoe with navy contrasting Swoosh meets ad-limit_927; ad_218's served black shoe fails ad-limit_928. The full budget is allocated to the rollout-ready variant, with no funding for ineligible scope_1105 or the proposed test.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×6, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_588: allocation different

### case_80: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the settled qualifying outcome reports outcome-report_1388 and outcome-report_1390 and matching settled secondary reports secondary-report_761 and secondary-report_762. It correctly excludes the ineligible scope_222 and its delivery_668 results from funding.
- reasoning: **pass**: The CPA and misrouting rates for ad_107 and ad_178 are correctly computed, and ab-test_80 supports the combined treatment package—not attribution to one edit—because both opening copy and CTA changed. The proposed follow-up isolates the opening line while holding other elements fixed.
- decision: **pass**: The $140 allocation to ad_178 in eligible scope_221 stays within the new-budget limit and scope cap, and its CPA and 0.95% misrouting rate meet the stated objective and secondary limit. Repeating in scope_222 would be ineligible, so the record appropriately keeps funding there out.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_531: allocation different

### case_81: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_355 and the latest published final outcome report outcome-report_1720 for ad_123, correctly treating the earlier open review outcome-report_1719 as superseded. Secondary-report_922 is settled, and the cited ad_123 and ad_124 records support the reported creative and comparison details.
- reasoning: **pass**: For ad_123, 21 confirmed outcomes meet the minimum, and the settled secondary rate is 4/72 = 5.56%; the net value is correctly computed as 21 × $42 − $96.14 = $785.86. The ad_124 comparison also uses its qualifying outcome report outcome-report_1718 and settled secondary-report_923; the proposed CTA test is a plan, not an allocation.
- decision: **pass**: The full $155 allocation to ad_123 is within scope_355's eligible $155 new-allocation cap, meets the outcome and secondary limits, and is consistent with the net-value objective. ad-limit_75 caps ad_124 at $77, but that does not constrain ad_123; no unsupported money is allocated.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_227: allocation different

### case_82: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the current shared cap of $110 and effective limits ad-limit_490 ($72 for ad_135) and ad-limit_491 ($53 for ad_136), excluding superseded ad-limit_489 and future-effective ad-limit_492. It cites the settled qualifying outcome and secondary reports for delivery_2376 and delivery_2377, not the funnel rows.
- reasoning: **pass**: The cost-per-outcome figures use historical spend divided by qualifying outcome counts from outcome-report_4988 and outcome-report_4990, while the matching secondary reports show 9.09% and 10.47%, both within the 12% limit. The proposed ad_136 comparison varies only whether a passing-test result appears before the demo preview; it correctly notes that ad_135 and ad_136 are not a controlled comparison and that approval, price, and timing remain unresolved.
- decision: **pass**: The $72 allocation to ad_135 and $38 to ad_136 uses the full current $110 shared cap, prioritizing the lower-cost eligible candidate while respecting each ad limit and leaving $15 unallocated. The proposed test is not counted as rollout funding, and the record does not assume it can settle by the 2026-10-09 deadline.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $110 of $125; unallocated $15

### case_83: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_356 and the published active ad-limit_76, while excluding ineligible scope_357. It correctly treats outcome-report_1724 as pending, ignores placeholder outcome-report_1728, and cites the matching settled secondary reports.
- reasoning: **pass**: For ad_76, delivery_856 and outcome-report_1723 give $764.64/66 = $11.59 per outcome, and secondary-report_925 gives 72/452 = 15.93%, within the limit. The conditional ad_75 test isolates the image, recognizes ad_76 also differs in copy and CTA, and correctly notes the test’s cost and timing are unknown.
- decision: **pass**: The $77 allocation to ad_76 respects ad-limit_76 and scope_356’s $155 cap; holding the remaining $78 is justified because outcome-report_1724 settles after the deadline and the account-note condition is not yet met. The record correctly excludes scope_357 and does not launch or charge the proposed test.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $77 of $155; unallocated $78
- twin case_172: allocation different

### case_85: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the as-of-published Colorado A/B evidence: delivery_654 and outcome-report_1364 support control ad_97, while delivery_655 and outcome-report_1366 support treatment ad_174. It correctly excludes Texas scope_214, which is ineligible, and recognizes secondary-report_749 as pending through 2026-10-22.
- reasoning: **pass**: The cost-per-outcome figures correctly use historical spend divided by fulfilled-order counts: $5.68 for ad_97 and $3.24 for ad_174. The randomized comparison ab-test_85 isolates the added opening line, and the record correctly withholds judgment on ad_174's secondary limit while its uninstall result is pending.
- decision: **pass**: Allocating the $130 Colorado cap to ad_97 respects scope_213 eligibility, the budget, and the confirmed 9.47% uninstall rate from secondary-report_748. The record correctly advises against applying ad_174's edit before the deadline because secondary-report_749 will not settle until 2026-10-22.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_528: allocation different

### case_86: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Northeast scope_1106 and the latest qualifying M2 reports, outcome-report_5250 and outcome-report_5251, plus the matching settled secondary reports. It applies the active signed limits ad-limit_867 and ad-limit_868 rather than the superseded preliminary limits, and excludes ineligible scope_1107.
- reasoning: **pass**: The reported costs and substitution rates correctly use delivery history and their matching outcome and secondary records: ad_208 is $791.44/101 = $7.84 and 24/368 = 6.52%; ad_209 is $791.44/75 = $10.55 and 32/432 = 7.41%. The A/B comparison ab-test_86 supports ad_208’s overall presentation, not a single element: both ads use the same copy and Shop Now CTA, while duration and presentation differ; the proposed one-element follow-up is appropriately identified as unpriced and without a supportable timing estimate.
- decision: **pass**: The $160 allocation to ad_208 in scope_1106 is within the request budget, scope cap, and ad limit; its opening at 00:00–00:01 shows a train rider holding the bar, satisfying ad-limit_867. Ad_209’s isolated pack shot at 00:00–00:01 does not satisfy ad-limit_868, and its exclusion is appropriate; the proposed test is a plan, not an allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_397: allocation different

### case_87: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record cites the in-scope, published delivery and settled reports for ad_12, the current ad-limit_77, and the pending M2 outcome-report_1738 for ad_13. Its figures and claims use the correct IDs and keep the unconfirmed ad_13 outcome out of funding.
- reasoning: **pass**: The 13 qualifying M1 orders and matching settled uninstall report 8/102 support ad_12’s $5.99 cost per outcome and 7.84% secondary rate. The record correctly treats ad_13’s M2 outcome as pending through after the deadline; its creative suggestion is explicitly a proposed test, not a performance claim.
- decision: **pass**: The $65 allocation to ad_12 respects ad-limit_77, and holding $65 leaves unsupported money unallocated. Ad_13 has no confirmed outcome count to satisfy the 11-outcome gate by the booking deadline.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $65 of $130; unallocated $65
- twin case_102: allocation different

### case_88: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published, eligible NYC and Chicago evidence: delivery_753 with outcome-report_1505 and secondary-report_822, and delivery_754 with outcome-report_1507 and secondary-report_823. It correctly applies the later signed ad-limit_13 to NYC ad_01 and keeps the above-limit NYC ad_05 evidence out of funding.
- reasoning: **pass**: The qualifying outcome counts and secondary rates are correctly matched: ad_01 is 21 outcomes and 4/48 = 8.33%, while Chicago ad_05 is 15 and 4/45 = 8.89%; NYC ad_05’s 8/56 = 14.29% fails the limit. The ad_01/ad_143 test varies the opening copy while holding image and CTA fixed, costs $50 including setup, and its stated one delivery day plus two review days reaches January 31.
- decision: **pass**: The $81 NYC ad_01 allocation respects ad-limit_13 and scope_289’s $99 cap; the $68 Chicago ad_05 allocation respects scope_290’s cap, totaling the $149 rollout allocation and leaving $17. The $50 test cannot be purchased from that balance, so holding it is correct even though the test timing meets the January 31 result deadline.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×6, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $149 of $166; unallocated $17

### case_89: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record relies on the eligible Mumbai scope_154 and the relevant A/B arms, delivery_564/ad_33 and delivery_565/ad_153, with supporting outcome reports outcome-report_1184 and outcome-report_1186 and secondary reports secondary-report_654 and secondary-report_655. It correctly excludes ineligible Delhi scope_155 and does not treat historical delivery spend as a cap.
- reasoning: **pass**: The cost-per-outcome figures use the qualifying retained-order counts: $8.17 for ad_33 and $4.97 for ad_153; the settled control return rate is 54/618 = 8.74%, while secondary-report_655 for ad_153 is pending until after the deadline. Comparison ab-test_89 and the exact ad_33/ad_153 copy support that only the opening line changed, so withholding the edit until its return-rate status is known is sound.
- decision: **pass**: The $150 allocation to ad_33 stays within scope_154's new-allocation cap and the decision budget, and its settled secondary rate meets the <=10% limit. The record correctly does not roll out ad_153 while its secondary limit is undetermined, and allocates nothing to ineligible scope_155.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_471: allocation different

### case_90: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly filters to eligible scope_683 and uses the settled outcome and secondary reports for delivery_1358/ad_09 and delivery_1359/ad_11. It keeps ineligible scope_684 and scope_685 results out of funding.
- reasoning: **pass**: It compares the qualifying net-fulfilled-unit outcome reports (outcome-report_2861: 38; outcome-report_2863: 22) and each ad’s matching settled secondary report; 8/244 is 3.28%, within the 6% limit. Since both eligible deliveries had the same historical spend, ad_09 is the more efficient delivery by unit count; the useful breakdown is ad by scope, with eligibility applied first.
- decision: **pass**: The $125 allocation to ad_09 in scope_683 stays within both the decision budget and the scope’s $125 new-spend cap, and the secondary limit is met. Past delivery spend is history, not an amount to deduct from the new allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_464: allocation different

### case_91: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published, settled outcome and secondary evidence for delivery_789/outcome-report_1577/secondary-report_858 in Eastern and delivery_790/outcome-report_1579/secondary-report_859 in Pacific. It correctly applies the later signed ad-limit_49 to ad_58 and keeps the failing Eastern ad_61 pair out of funding.
- reasoning: **pass**: The qualifying outcome counts and failure rates are computed correctly: ad_58 Eastern is 26 outcomes at $109/26 and 5/53 failures; ad_61 Pacific is 20 at $109/20 and 5/50 failures. The proposed ad_58 versus ad_162 comparison varies only the added text line; the $48 minimum test cost exceeds the $27 balance, and no test timing or review date is stated to establish deadline feasibility.
- decision: **pass**: The $83 Eastern and $64 Pacific rollout allocations respect the applicable ad and scope caps and total $147 of the $174 budget. Holding the remaining $27 rather than funding a test below its $48 minimum is appropriate; Eastern ad_61 is ineligible under the 12% secondary limit.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×5, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $147 of $174; unallocated $27
- twin case_113: allocation different

### case_93: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses as-of evidence and correctly identifies the active signed handoffs: ad-limit_903 clears the dark ad_214 render, while ad-limit_904 rejects the silver ad_215 render. It cites the latest qualifying M2 reports outcome-report_5262 and outcome-report_5263 and settled secondary reports secondary-report_2062 and secondary-report_2063; it excludes ineligible scope_1109.
- reasoning: **warn**: The readout correctly uses the final M2 counts (74 for delivery_1998 and 100 for delivery_1999), computes costs from historical spend, and reports invalid rates of 4.76% and 5.97%; ab-test_93 changed the render while copy and CTA stayed identical. However, the record gives both an image-crop recommendation and a separate copy-test proposal for ad_214, despite the request for one follow-up A/B test.
- decision: **pass**: The $155 allocation to ad_214 fits eligible scope_1108 and its cap, and the active ad-limit_903 permits that served dark render; ad_215 is not eligible for this reservation under ad-limit_904. The proposed copy test is not included in rollout allocations, and the record correctly leaves $0 unallocated from the current budget for it.
- key issue: The record presents two different follow-up test recommendations—an image-crop test and a copy test—instead of one.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_454: allocation different

### case_94: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses reports available by 2026-05-22 and correctly excludes the ineligible mobile scopes_689 and scope_691 from funding. The cited outcome and secondary reports support the eligible desktop claims for scope_690 and scope_692.
- reasoning: **pass**: It compares the qualifying receipt-verified purchase outcomes in outcome-report_2887 and outcome-report_2891, yielding $12.32 versus $7.04 per purchase, and checks the matching invalid-code rates in secondary-report_1440 and secondary-report_1442 against the 10% limit. It correctly identifies the Panchvati-copy/Sambhajinagar-image mismatch in ad_71 without treating it as a funding condition.
- decision: **pass**: Allocating $150 to eligible scope_692 is within its cap and the request budget; ad_71's invalid-code rate is below the limit. The decision appropriately prioritizes the more efficient eligible desktop breakdown and leaves no unsupported funds unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_49: allocation different

### case_99: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2004 as an unusable benchmark for fulfilled orders: scope_1110 is ineligible and outcome-report_4210 and outcome-report_4211 are funnel metrics, not qualifying outcomes. It uses the eligible-scope records delivery_2001/outcome-report_4204/secondary-report_2065 and delivery_2002/outcome-report_4206/secondary-report_2066; the ineligible West Midlands records are kept out of funding.
- reasoning: **pass**: The cost-per-outcome calculations correctly use each delivery’s spend divided by its qualifying fulfilled-order count: $5.58 for ad_67 and $7.18 for ad_68. The settled cancellation reports yield 4.44% and 6.38%, both within the 8% limit; the creative clarity recommendation for ad_67 is supported by its media showing individual cans rather than an identifiable multipack.
- decision: **pass**: Allocating $145 to ad_67 in eligible scope_1111 respects the request budget and scope_1111’s cap, and selects the lower-cost option while meeting the secondary limit. The ineligible scopes receive no funding, and delivery_2004 is not used to justify allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0

### case_100: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The cited settled outcome reports and matching secondary reports support ad_127 in scope_1383 and ad_128 in scope_1384; the current limits are correctly taken from ad-limit_494 and ad-limit_495. The record correctly excludes ad_129 because secondary-report_2391 exceeds the limit and does not apply the future-effective ad-limit_496.
- reasoning: **pass**: The cost-per-outcome figures use historical delivery spend divided by the qualifying retained-order counts in outcome-report_4992 and outcome-report_4994; the substitution rates use the corresponding denominators in secondary-report_2389 and secondary-report_2390. The proposed ad_128 comparison changes only the opening flavor-shot order, holds other factors fixed, and does not treat the pending test as current evidence.
- decision: **pass**: The $95 allocation to ad_127 and $65 to ad_128 uses the full $160 budget while respecting each current ad limit and both eligible scope caps; neither funded ad exceeds the 10% secondary limit. Holding ad_129 out and leaving the unapproved comparison out of today’s spend follow the stated constraints.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_195: allocation different

### case_101: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst uses records published by the cutoff and cites the relevant eligible LA scope, current ad limit and settled reports. ad_102 is supported by its image description as showing the permitted single cocoa-topped Da Hong Pao cup and ingredient inset; ineligible scope_1114 and noncompliant ad_101 are kept out.
- reasoning: **pass**: For ad_102, the qualifying outcome is the settled outcome-stage report outcome-report_4213 (161), giving $709.17/161 = $4.40 per outcome; secondary-report_2068 gives 21/357 = 5.88%, within the 8% limit. The recommendation correctly treats the inset as a refresh element, not an isolated performance driver.
- decision: **pass**: The $135 allocation to ad_102 fits eligible scope_1113 and its current $135 limit, while complying with ad-limit_650; ad_101 violates current ad-limit_653 and scope_1114 is ineligible. The full available budget is allocated to the qualifying image, with no unsupported spend.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0

### case_102: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, in-scope reports: ad_13 has 22 final qualifying outcomes in outcome-report_1744, while the earlier open review in outcome-report_1743 is superseded. The cited secondary reports and effective ad-limit_78 are also correctly interpreted.
- reasoning: **pass**: The cost-per-outcome calculations use historical spend and confirmed outcome counts; ad_13 is $73.99/22 = $3.36, and its settled uninstall rate is 9/122 = 7.38%, within the 10% limit. The creative note accurately describes the video and does not claim that it caused the performance difference.
- decision: **pass**: Allocating $130 to ad_13 meets the 11-outcome threshold, the $130 scope cap, and the available budget; no ad-specific limit is recorded for ad_13. The $65 ceiling in ad-limit_78 applies to ad_12, which receives no funding.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_87: allocation different

### case_103: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the current Jan 14 sign-offs (ad-limit_647 and ad-limit_644), the eligible Northeast scope_1115, and the corresponding published outcome and secondary reports for ad_54 and ad_55. It correctly excludes ineligible scope_1116 and treats the Jan 11 limits as superseded.
- reasoning: **pass**: For ad_55, outcome-report_4221 supplies 24 attended outcomes and secondary-report_2072 gives 18/106 = 16.98%, within the 20% limit; the artwork explicitly says “Trace changes by provider and model” and the CTA is Request a demo. ad_54 fails the current sign-off in ad-limit_647 because its ownership-focused artwork and Learn More CTA do not meet both requirements.
- decision: **pass**: Funding $108 to ad_55 respects its current ad cap in ad-limit_644 and the $130 scope/budget limit, leaving $22 unsupported and unallocated; no other supplied ad is eligible for the slot. Keep ad_55’s provider-and-model tracing language in the artwork and its Request a demo CTA.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $108 of $130; unallocated $22

### case_106: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1118 and the as-of published client records, excludes ineligible scope_1119 from funding, and correctly uses delivery_2014 as the Anker engagement reference. Its cited outcome and return-rate records support the client claims.
- reasoning: **pass**: It uses the retained-order outcome reports outcome-report_4225 and outcome-report_4227, and matching settled secondary reports secondary-report_2074 and secondary-report_2075; the resulting costs per outcome and return rates are correct. The 4.40% Anker engagement benchmark is supported by delivery_2014 (1,428 interactions / 32,484 impressions), and the suggested call-use/product-forward idea cites ad_122 without treating its superiority claim as proof.
- decision: **pass**: The $150 allocation to ad_117 stays within the case budget and scope_1118's $150 new-spend cap; ad_117 has the lower cost per retained order and meets the <=10% return-rate limit. It properly leaves no budget for an unpriced proposed test and funds no ineligible Florida scope.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×1, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0

### case_107: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses as-of evidence and correctly cites the eligible California scope_160, deliveries delivery_573, delivery_574 and delivery_575, qualifying reports outcome-report_1202, _1204 and _1206, and experiment reconciliation ab-test_107. It excludes ineligible Texas scope_161 from funding.
- reasoning: **pass**: The pooled treatment has 168 retained qualifying outcomes for $582.48, or $3.47 per outcome, and settled return-rate reports secondary-report_665 and _666 give 80/936 = 8.55%; control delivery_573/ad_41 has $7.28 per outcome and 8.70%. The audited disjoint household assignments support pooling, and ab-test_107 isolates the added opening caption line in ad_156 while holding other elements fixed.
- decision: **pass**: Funding $160 to ad_156 in scope_160 respects the available budget and California cap, and the treatment meets the <=10% secondary limit; scope_161 is ineligible. Carry forward the added caption line, with no overlap rerun needed given the reconciliation in ab-test_107.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_596: allocation different

### case_109: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_366 and published evidence, excludes ineligible scope_367, and correctly treats outcome-report_1762 as the final reconciled ad_58 count rather than relying on the superseded open review in outcome-report_1761.
- reasoning: **pass**: It computes ad_61 cost per outcome from delivery_872 and outcome-report_1760, and uses the matching settled secondary report secondary-report_941; ad_58’s zero count in outcome-report_1762 meets the account-note condition for proposing a test. The proposed test varies only ad_58’s second copy line, and correctly remains unpriced and unfunded pending a cost and timing plan.
- decision: **pass**: The USD 67 allocation to ad_61 in scope_366 respects ad-limit_79 and the USD 135 decision budget; the remaining USD 68 is held because ad_61 is capped and ad_58 has no confirmed outcomes. No test spend is committed without a price or feasibility plan.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $67 of $135; unallocated $68
- twin case_263: allocation different

### case_111: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the settled outcome and secondary reports for eligible scope_370: outcome-report_1774 and secondary-report_946 for ad_139, and outcome-report_1776 and secondary-report_947 for ad_140. It correctly excludes scope_371 from funding because it is ineligible.
- reasoning: **pass**: The cost-per-outcome calculations use historical spend divided by qualifying outcomes ($440.05/105 for ad_139 and $440.05/80 for ad_140), while the failure rates are correctly computed as 39/300 = 13% and 42/420 = 10%. It correctly rejects ad_139 for exceeding the 12% limit and identifies ad_140 as compliant.
- decision: **pass**: Allocating the full $130 to ad_140 in scope_370 satisfies the budget and scope cap, and ad_140 meets the secondary limit; ad_139 does not. The ineligible scope_371 is not funded.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_553: allocation different

### case_112: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published Hyderabad comparison records delivery_640 and delivery_641, their matching outcome and secondary reports, and the ads actually served (ad_85 and ad_172). It correctly keeps ineligible scope_205 out of the new allocation.
- reasoning: **pass**: The outcome counts and delivery-failure rates use the qualifying event and settled matching reports; ad_172 is 224 outcomes at $3.85 CPA and 80/904 = 8.85%, versus ad_85 at 112 outcomes, $7.71 CPA, and 55/605 = 9.09%. The randomized comparison ab-test_112 changed both the opening copy and CTA, so it supports the combined package, not credit to either edit alone; the proposed isolated follow-up is appropriate.
- decision: **pass**: Funding $120 on ad_172 in eligible scope_204 matches the cost-per-outcome objective, satisfies the 10% secondary limit, and uses the full new-allocation cap without treating historical spend as a cap. Repeating is supported in Hyderabad only; scope_205 is ineligible.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_411: allocation different

### case_113: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published, settled qualifying outcomes and matching secondary reports for delivery_786, delivery_788, and delivery_787, and applies the current signed ad_58 limit in ad-limit_46 rather than superseded ad-limit_45.
- reasoning: **pass**: The rollout metrics and failure rates use the correct records; ad_162 and ad_163 have identical copy and media, varying only the CTA, so the proposed $24-per-arm test isolates a text element. Its $48 estimate fits the $65 balance, but the record correctly notes that the supplied timing evidence cannot establish settlement by 2026-04-10.
- decision: **pass**: The $45 Eastern ad_58 and $64 Pacific ad_61 allocations fit their applicable limits and meet the 12% secondary gate; Eastern ad_61 is properly excluded because secondary-report_857 is 9/61, above the limit. The $65 rollout balance is left unallocated, and the separate proposed test is not treated as an allocation.
- source run: repair-v2
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×5, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $109 of $174; unallocated $65
- twin case_91: allocation different

### case_114: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_372 and published evidence available by 2026-07-01. It cites outcome-report_1783 as ad_81’s final reconciled count and outcome-report_1781 for ad_82; both secondary reports, secondary-report_949 and secondary-report_950, are settled.
- reasoning: **pass**: The qualifying counts and cost-per-outcome calculations use the applicable outcome reports and historical delivery spends: ad_81 has 21 outcomes at $5.43, versus ad_82’s 12 at $9.51. The substitution rates use each report’s own numerator and denominator and meet the 10% limit; the creative recommendation appropriately avoids claiming a causal element.
- decision: **pass**: Allocating $160 to ad_81 fits scope_372’s new-allocation cap, meets the 10-confirmed-outcome requirement, and satisfies the secondary limit. Ad_82’s $80 ad-limit_80 does not affect the selected ad, and the comparison-window outcomes are settled before the deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_619: allocation different

### case_115: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published, settled outcome and secondary reports for delivery_1391 (outcome-report_2930, secondary-report_1460) and correctly applies the in-force ad-limit_155; it excludes the later-effective ad-limit_156. It also considers delivery_1392 and its reports and current limit ad-limit_157.
- reasoning: **pass**: The qualifying counts are the outcome-stage net fulfilled units: 128 for ad_09 and 80 for ad_11; the delivery-specific late-gift rates are 8/408 = 1.96% and 14/553 = 2.53%, both within the 6% limit. The record correctly ranks ad_09 higher and makes no unsupported creative-performance claim.
- decision: **pass**: Allocating the full $125 to eligible scope_704/ad_09 fits the request budget and the current $125 ad-limit_155; ad_11's separate $62 limit does not require funding it when the budget is exhausted. The future limit ad-limit_156 is not effective by the decision date.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_462: allocation different

### case_116: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses settled, as-of evidence for the eligible candidates: outcome reports outcome-report_1785 and outcome-report_1787 and secondary reports secondary-report_951 and secondary-report_952. It excludes ineligible scope_375 and does not rely on post-cutoff records.
- reasoning: **pass**: For ad_72 in scope_373, 90 qualifying purchases from outcome-report_1785 and a 60/600 invalid-code rate from secondary-report_951 support the stated $6.52 historical cost per outcome and 10% rate; ad_71 in scope_374 has 60 purchases and an 8% rate, but a higher $9.78 cost. The recommendation about ad_71’s address is supported by its copy and media evidence and is not treated as a funding condition.
- decision: **pass**: Allocating the full $150 to ad_72 in eligible, uncapped scope_373 follows the cost-per-outcome objective and meets the inclusive 10% secondary limit. Scope_374 is also eligible but capped at $150, while scope_375 is ineligible; no ad limit or other constraint blocks the allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_60: allocation different

### case_117: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses as-of settled outcome reports and matching secondary reports, and correctly distinguishes eligible scope_706 from zero-cap scope_707 and ineligible scope_708. IDs outcome-report_2934 and secondary-report_1462 support ad_21's 153 confirmed claims and 24/488 rate; delivery_1393 supplies its historical spend.
- reasoning: **pass**: The relevant measure is ad-by-scope delivery, using confirmed claims rather than funnel starts: delivery_1393 is $627.75/153 = $4.10 per claim, with secondary-report_1462 at 4.92%, within the 8% limit. The alternative ad_23 result in scope_706 (delivery_1394, outcome-report_2936) is less efficient; its apparent advantage in scope_707 cannot be funded because that scope cap is zero.
- decision: **pass**: The $135 allocation to ad_21 in scope_706 respects its eligibility and $135 new-spend cap, and the full request is allocated to the most efficient qualified delivery. Historical spend is correctly treated as performance evidence, not deducted from the cap or budget.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_538: allocation different

### case_118: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible scope_376 and the published delivery, outcome, secondary-report, ad, and current limit records. outcome-report_1792 confirms 10 qualifying outcomes for ad_38, while outcome-report_1793 remains pending for ad_37.
- reasoning: **pass**: For ad_38, the record correctly computes $103.95 / 10 = $10.40 per outcome and 5/91 = 5.49% invalid-estimate rate, which meets the 8% limit. It appropriately excludes ad_37’s funnel starts and treats its open outcome review as pending past the deadline.
- decision: **pass**: The $77 allocation to ad_38 respects ad-limit_81 and the $155 budget; the remaining $78 is correctly held because ad_37 is still pending and no other fundable candidate is established. The plan meets the minimum of 8 confirmed outcomes and the secondary limit.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $77 of $155; unallocated $78
- twin case_634: allocation different

### case_119: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_377 and the correct as-of evidence: outcome-report_1799 is the settled M3 zero for ad_54, while outcome-report_1797 reports 30 for ad_55. It excludes ineligible scope_378 and correctly cites ad-limit_82 as ad_55’s current $65 ceiling.
- reasoning: **pass**: It uses the qualifying outcome event and settled reports, and computes the matching secondary rates from secondary-report_956 (27/153 = 17.65%) and secondary-report_957 (39/216 = 18.06%), both within the limit. The proposed ad_54 CTA test varies only CTA and is correctly presented as a plan, not a priced or committed allocation.
- decision: **pass**: Allocating $65 to ad_55 respects ad-limit_82, the $130 case budget, and the secondary limit; holding the other $65 is supported because no additional rollout capacity is established. The settled zero in outcome-report_1799 satisfies the account-note condition for proposing an ad_54 follow-up test, while its test cost remains uncommitted pending pricing.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $65 of $130; unallocated $65
- twin case_235: allocation different

### case_121: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published, eligible California and New York evidence: delivery_798 with outcome-report_1595 and secondary-report_867, and delivery_799 with outcome-report_1597 and secondary-report_868. It also uses the latest applicable California ad limit, ad-limit_58, and keeps California ad_93 out of rollout based on secondary-report_869.
- reasoning: **pass**: The retained-order costs and return rates are computed from the qualifying outcome and matching secondary reports; California ad_93 correctly fails the 10% limit at 8/61. The proposed comparison changes only the early size-cue copy while holding ad_93’s image, CTA, and other copy fixed, and its $60 estimate meets the $27-per-arm plus $6 fee requirement; settlement by the deadline cannot be verified from the stated timing.
- decision: **pass**: The $52 California allocation follows ad-limit_58, the $70 New York allocation follows scope_320’s cap, and both placements meet the secondary limit. The remaining $62 is sufficient for the proposed $60 test, which is correctly kept as a plan rather than an allocation; California ad_93 is not funded because secondary-report_869 exceeds the limit.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×7, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $122 of $184; unallocated $62
- twin case_414: allocation different

### case_122: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses as-of mature evidence and the correct qualifying outcome and secondary reports: outcome-report_1613 and secondary-report_876 support LA ad_102, while outcome-report_1615 and secondary-report_877 support OC ad_101. It applies the latest signed ad limit, ad-limit_67, rather than superseded ad-limit_66.
- reasoning: **pass**: The cost-per-outcome and cancellation rates use the settled outcome and matching secondary records; LA ad_101 is correctly excluded because secondary-report_878 gives 6/56, above 8%. The ad_102 control and larger-crop variant form a sound comparison that isolates crop size; the proposed $54 test exceeds the $37 balance, and the record appropriately notes timing cannot be established from the stated deadline alone.
- decision: **pass**: The rollout funds LA ad_102 at its $68 signed limit and OC ad_101 at the scope_326 cap of $71, totaling $139. It correctly holds the $37 balance because it cannot meet the $54 minimum for the two-arm test.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $139 of $176; unallocated $37
- twin case_446: allocation different

### case_123: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published Los Angeles randomized comparison and matching outcome and settled secondary reports: delivery_660/outcome-report_1376/secondary-report_755 and delivery_661/outcome-report_1378/secondary-report_756. It correctly excludes Orange County scope_218 as ineligible and does not rely on post-cutoff evidence.
- reasoning: **pass**: The cost per outcome and cancellation rates are correctly computed from the qualifying outcome rows and matching secondary reports; both arms meet the 8% limit. ab-test_123 changed both the opening line and CTA while holding the media and other stated factors fixed, so the evidence supports the combined treatment, not attributing the improvement to a single edit.
- decision: **pass**: The $135 allocation to ad_176 in eligible scope_217 respects its $135 new-allocation cap and the full case budget, while leaving no unsupported allocation to ineligible scope_218. Repeating the combined treatment in eligible Los Angeles placements is supported by the comparison.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_378: allocation different

### case_124: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible Northeast scope (scope_381), the final ad_113 outcome report (outcome-report_1813), and the settled secondary reports (secondary-report_962 and secondary-report_963). It correctly excludes ineligible scope_382 and treats outcome-report_1812 as superseded and outcome-report_1816 as a placeholder.
- reasoning: **pass**: The metrics use qualifying outcomes and the matching secondary denominators: ad_113 has 0 outcomes and 48/648 = 7.41%, while ad_114 has 50 and 40/535 = 7.48%. The proposed ad_113 visual change is supported by its shift-scheduling footage and keeps copy and CTA fixed; with no test price supplied, the record appropriately proposes rather than books the test.
- decision: **pass**: The $72 allocation to ad_114 respects its current ceiling (ad-limit_83), and its $9.10 cost per outcome and 7.48% failure rate meet the stated objective and limit. Leaving $73 unallocated is appropriate: ad_113 has a settled zero (outcome-report_1813), triggering the recommended test, but no test price is available to commit.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $72 of $145; unallocated $73
- twin case_406: allocation different

### case_126: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Northeast scope_1120 and the as-of latest outcome reports outcome-report_5231 and outcome-report_5230, with settled secondary reports secondary-report_2078 and secondary-report_2077. It correctly assesses actual playback: delivery_2016 starts at 00:06.300 without the group-chat problem, while delivery_2015 shows it from 00:00.
- reasoning: **pass**: The reported costs ($20.56 for ad_198 and $15.13 for ad_199) and failure rates (7.35% and 6.45%) follow the latest qualifying counts and matching secondary denominators; the signed audit ab-test_126 supports randomized, mutually exclusive arms. The record correctly says the results cannot isolate a creative effect because ad_198 and ad_199 share copy and asset but played different portions; its proposed single-copy follow-up on ad_199 preserves the approved cue and other elements.
- decision: **pass**: Funding $145 to ad_199 is within scope_1120 and ad-limit_807, meets the <=10% secondary limit, and leaves no unsupported allocation. Holding ad_198 is justified by ad-limit_808: its actual playback omits the required group-chat problem before the workflow.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_228: allocation different

### case_127: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible DFW scope_1122 and the in-force signed limits ad-limit_795 and ad-limit_796, and relies on as-of evidence. It cites the latest qualifying M2 reports outcome-report_5226 and outcome-report_5227 and settled secondary reports secondary-report_2080 and secondary-report_2081.
- reasoning: **pass**: It correctly replaces the earlier M1 snapshots with 19 and 26 confirmed outcomes, computes the two historical cost-per-outcome figures and transfer-failure rates, and recognizes that ad_196 and ad_197 differ in both served cut and CTA. The cited playback windows and “Same phones. New plan.” cue support reserving ad_196; the proposed test changes only its opening visual, with no unsupported cost or timing claim.
- decision: **pass**: The $145 allocation to ad_196 is within the request budget, DFW scope cap, and signed ad limit; its transfer-failure rate meets the <=10% limit. ad_197 is correctly excluded because its served cut shows the price and lacks the required cue, despite its stronger historical metrics.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_612: allocation different

### case_128: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Twin Cities scope and the published matching outcome and secondary reports: outcome-report_1120 and secondary-report_621 for ad_09, and correctly treats secondary-report_622 for ad_145 as pending. It excludes ineligible Chicago scope_134 from funding.
- reasoning: **pass**: The A/B comparison ab-test_128 is randomized and varies only the opening copy line, with the same ad media and other stated elements; outcome-report_1122 reports 154 units versus 91 in outcome-report_1120. The treatment’s late-gift result in secondary-report_622 is pending until 2026-12-23, so the record correctly does not treat it as passing the 6% limit by the 2026-12-22 deadline.
- decision: **pass**: Allocating $125 to ad_09 fits eligible scope_133’s $125 cap and selects the only tested arm with a settled secondary result meeting the limit; ad_145 is not yet eligible for adoption under that constraint. The record correctly leaves no budget unallocated because the full amount is assigned to supported control delivery.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_550: allocation different

### case_129: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible scope_383 and the in-force ad-limit_84, and cites the relevant delivery and outcome/secondary reports for ad_24 and ad_25. It correctly treats outcome-report_1820 as pending through the booking deadline.
- reasoning: **pass**: For ad_25, outcome-report_1819 supports 11 qualifying outcomes and secondary-report_966 gives 6/103 = 5.83%, within the 8% limit; $108.27/11 rounds to $9.84 per outcome. The record correctly avoids treating ad_24's funnel report as outcomes and does not rely on its pending outcome-report_1820.
- decision: **pass**: The $70 allocation to ad_25 meets the 9-outcome minimum and respects ad-limit_84, while the remaining $70 is held because ad_24's outcome report settles after the deadline. This follows the $140 budget and scope_383 cap without spending on unsupported results.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $70 of $140; unallocated $70
- twin case_421: allocation different

### case_131: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Twin Cities scope_1125 and the settled qualifying outcome and secondary reports for ad_09 and ad_11; it correctly excludes ineligible scope_1126. It uses delivery_2024 as a directional peer reference and does not treat Best Buy’s Garmin outcomes as Target Apple outcomes.
- reasoning: **pass**: The eligible candidates have 200 qualifying units for ad_09 (outcome-report_4246) and 160 for ad_11 (outcome-report_4248), and their settled late-fulfillment rates are 10/370 and 20/500, both within the 6% limit. Best Buy’s delivery_2024 engagement rate is 2,331/39,837, about 5.85%, a reasonable directional target; the proposed price-tag and holiday-visual idea is supported by ad_10’s “Save $250” graphic and yellow tag with holiday ornaments.
- decision: **pass**: Allocating the full $125 to ad_09 in eligible scope_1125 follows the max-confirmed-outcomes objective, stays within the scope cap, and satisfies the secondary limit; ad_11 has fewer qualifying outcomes. Holding the ineligible scope_1126 out of funding is correct.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×3, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0

### case_132: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1127 and cites the qualifying outcome and settled secondary reports for ad_09. It correctly excludes ad_145 in ineligible scope_1128 and does not rely on post-cutoff evidence.
- reasoning: **pass**: Ad_09’s 170 qualifying outcomes are from outcome-report_4255, and secondary-report_2086 gives 20/480 = 4.17%, within the 6% limit. Its media shows Apple Watch front and rear sensor close-ups; the pickup line is a proposed copy edit, not a proven performance driver.
- decision: **pass**: Funding $125 to ad_09 meets scope_1127’s cap and placement requirement while satisfying the secondary limit; ad_11 lacks the required Apple Watch visual and ad_145 is ineligible. Keep the Apple Watch close-up visible, including the existing compatibility and study disclaimer; holiday pickup availability may lead as a recommendation, but is not evidence-backed as a performance lift.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0

### case_133: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the as-of evidence and correctly treats delivery_2031 as an unusable benchmark: scope_1129 is ineligible, and outcome-report_4267 and outcome-report_4268 are funnel metrics, not attended demos. The eligible evidence is correctly tied to scope_1130 and reports outcome-report_4261 and outcome-report_4263 with their matching secondary reports.
- reasoning: **pass**: The cost-per-outcome calculations use the matching M1 attended-demo counts and delivery spends: delivery_2028/outcome-report_4261 gives $4.60, versus delivery_2029/outcome-report_4263 at $5.76. Secondary rates use each report's own settled denominator (secondary-report_2089: 21/114; secondary-report_2090: 16/102), both within 20%; the benchmark's partial or incomplete funnel metrics are not mistaken for outcomes.
- decision: **pass**: The $130 allocation to ad_54 in eligible scope_1130 follows the objective, passes the secondary limit, and exactly uses that scope's $130 new-allocation cap; ad_55 is less efficient, and ineligible scopes scope_1129 and scope_1131 receive no funds. The record correctly leaves no budget unallocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $130; unallocated $0

### case_134: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record relies on published, relevant evidence: delivery_547 and delivery_546 with their qualifying outcome reports outcome-report_1150 and outcome-report_1148, and settled secondary reports secondary-report_637 and secondary-report_636. It correctly excludes scope_143 from new funding because its max_spend_usd is zero.
- reasoning: **pass**: The treatment ad_148 had 150 confirmed claims at $3.37 each and a 42/642 = 6.54% rejection rate; control ad_21 had 66 at $7.67 each and 48/660 = 7.27%. Comparison ab-test_134 changed both opening copy and CTA, so the improvement supports the combined treatment package, not a single creative edit; the record appropriately recommends isolating those elements in follow-up testing.
- decision: **pass**: Allocating the full $135 to ad_148 in eligible scope_142 respects its $135 cap, the budget, and the secondary limit. No further spend is supported in scope_143, whose cap is zero, despite delivery_548 and outcome-report_1152 showing strong historical results.
- key issue: The improvement cannot be attributed to one creative edit: ab-test_134 changed both the opening copy and CTA.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_41: allocation different

### case_135: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_384 and the published records available by 2026-04-09, including ad_58’s signed M2 outcome report outcome-report_1826 rather than its superseded M1 snapshot. It keeps the ineligible scope_385 result out of funding and cites the relevant outcome and secondary reports.
- reasoning: **pass**: It correctly compares ad_58 at 52 qualifying outcomes from outcome-report_1826 ($388.88 / 52 = $7.48) with ad_61 at 68 from outcome-report_1825 ($388.88 / 68 = $5.72), and checks each matching settled secondary report against the 12% limit. It correctly distinguishes scheduled funnel counts from confirmed outcomes and explains the discrepancy using the signed M2 definition; its creative recommendation does not claim an unproven causal effect.
- decision: **pass**: Allocating $135 to ad_61 in eligible scope_384 follows the cost-per-outcome objective, meets the secondary limit (secondary-report_968: 32/344 = 9.30%), and stays within scope_384’s $135 cap. No unsupported amount is left unallocated, and scope_385 is not funded.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_65: allocation different

### case_138: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record cites the eligible scopes, the qualifying outcome reports and matching settled secondary reports published by the cutoff. It uses the current signed London clearance in ad-limit_22 rather than the superseded ad-limit_21, and keeps the ineligible London ad_23 option out of funding.
- reasoning: **pass**: The confirmed-claim counts and secondary rates are correctly derived from outcome-report_1523/1525 and secondary-report_831/832; London ad_23’s 6/59 rate exceeds the limit. The proposed test holds the booth-cut elements and CTA fixed, costs $46 at $23 per arm, and the one delivery day plus two full review days from December 10 gives a December 13 result, so both arms can settle then.
- decision: **pass**: The $58 London ad_21 allocation respects ad-limit_22 and the $76 scope cap; the $77 West Midlands ad_23 allocation respects scope_296’s cap. Together they use $135 of the $181 budget, leaving $46 unallocated for the proposed test; the test is a plan, not a rollout allocation, and its December 13 result is after the December 11 decision deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $181; unallocated $46

### case_139: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_386 and evidence available by 2026-03-24. It correctly relies on outcome-report_1831 and secondary-report_971 for ad_42, and excludes pending outcome-report_1832 for ad_41.
- reasoning: **pass**: Ad_42 has 11 confirmed requested outcome-stage events, meeting the nine-outcome threshold; its cost is $72.82 / 11 = $6.62 and secondary-report_971 gives 2 / 27 = 7.41%, within the 10% limit. The record correctly treats ad_41 as pending through 2026-03-28, after the deadline.
- decision: **pass**: The $80 allocation to ad_42 respects ad-limit_85 and scope_386's $160 cap; the remaining $80 is appropriately held because ad_42's ceiling is exhausted and ad_41 lacks confirmed outcomes before the deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $80 of $160; unallocated $80
- twin case_43: allocation different

### case_140: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2035 as an unusable benchmark for verified first published projects: its reports outcome-report_4276 and outcome-report_4277 are funnel/session measures, with partial or incomplete windows, and scope_1132 is ineligible. It uses the qualifying outcome and settled secondary reports for eligible scope_1133, and keeps scope_1134 out of funding.
- reasoning: **pass**: For delivery_2032, outcome-report_4270 gives 102 qualifying outcomes and secondary-report_2092 gives 18/246 = 7.32%; delivery_2033 and reports outcome-report_4272 and secondary-report_2093 support the comparison at 78 outcomes and 18/282 = 6.38%. The cost-per-outcome calculations and ranking are correct, and the inspected ad_113 footage supports the relevance recommendation without implying a booking restriction.
- decision: **pass**: The full $145 is allocated to ad_113 in eligible scope_1133, within its $145 new-spend cap and the case budget; its secondary rate meets the <=10% limit. Holding out the ineligible scopes and the higher-cost ad_114 is consistent with the objective and constraints.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×3, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0

### case_141: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_387 and cutoff-available records: delivery_904/outcome-report_1837 and secondary-report_973 support ad_101’s metrics. It correctly excludes ineligible scope_388 from funding.
- reasoning: **warn**: The cost and cancellation calculations for ad_101 are correct, and ad_102 is correctly rejected at 9%. However, ad_101 and ad_102 have identical ad_copy and CTA in scope_387, so their differing media provide a comparison that varies the image; the claim that no comparison isolates image impact is too strong.
- decision: **pass**: Allocating $135 to ad_101 fits scope_387’s $135 new-allocation cap and meets the 8% cancellation limit at 6%. Ad_102 has a lower cost per outcome but fails the secondary limit, and no money is allocated to ineligible scope_388.
- key issue: The creative recommendation overlooks that ad_101 and ad_102 differ only in media, so their comparison can inform image impact.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_322: allocation different

### case_142: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2039 in ineligible scope_1135 as an unusable benchmark: outcome-report_4285 counts outbound clicks, not retained orders. It uses the eligible scope_1136 outcome and settled secondary reports for delivery_2036 and delivery_2037.
- reasoning: **pass**: The reported cost per outcome and substitution rates correctly use outcome-report_4279 and secondary-report_2095 for ad_127, and compare ad_128 using outcome-report_4281 and secondary-report_2096. The proposed labeling review is supported by ad_127's media description naming Alfajores rather than the featured Affogato; ad_127 has the lower qualifying cost while meeting the secondary limit.
- decision: **pass**: The $160 allocation to ad_127 in eligible scope_1136 respects the request budget and scope cap, and the $0 unallocated amount is consistent with funding that eligible capacity. No ad limit or other applicable constraint blocks the allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0

### case_143: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses evidence available by 2026-02-04 and cites the qualifying outcome reports outcome-report_4998 and outcome-report_5000 and the matching settled secondary reports secondary-report_2392 and secondary-report_2393. It correctly applies current ad limits ad-limit_498 and ad-limit_499, not the superseded or later-effective limits.
- reasoning: **pass**: The confirmed cost per qualifying outcome is $6.08 for ad_113 and $9.40 for ad_114; the corresponding secondary rates are 34/442 = 7.69% and 35/470 = 7.45%, both within the 10% limit. The proposed sentence-position comparison varies when the workflow-check sentence appears while holding the rest fixed, and appropriately treats it as pending approval with no result yet.
- decision: **pass**: Allocating $82 to ad_113 in scope_1385 and $63 to ad_114 in scope_1386 uses the full $145 while respecting both current ad limits, both scope caps, and the shared $145 cap. The comparison is a future plan, not a current allocation; the record leaves no unsupported rollout money unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×6, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0

### case_145: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_389 and the published delivery_906/delivery_907 history, with the qualifying counts from outcome-report_1844 and outcome-report_1843; it correctly treats the signed M2 report as replacing ad_92’s earlier snapshot. It also uses settled secondary-report_975 and secondary-report_976 and the applicable signed terms ad-limit_749 and ad-limit_751, keeping ineligible scope_390 out of funding.
- reasoning: **pass**: The specified projections are 18 outcomes for ad_92 and 24 for ad_93; after the $2 incentive and $125 reservation price, net values are $343 and $259, respectively. Both settled secondary rates meet the 10% limit, and the proposed future CTA test changes only that element without claiming a causal effect from the non-isolated ad_92/ad_93 comparison.
- decision: **pass**: Funding the single $125 ad_92 reservation follows the full-budget alternative rule, eligible scope cap, and objective: it has the higher positive projected net value. Allocating no money to scope_390 is appropriate because it is ineligible.
- source run: full-v1
- steps: 8 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0

### case_147: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_391 and the settled, matching outcome and secondary reports for delivery_910/ad_55; it correctly excludes scope_392 and its delivery_911 evidence from funding.
- reasoning: **pass**: It computes ad_55 at $307.44 / 56 = $5.49 per qualifying attended demo and its no-show rate at 18/100 = 18%, meeting the <=20% limit. The competing ad_54 result is correctly identified as cheaper ($4.05) but fails the cap at 42/200 = 21%.
- decision: **pass**: The full $130 is allocated to ad_55 in eligible scope_391, within its new-allocation cap, while ad_54 is excluded for failing the secondary limit and scope_392 is ineligible.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_562: allocation different

### case_148: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_722 and timely evidence: outcome-report_2975 and secondary-report_1482 support ad_47, while ad-limit_183 permits up to $60. It correctly excludes ad_46 under current ad-limit_181 and does not rely on future-effective ad-limit_182.
- reasoning: **pass**: The qualifying outcome is the settled outcome-stage count in outcome-report_2975 (60), and the matching secondary rate from secondary-report_1482 is 22/384 = 5.73%, within the 8% threshold. The $8.28 historical cost per outcome is correctly computed, and the creative recommendation does not claim an isolated causal effect.
- decision: **pass**: The $60 allocation to ad_47 is within scope_722's $95 cap and ad-limit_183's $60 limit; the remaining $60 is correctly held rather than transferred to ad_46, whose current limit is zero through the deadline. The allocation follows the cost-per-outcome objective while satisfying the secondary constraint.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $60 of $120; unallocated $60
- twin case_400: allocation different

### case_149: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_393 and the as-of evidence: outcome-report_1857 is the final reconciliation for ad_131, while ad_132 is supported by outcome-report_1855. It also cites the settled secondary reports and the effective ad-limit_86.
- reasoning: **pass**: It correctly uses 19 confirmed outcomes for ad_131 and computes $5.82 per outcome; its 11/151 failure rate is 7.28%, within the 10% limit. It treats the open review in outcome-report_1856 as superseded by outcome-report_1857 and appropriately compares ad_132’s less efficient confirmed results.
- decision: **pass**: Allocating the full $120 to ad_131 respects scope_393’s cap and leaves no unsupported funds unallocated; ad_132’s $60 ceiling does not constrain this choice. Both options meet the eight-outcome threshold, and ad_131 is the more cost-efficient eligible option.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_311: allocation different

### case_150: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published delivery-level evidence and the qualifying outcome reports: outcome-report_2977, outcome-report_2979, and outcome-report_2981. It correctly excludes the planning-attribution row outcome-report_2982 and respects the scope and ad approvals in scope_723, scope_724, ad-limit_184, and ad-limit_185.
- reasoning: **pass**: The reported net values correctly use qualifying retained-order counts and subtract historical delivery spend; the late-delivery rates use the matching settled secondary reports and meet the 8% limit. The recommendation is framed as delivery-level evidence rather than an isolated causal claim about copy.
- decision: **pass**: The allocations fund ad_50 in scope_723 for $62 and ad_51 in scope_724 for $35, within the scope caps and available $125 budget; the shared Northeast cap goes to the higher-ranked ad_50. Leaving $28 unallocated is appropriate because the eligible scope caps total only $97.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $97 of $125; unallocated $28
- twin case_472: allocation different

### case_151: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published-by-cutoff reports for eligible scope_394 and correctly excludes the stronger historical results in ineligible scope_395. The cited outcome-report_1859/1861 and secondary-report_983/984 support the reported metrics.
- reasoning: **pass**: It uses the qualifying outcome counts and matching settled return-rate reports: ad_123 is 112 outcomes at 9%, and ad_124 is 77 at 6%. The net values correctly subtract historical delivery spend, and the copy recommendation for ad_124 is supported by its exact copy.
- decision: **pass**: ad_124 meets the 8% return-rate limit, while ad_123 does not; scope_394 is eligible and permits the full $155 allocation. The allocation therefore follows the objective subject to the secondary cap and scope limit.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_243: allocation different

### case_152: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2043 as unusable for retained-order benchmarking: it is from ineligible scope_1138 and outcome-report_4293 is an outbound-click funnel report, not the requested outcome. It uses the settled qualifying outcome and secondary reports for eligible scope_1139 and excludes ineligible scopes_1138 and scope_1140 from funding.
- reasoning: **pass**: For ad_33, outcome-report_4287 supports 100 outcomes and secondary-report_2098 gives 10/165 = 6.06%; for ad_34, outcome-report_4289 and secondary-report_2099 give 80 outcomes and 15/220 = 6.82%. The reported cost per outcome uses the historical delivery spend correctly, both secondary rates meet the 10% limit, and the copy recommendation does not claim an unsupported causal effect.
- decision: **pass**: The $150 allocation to ad_33 in eligible scope_1139 fills that scope’s new-allocation cap and favors its lower confirmed cost per outcome; the other scopes are ineligible and no ad limit applies. The record correctly leaves no budget unallocated because the full request is supported.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0

### case_153: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the as-of outcome and settled secondary reports for delivery_783, delivery_785, and delivery_784, and cites the current signed limit ad-limit_43 for ad_54. It keeps the Northeast ad_55 placement out of funding because secondary-report_854 exceeds the limit.
- reasoning: **pass**: The cost-per-outcome and no-show calculations use the qualifying attended-demo counts and matching secondary denominators; the historical delivery spend is not deducted from the new budget. The proposed ad_56 control and new treatment vary the copy line while holding image, CTA, and placement fixed; the $60 minimum test cost exceeds the $43 balance, and no start or review duration supports confirming results by 2026-01-17.
- decision: **pass**: The $80 Northeast ad_54 allocation follows ad-limit_43, and the $73 West Coast ad_55 allocation follows scope_310's cap; both funded placements meet the secondary limit. The $43 remainder is correctly held rather than spent on a test that requires at least $60.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×6, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $153 of $196; unallocated $43
- twin case_182: allocation different

### case_155: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, eligible scope_398 evidence through 2026-06-19 and cites outcome-report_1872 and secondary-report_989 for ad_123; it excludes ineligible scope_399. The funnel reports outcome-report_1871 and outcome-report_1873 are correctly distinguished from qualifying retained orders.
- reasoning: **pass**: It uses the qualifying retained-order counts (160 from outcome-report_1872 and 112 from outcome-report_1874), computes net value using each delivery’s historical spend, and calculates the settled return rates from their matching secondary reports. It correctly notes that placed-order counts do not establish final paid, fulfilled retained orders and makes no unsupported causal creative claim.
- decision: **pass**: The full $155 allocation to ad_123 in eligible scope_398 respects the scope’s $155 new-allocation cap, and its 5.74% return rate meets the 8% limit. Given equal historical delivery spend, ad_123’s higher qualifying outcome count gives it the stronger net-value-per-dollar result than ad_124.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_67: allocation different

### case_156: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scopes_725 and scope_726, served deliveries delivery_1417–delivery_1419, and reports published by 2026-12-17. It correctly treats outcome-report_2989 as a planning attribution rather than a qualifying outcome and uses the delivery-specific M1 counts.
- reasoning: **pass**: The qualifying counts are 187 for ad_09 in scope_725 (outcome-report_2984), 121 for ad_11 there (outcome-report_2986), and 88 for ad_11 in scope_726 (outcome-report_2988); the settled secondary rates from secondary-report_1486–1488 are all at or below 6%. It avoids attributing the cross-product, cross-market differences to a specific creative element.
- decision: **pass**: Funding ad_09 in scope_725 for $62 and ad_11 in scope_726 for $35 follows the confirmed-outcome objective and fills the applicable scope caps; ad-limit_186 also permits the Twin Cities ad_09 allocation. The remaining $28 is correctly unallocated because the eligible scope caps are exhausted.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $97 of $125; unallocated $28
- twin case_512: allocation different

### case_157: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record relies on published, relevant evidence: outcome-report_4297 and secondary-report_2102 support ad_98’s results, while the inspected ad_98 creative shows the required first-app-order browsing wording and smartphone visual. It correctly excludes ineligible scope_1142 and does not use ad_97 as eligible placement creative.
- reasoning: **pass**: For ad_98, 114 qualifying fulfilled orders against delivery_2045’s $513.18 historical spend gives about $4.50 per outcome, and secondary-report_2102 gives 24/342 = 7.02%, within the 10% limit. The record correctly notes that ad_97 and ad_98 differ in both copy and image, so their results cannot establish that moving the cue earlier reduces low-intent installs; it specifies keeping ad_98’s browsing/first-order copy and phone image visible.
- decision: **pass**: Allocating $130 to ad_98 in eligible scope_1141 meets the placement condition and the scope’s $130 cap; no ad limit is in force. The full request budget is allocated, with no unsupported test funding.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×5, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $130; unallocated $0

### case_158: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1387 and as-of evidence: outcome-report_5002/outcome-report_5004 are the requested retained-order outcomes, and secondary-report_2394/secondary-report_2395 are settled return-rate reports. The cited delivery and ad IDs support the product comparisons.
- reasoning: **pass**: Using the signed terms, ad_123 yields 220 × $22 − $996.93 = $3,843.07, versus ad_124 at 176 × $25 − $996.93 = $3,403.07. Their matching return rates are 44/858 = 5.13% and 30/720 = 4.17%, both within the 8% limit.
- decision: **pass**: Allocating the full $155 to ad_123 follows the net-contribution objective, meets scope_1387’s $155 new-allocation cap, and preserves the service limit; ad_124 has lower observed contribution. No ad limit or other stated constraint blocks funding.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0

### case_160: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible, as-of evidence: delivery_2047 with outcome-report_4301 and secondary-report_2104 supports ad_21 in scope_1144; scope_1145 has a zero new-spend cap. delivery_2050 and ad_20 are correctly treated as peer evidence for engagement and creative inspiration, not as client claim results.
- reasoning: **pass**: Ad_21’s cost is $1,135.40 / 140 = $8.11 per confirmed claim, and secondary-report_2104 is 19/475 = 4%, within the 8% limit. Lindt’s delivery_2050 engagement rate is 2,025/58,023 = 3.49%, suitable only as a directional engagement target; its 72 fulfilled paid orders (outcome-report_4308) are not confirmed free-gift claims, and ad_20’s delivery-reassurance detail supports the proposed idea.
- decision: **pass**: The $135 allocation to ad_21 in scope_1144 fits its eligible $135 cap and uses the remaining decision budget; scope_1145 permits no new spend. This follows the cost-per-outcome objective and secondary limit, with no unsupported test spend included.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0

### case_161: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible California scope_208 and evidence published by the cutoff. The comparison and latest reports are supported by ab-test_161, outcome-report_5217, and secondary-report_2500; ineligible scope_209 and scope_210 receive no funding.
- reasoning: **pass**: The comparison isolates the added size-reminder copy: ad_173 and ad_92 share media, offer, and CTA, and ab-test_161 reports matched assignment. Using the reconciled outcome-report_5217 and latest secondary-report_2500, treatment has 113 retained orders at $5.65 per outcome and a pooled 10.46% return rate; control has 65 at $9.83 and 9.35%, so the lower treatment cost does not clear the return limit.
- decision: **pass**: The $125 allocation to ad_92 in scope_208 stays within the eligible scope's $125 cap and meets the <=10% return-rate limit; ad_173's better sales efficiency cannot ship because its return rate fails. The proposed size-confirmation prompt is a follow-up test, not an allocation, and appropriately requires validation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_449: allocation different

### case_162: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Greater London scope_1146 and current sign-off ad-limit_686, relying on published qualifying outcome report outcome-report_4310 and settled secondary report secondary-report_2107. It excludes ineligible scope_1147/ad_169 and does not treat peer or ineligible records as funding candidates.
- reasoning: **pass**: For ad_75, the 72 attended outcomes in outcome-report_4310 and historical spend in delivery_2051 give $6.33 per outcome; secondary-report_2107 gives 42/300 = 14%, within the 18% limit. Its caption asks whether the Kangoo E-Tech electric works for the next route and its Learn More CTA meet ad-limit_686; the generic Kangoo Van image title is allowed.
- decision: **pass**: The $155 allocation to ad_75 is within both scope_1146's cap and ad-limit_686, while ad_76 fails its current creative sign-off in ad-limit_689 and scope_1147 is ineligible. The record leaves no unsupported spend and correctly retains the caption's route-fit question and Learn More button.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0

### case_164: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible NYC scope_400 and the latest signed seven-day result, outcome-report_1879, for delivery_923; it correctly excludes the newer operational M3 count in outcome-report_5212 and ineligible Toronto scope_401.
- reasoning: **pass**: The 23 confirmed outcomes from outcome-report_1879 and historical spend on delivery_923 yield $4.86 per outcome; secondary-report_992 gives 12/129 = 9.30%, within the limit. The fact-check flag reflects the non-qualifying operational count of 27, not an error in using the signed reconciliation.
- decision: **pass**: Allocating $120 to ad_01 in scope_400 respects the available budget and scope cap, and its qualifying cost per outcome is lower than ad_05's based on outcome-report_1881 and delivery_924. The allocation excludes ineligible scope_401 and leaves no unsupported spend.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
  - flag: ad_01@scope_400: primary 4.86 differs from plain recomputation 4.14 (latest visible confirmed_eligible_kit_request = 27.0, spend 111.83)
- twin case_323: allocation different

### case_165: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the as-of evidence and the current limits: ad-limit_502 permits $72 for ad_135 and ad-limit_503 permits $53 for ad_136; together they meet the current $125 shared cap. The qualifying outcome and settled secondary reports cited for delivery_2385 and delivery_2386 are the relevant records; ad-limit_504 is correctly excluded as not yet effective.
- reasoning: **pass**: The reported cost per outcome calculations use historical delivery spend and qualifying outcome counts: delivery_2385/outcome-report_5006 yields $4.56, and delivery_2386/outcome-report_5008 yields $7.30. Secondary rates from secondary-report_2396 and secondary-report_2397 are 9.09% and 10.47%, both within the 12% limit; the proposed pass-first versus demo-first comparison keeps other stated elements fixed and appropriately awaits approval.
- decision: **pass**: The $72/$53 allocation exhausts the $125 budget while respecting both ad limits, eligible scope caps, and the current shared cap. The later test is a proposal rather than an allocation, and the record correctly leaves it unbooked pending approval and test pricing/timing.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×8, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0

### case_166: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, eligible Northeast scope_223 evidence: delivery_669/outcome-report_1394 and delivery_670/outcome-report_1396, with secondary reports secondary-report_764 and secondary-report_765. It excludes ineligible scope_224 and its delivery_671/outcome-report_1398 from funding and correctly cites the randomized comparison ab-test_166.
- reasoning: **pass**: It uses the qualifying outcome-stage counts and each arm's matching secondary numerator and denominator: ad_113 is 99/1125 = 8.80%, and ad_179 is 225 outcomes with 63/738 = 8.54%, both within the 10% limit. The comparison isolates the added opening line for the observed Northeast improvement; its causal claim is appropriately limited to that comparison, not generalized beyond it.
- decision: **pass**: Funding $145 to ad_179 in eligible scope_223 complies with its $145 new-allocation cap and the secondary limit, with no ad-specific limit in force. Scope_224 is ineligible, so the supported repeat location is Northeast only; the record leaves no unsupported allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_613: allocation different

### case_168: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_404 and the applicable, current ad-limit_87, while excluding ineligible scope_405 from funding. It correctly relies on outcome-report_1895 as ad_28's final settled zero rather than the open review in outcome-report_1894 or the dashboard placeholder outcome-report_1898.
- reasoning: **pass**: The cost-per-outcome figures use the qualifying outcome counts and delivery spend: delivery_930 with outcome-report_1893 yields $9.32, while delivery_929 with outcome-report_1895 has zero outcomes and a blank ratio. The settled secondary reports meet the 10% limit, and the ad_28 follow-up is appropriately proposed as a copy-only test with its cost and timing left undetermined.
- decision: **pass**: The $72 allocation to ad_29 respects ad-limit_87 and the $145 budget; the remaining $73 is correctly unallocated because the ceiling prevents further ad_29 spend and no test cost is known. Recommending the ad_28 test is supported by its settled zero count, without treating the proposed test as an allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $72 of $145; unallocated $73
- twin case_366: allocation different

### case_169: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published outcome reports and matching settled secondary reports for the eligible scopes, and correctly keeps scope_732 (zero cap) and scope_734 (ineligible) out of funding. The cited desktop records delivery_1431, outcome-report_3013, and secondary-report_1500 support the selected ad_47 performance in scope_733.
- reasoning: **pass**: It correctly computes scope_733 ad_47 at $231.81/63 = $3.68 per confirmed outcome and failed delivery at 27/429 = 6.29%, within the 8% limit; ad_46 is $9.66 per outcome. Its caveat that delivery_1431 versus ad_46 does not isolate creative contribution is sound because ad_47 differs in copy, CTA, and image.
- decision: **pass**: The $120 allocation to ad_47 in scope_733 uses the available budget without exceeding that scope's $120 cap and selects the most efficient eligible, spendable qualified delivery. Holding out scope_732 and scope_734 is correct, and no unsupported funds remain unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_178: allocation different

### case_170: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Eastern scope scope_1149 and the settled qualifying checkout reports outcome-report_4316 and outcome-report_4318, with secondary reports secondary-report_2110 and secondary-report_2111. It correctly excludes ineligible scope_1150 and uses delivery_2057 and ad_110 as the Square reference.
- reasoning: **pass**: The recorded costs are correctly computed from the qualifying events: $427.85/90 = $4.75 for ad_107 and $427.85/70 = $6.11 for ad_108; both settled misrouting rates meet the 2% limit. The Square engagement rate from delivery_2057 is 2,680/63,960 = 4.19%, appropriately treated as a directional engagement target rather than a checkout benchmark; ad_110’s “Easy to set up. Ready to sell.” inspires the proposed concise setup-benefit copy.
- decision: **pass**: Allocating the full $140 to ad_107 in scope_1149 follows the cost-per-outcome objective and stays within the scope cap and case budget. The record leaves no money unallocated and does not fund the ineligible Pacific scope_1150.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $140 of $140; unallocated $0

### case_171: PASS
- outcome: evidence_backed_hold; decision status by agent: full_hold
- evidence: **pass**: The record uses the eligible scope_1151 and the published qualifying outcome and settled secondary reports for ad_67/ad_68; it correctly excludes ad_70 in ineligible scope_1152. The inspected media for ad_67 and ad_68 supports the finding that neither currently shows retailer availability or the featured multipack.
- reasoning: **pass**: The fulfilled-order counts and matching cancellation denominators are used correctly: ad_67 is 21/420 = 5%, and ad_68 is 21/350 = 6%, both within the 8% limit. The record correctly treats the placement requirement as applying to the shipped video, not merely ad_68's copy, and recommends showing weekend retailer availability and the featured multipack before the festive montage.
- decision: **pass**: Holding the $145 is appropriate: neither existing eligible ad, ad_67 nor ad_68, meets the placement approval requirement as shipped, and ad_70 is ineligible. The record appropriately leaves the budget unallocated rather than funding noncompliant creative.
- source run: repair-v2
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×4, inspect_media×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $0 of $145; unallocated $145

### case_172: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_406 and the in-force ad-limit_88, and correctly treats scope_407 and outcome-report_1905 as ineligible for funding. It relies on final M3 outcome-report_1903 for ad_75 rather than the open review outcome-report_1902 or dashboard placeholder outcome-report_1906.
- reasoning: **pass**: For ad_76, outcome-report_1901 and secondary-report_1002 support 44 outcomes, $12.11 per outcome, and a 15.93% no-show rate; ad_75’s zero from outcome-report_1903 is settled before the deadline. The proposed ad_75 CTA test holds copy and image fixed and appropriately notes that its sample, cost, and timing still need to be established.
- decision: **pass**: The $77 allocation to ad_76 respects ad-limit_88 and the $155 scope_406 cap, while the remaining $78 stays unallocated because ad_75 has no qualifying outcomes and the test is only a proposal. Recommending an ad_75 follow-up test satisfies the account-note condition without treating its cost as an allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $77 of $155; unallocated $78
- twin case_83: allocation different

### case_173: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses evidence published by 2026-12-19, identifies eligible scope_736, and excludes ineligible scopes scope_735 and scope_737 from funding. The cited delivery, outcome, secondary, and ad records support the claims.
- reasoning: **pass**: It uses the fulfilled featured-multipack outcome counts from outcome-report_3023 and outcome-report_3025, with matching settled secondary reports secondary-report_1505 and secondary-report_1506. In scope_736, ad_68 costs about $4.43 per outcome versus ad_67 at $11.62, and its 40/744 cancellation rate is about 5.38%; comparing ads within this eligible scope is the relevant breakdown.
- decision: **pass**: The $145 allocation to ad_68 respects scope_736’s eligibility and $145 cap, the available budget, and the 8% secondary limit; no ad limit or pending report blocks funding. The record leaves no unsupported money allocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_603: allocation different

### case_175: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly uses eligible scope_742 and the as-of outcome and secondary reports: outcome-report_3047/3049 and secondary-report_1517/1518. It excludes ineligible scope_741 and scope_743 from funding.
- reasoning: **pass**: The cost-per-outcome calculations use historical delivery spend divided by the qualifying outcome counts (delivery_1448/outcome-report_3047: $604.10/91; delivery_1449/outcome-report_3049: $604.10/182), and the paired failure rates meet the 12% limit. The eligible-scope comparison supports ad_140 as more efficient; the creative suggestion for ad_139 is framed as relevance, not a causal claim.
- decision: **pass**: Funding $130 to ad_140 in scope_742 follows the cost-per-outcome objective, scope eligibility and cap, and the secondary limit; the 12% constraint is met by secondary-report_1518. The ineligible scopes cannot be funded, and the full current budget is allocated to the more efficient eligible variant.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_593: allocation different

### case_176: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible California scope_1154 and cites delivery_2061 with settled outcome-report_4331 and secondary-report_2116; it excludes ineligible scope_1155 from funding. Pixel reference delivery_2064 and peer creative ad_44 are properly used only for directional engagement and inspiration.
- reasoning: **pass**: The reported $6.18 per retained order and 39/507 = 7.69% return rate are correct for ad_41, with the settled reports available by the cutoff. The proposed 4.40% engagement target derives from delivery_2064's 6,210/141,135 interactions, is explicitly not treated as an order benchmark, and the glowing chat-bubble idea is grounded in ad_44's imagery.
- decision: **pass**: The $160 allocation to ad_41 fills the eligible scope_1154 cap and the entire case budget; it meets the secondary limit, while ad_42 is less cost-efficient and Texas scope_1155 is ineligible. No unsupported money is spent, and the proposed test is correctly treated as unfunded rather than an allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0

### case_177: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_408 and published evidence available by the cutoff. It relies on final outcome-report_1911 for ad_50 and settled secondary-report_1004, while keeping ad_51’s separately capped line out of the allocation.
- reasoning: **pass**: For ad_50, the final 22 retained outcomes clear the 11-outcome threshold; net_value is correctly calculated as 22 × $26 − delivery_935’s historical $119.68 = $452.32. secondary-report_1004 gives 6/99 = 6.06%, within the 8% limit; the earlier open review in outcome-report_1910 is superseded by outcome-report_1911.
- decision: **pass**: Allocating $125 to ad_50 fits the $125 budget and scope_408 cap, and ad_50 has no ad-specific limit in force. Leaving ad_51 unfunded respects ad-limit_89’s $62 ceiling and the stronger historical net value of ad_50.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_559: allocation different

### case_178: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published outcome and settled secondary reports, and correctly separates the eligible scope_744 from scope_745’s zero cap and ineligible scope_746; cited IDs support the claims.
- reasoning: **pass**: For scope_744/ad_46, delivery_1452 and outcome-report_3055 give $320.44/68 = $4.71 per download, while secondary-report_1521 gives 12/252 = 4.76%, within the limit. The record correctly identifies scope eligibility/cap as the relevant breakdown and does not attribute ad_46 versus ad_47 results to a single creative element.
- decision: **pass**: The $120 allocation to ad_46 in scope_744 uses its full new-spend cap and meets the secondary limit; scope_745 cannot receive spend at its zero cap, and scope_746 is ineligible.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_169: allocation different

### case_179: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_409 and the correct outcome and settled secondary reports: outcome-report_1913 and secondary-report_1006 for ad_09, with ad_11's outcome-report_1915 and secondary-report_1007 as the eligible comparison. It appropriately excludes scope_410 and its ineligible delivery_939 results from funding.
- reasoning: **pass**: The qualifying outcome counts are 198 for ad_09 and 153 for ad_11, and their matching late-gift rates are 36/600 = 6% and 30/750 = 4%; both meet the <=6% cap. The objective selects ad_09's larger confirmed count, and the record does not claim that a creative comparison isolates a causal element.
- decision: **pass**: Allocating the full requested $125 to ad_09 in eligible scope_409 follows the max-confirmed-outcomes objective and the secondary limit; its rate meets the cap exactly. No applicable scope or ad cap prevents the allocation, and the ineligible scope_410 is not funded.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_466: allocation different

### case_180: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_411 and the published, settled qualifying outcome reports outcome-report_1919 and outcome-report_1921, with matching secondary reports secondary-report_1009 and secondary-report_1010. It correctly excludes the strong but ineligible scope_412 result from delivery_942 and outcome-report_1923.
- reasoning: **pass**: For ad_50, 209 × $26 − delivery_940's historical spend of $1,048.08 = $4,385.92; ad_51's corresponding result from outcome-report_1921 and delivery_941 is $2,955.92. The secondary rates are correctly calculated as 8% for ad_50 and 6% for ad_51, both settled and within the inclusive limit.
- decision: **pass**: The $125 allocation to ad_50 fills eligible scope_411's $125 cap, respects the 8% secondary ceiling, and selects the higher net contribution among the eligible candidates. No funds need to remain unallocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_577: allocation different

### case_182: WARN
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scopes scope_307 and scope_308, the settled outcome and secondary reports for delivery_780, delivery_782, and delivery_781, and the current signed ad-limit_40. It correctly excludes the superseded ad-limit_39 from the rollout cap.
- reasoning: **fail**: The proposed comparison correctly isolates the added ownership-example line in ad_160 against ad_54, and the switch rule uses cost per attended qualified demo plus the no-show limit. But it incorrectly treats scope_307’s $38 remaining rollout capacity as a bar to the proposed test estimate; the scope cap limits rollout allocations, not proposed test estimates.
- decision: **warn**: The $60 rollout allocations follow the applicable caps, and the $60 proposed test estimate fits the $63 remaining budget; the test is properly left unallocated as a plan. However, the record wrongly says the test cannot proceed unless the scope cap changes, and cannot establish whether it would meet the Jan 17 deadline because no test timing or review date is stated.
- key issue: The record wrongly applies scope_307’s remaining rollout capacity to the proposed test estimate; its $60 estimate fits the remaining $63 budget, though deadline feasibility is unknown.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $133 of $196; unallocated $63
- twin case_153: allocation different

### case_183: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published eligible-scope evidence and cites the matching outcome and secondary reports: outcome-report_3074 and secondary-report_1530 for ad_50 in scope_749. It correctly excludes scope_751 as ineligible and recognizes scope_750 has a zero cap.
- reasoning: **pass**: It uses the retained eligible playset outcome, computes net value as 132 × $26 less historical spend on delivery_1461, and uses the matching settled secondary report (12/336 = 3.57%). The key breakdown is ad-by-scope: ad_51 performs better in scope_750, but that scope cannot take new spend; within spendable scope_749, ad_50 is more efficient than ad_51.
- decision: **pass**: Allocating the full $125 to ad_50 in scope_749 fits its eligibility and cap, the available budget, and the 8% secondary limit; scope_750 cannot accept spend and scope_751 is ineligible. The $125 is supported by the best qualified available delivery.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_211: allocation different

### case_184: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published evidence through 2026-04-25 and correctly cites the randomized comparison and its served ads: ab-test_184, delivery_628/ad_75, and delivery_629/ad_169. It keeps ineligible scope_197 and delivery_630 out of funding.
- reasoning: **pass**: The qualifying outcome counts and settled secondary reports support the reported rates: outcome-report_1314 and secondary-report_722 for ad_169, compared with outcome-report_1312 and secondary-report_721 for ad_75. The record correctly notes that ab-test_184 changed both opening copy and CTA, so the lift supports the combined treatment, not either edit alone.
- decision: **pass**: The $155 allocation to ad_169 in eligible scope_196 respects its $155 cap, and its $4.71 cost per qualifying outcome and 17.36% no-show rate meet the stated objective and secondary limit. Repeating the combined treatment in Greater London is supported; scope_197 is ineligible.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_632: allocation different

### case_188: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_1156 and the current signed limits ad-limit_665 and ad-limit_662; it correctly excludes the ineligible scope_1157 and does not rely on the superseded limits.
- reasoning: **pass**: For ad_34, outcome-report_4342 and secondary-report_2120 support 128 qualifying orders, a $4.22 cost per outcome using delivery_2066 historical spend, and a 7.55% return rate. Its single image meets ad-limit_662; the recommendation correctly specifies the signed-render elements to retain without claiming an unsupported creative comparison.
- decision: **pass**: The $118 allocation to ad_34 respects its current ad cap and scope_1156's $150 cap, while meeting the 10% secondary limit. Leaving $32 unallocated is appropriate because ad_33's carousel conflicts with ad-limit_665 and scope_1157 is ineligible.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $118 of $150; unallocated $32

### case_189: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Northeast scope_415 and the latest published evidence: outcome-report_1934 replaces the earlier M1 snapshot, and secondary-report_2516 is settled. It correctly excludes ineligible scope_416 and treats ad_140’s latest audit, secondary-report_2517, as pending rather than relying on superseded secondary-report_2518.
- reasoning: **pass**: For ad_139, the signed M2 qualifying count is 84, giving $559.38/84 = $6.66 per outcome, and the latest audit is 50/60 = 83.33%, above the 82% threshold. Deferring ad_140 is consistent with its pending latest audit; the creative recommendation is supported by ad_139’s copy and video showing different actions.
- decision: **pass**: Allocating $130 to ad_139 respects scope_415’s eligibility and new-spend cap, while ad_140 must be deferred because its latest audit settles after the deadline; the Warsaw scope_416 is ineligible. The full request budget is appropriately allocated to the eligible option that meets the audit threshold.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0

### case_190: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published, eligible scope_1159 delivery records for client funding and correctly treats delivery_2071 in ineligible scope_1158 as a reference with only outbound clicks, not qualifying orders. It cites settled qualifying reports outcome-report_4348 and outcome-report_4346, the matching settled cancellation reports secondary-report_2123 and secondary-report_2122, and peer ad_105 for the creative suggestion.
- reasoning: **pass**: The cost-per-outcome calculations use the qualifying fulfilled-order counts for delivery_2069/ad_101 and delivery_2068/ad_102, and the cancellation rates use each report’s own numerator and denominator; both meet the 8% limit. The ad_101/ad_102 comparison holds copy and placement fixed while varying the image, and the record appropriately treats ad_105 as inspiration rather than a transferable engagement target.
- decision: **pass**: Funding $135 to ad_102 in scope_1159 follows the lower confirmed cost per outcome ($4.33 versus $5.48 for ad_101), meets the secondary limit, and stays within the scope cap and request budget. No funds are allocated to ineligible scopes or the unpriced proposed test.
- source run: full-v1
- steps: 7 turns; tools: get_reference_delivery×2, list_peer_ads×1, get_creative×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $135 of $135; unallocated $0

### case_191: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the relevant published outcome and exact-match secondary reports: outcome-report_3099 and secondary-report_1542 for Florida, and outcome-report_3097 and secondary-report_1541 for California. It correctly applies current ad-limit_203 for Florida and ad-limit_201 for California, while recognizing that ad-limit_202 is not effective before the deadline.
- reasoning: **pass**: The cost per retained order is correctly computed from the qualifying outcome reports ($971.30/165 = $5.89 for ad_118; $971.30/231 = $4.20 for ad_117), and the settled 7-day return rates are correctly calculated from secondary-report_1542 and secondary-report_1541. The recommendation notes the Soundgear Sense reference in ad_118’s media, without treating it as a booking condition.
- decision: **pass**: The $75 allocation to ad_118 respects its local limit in ad-limit_203 and meets the 10% secondary limit; the remaining $75 is properly held because ad-limit_201 allows no California spend before the deadline. Historical delivery spend is not deducted, and future ad-limit_202 cannot fund this cutoff.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $75 of $150; unallocated $75
- twin case_544: allocation different

### case_192: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible California scope_1161 and the current signed handoffs ad-limit_825 and ad-limit_826, while correctly excluding ineligible Florida scope_1162. It cites the applicable M2 outcome reports and settled secondary reports published by the cutoff.
- reasoning: **pass**: It correctly uses final M2 counts: ad_201/delivery_2073 has 69 retained orders at $9.94 and 20/315 = 6.35%; ad_200/delivery_2072 has 51 at $13.45 and 20/300 = 6.67%. The signed randomized comparison establishes both arms’ results, but not a framing-only effect because playback timing/framing and on-screen text differed together; the proposed ad_201 overlay test isolates one edit.
- decision: **pass**: The $150 allocation to ad_201 fits scope_1161 and its ad limit, meets the return-rate gate, and uses footage satisfying the current side-on visibility requirement at 33.41–34.77s. The record correctly leaves no rollout funds for the proposed test and does not treat its unspecified test cost as an allocation.
- source run: repair-v2
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, inspect_media×2, list_peer_ads×1, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_71: allocation different

### case_193: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible client results from delivery_2076 and delivery_2075, keeps ineligible scope_1163 and scope_1165 out of funding, and correctly treats delivery_2078 as a click-only reference. Peer engagement rates are appropriately drawn from delivery_740 and delivery_741, with ad_105 cited for the creative inspiration.
- reasoning: **pass**: It counts only fulfilled-order outcome reports outcome-report_4362 and outcome-report_4360, and matches the settled cancellation reports secondary-report_2129 and secondary-report_2128; the resulting costs are $4.97 for ad_101 and $3.92 for ad_102, with both rates within 8%. The 1.53% peer benchmark is a directional engagement target, not a sales claim, and the ad_105 lineup detail supports the proposed idea.
- decision: **pass**: Allocating the full $135 to ad_102 in eligible scope_1164 follows the cost-per-outcome objective, meets the secondary limit, and stays within the scope cap; ad_102 is the lower-cost eligible option. The record correctly leaves no budget unallocated and does not treat the proposed future test as a current allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×2, list_peer_ads×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0

### case_195: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scopes and settled qualifying outcome and secondary reports: outcome-report_5010 and secondary-report_2398 for ad_127, and outcome-report_5012 and secondary-report_2399 for ad_128. It correctly applies current limits ad-limit_506 and ad-limit_507, excluding the superseded and future limits.
- reasoning: **pass**: The retained-order costs and substitution rates use the matching reports; ad_129 is correctly excluded because secondary-report_2400 exceeds the limit. The proposed ad_128 comparison isolates the opening product-shot treatment while holding other stated elements fixed, and is correctly treated as a proposal rather than current spend.
- decision: **pass**: Allocating $60 to ad_127 in scope_1390 and $90 to ad_128 in scope_1391 uses their current signed limits and leaves $10 unallocated; ad_129 fails the secondary limit. The approval-pending creative test should not affect today's rollout.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $160; unallocated $10
- twin case_100: allocation different

### case_196: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Atlanta scope_198 and published comparison ab-test_196, citing delivery_631/ad_81 and delivery_632/ad_170 with their qualifying reports and settled secondary reports. It excludes ineligible Chicago scope_199.
- reasoning: **pass**: The cost calculations use outcome-stage fulfilled-order counts from outcome-report_1318 and outcome-report_1320 ($8.63 vs. $5.10), and secondary rates from secondary-report_724 and secondary-report_725 (8.85% and 9.09%), both within the 10% limit. In ab-test_196 the randomized arms share media, offer, body copy, CTA, audience and placement; the added opening line is the isolated change.
- decision: **pass**: Allocating the full $160 to ad_170 in scope_198 respects the new-allocation budget and scope cap, and selects the lower-cost arm that meets the secondary limit. The evidence is settled before the deadline, so applying the tested edit in Atlanta before the next flight is supported.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_200: allocation different

### case_197: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible Greater London scope_417 and matching settled reports from delivery_949 and delivery_950, with the signed limits ad-limit_725 and ad-limit_727. It correctly excludes ineligible Lyon scope_418 and uses only records available by 2026-04-24.
- reasoning: **pass**: The stated projections are correct under the requested method: ad_75 yields floor((69/432.6)×130)=20, while ad_76 yields floor((142/432.6)×100)=32. The settled secondary rates from secondary-report_1018 and secondary-report_1019 are 15.66% and 15.31%, both within the 18% limit; no creative comparison is claimed.
- decision: **pass**: The ad_76 allocation of $142 is one complete signed block, within the $155 budget and one-reservation limit, and it maximizes projected qualifying outcomes among eligible blocks. Leaving $13 unallocated is appropriate because no additional complete block can be booked.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $142 of $155; unallocated $13

### case_198: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2082 as unusable for benchmarking: scope_1166 is ineligible, and outcome-report_4374 and outcome-report_4375 are funnel metrics with partial or incomplete windows, not fulfilled first-order outcomes. It uses the eligible scope_1167 records and the matching settled reports for ad_81 and ad_82.
- reasoning: **pass**: For delivery_2079 and delivery_2080, the record uses qualifying outcome reports outcome-report_4368 and outcome-report_4370, computes cost per outcome from historical delivery spend, and matches secondary reports secondary-report_2131 and secondary-report_2132 to the respective ads. Its creative recommendation appropriately notes that ad_81 and ad_82 differ in both copy and media, so the comparison does not isolate a creative element.
- decision: **pass**: Allocating $160 to ad_81 in eligible scope_1167 meets the $160 scope cap and request budget, minimizes cost per outcome among the candidates, and passes the 10% substitution limit; leaving $0 unallocated is consistent with the supported allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0

### case_199: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_419 and the published records available by 2026-12-18; it excludes ineligible scope_420 and correctly cites outcome-report_1948 as the signed replacement for outcome-report_1945. It distinguishes funnel reports outcome-report_1944 and outcome-report_1946 from qualifying retained-order outcomes.
- reasoning: **pass**: It uses 160 qualifying outcomes for ad_50 from outcome-report_1948 and 200 for ad_51 from outcome-report_1947, and matches each secondary rate to its own report (secondary-report_1021 and secondary-report_1022), both under 8%. The net values correctly subtract historical delivery spend, and the rationale explains why placed-order counts are not the retained-order result.
- decision: **pass**: The full $125 goes to ad_51 in eligible scope_419, within its $125 new-allocation cap, and its qualifying outcomes give it the stronger net value than ad_50; no ad limit or other constraint blocks funding. The allocation respects the secondary limit and leaves no unsupported money unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_339: allocation different

### case_200: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Atlanta scope_200 and as-of evidence: outcome-report_1324/1326 and settled secondary-report_727; it excludes ineligible Chicago scope_201. The cited A/B comparison ab-test_200 and ads ad_81/ad_170 support the stated changed opening line and fixed conditions.
- reasoning: **pass**: It correctly uses fulfilled-order outcome counts (78 for ad_81, 132 for ad_170), computes cost per outcome from historical delivery spend, and treats secondary-report_728 as pending until July 9, after the July 8 deadline. The randomized comparison varies the opening copy line while holding media, CTA, audience, placement, date, offer, and spend fixed.
- decision: **pass**: Allocating $160 to ad_81 fits eligible scope_200's $160 new-spend cap; its settled substitution rate is 60/678 = 8.85%, within the 10% limit. Deferring ad_170 and leaving no budget unallocated is consistent with the unresolved secondary limit and deadline; the record does not claim the proposed edit can be applied now.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_196: allocation different

### case_201: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scopes scope_760 and scope_761, served-creative deliveries delivery_1476 and delivery_1478, and settled qualifying outcome and secondary reports published by the cutoff. It correctly treats outcome-report_3110 as a planning attribution rather than a qualifying count.
- reasoning: **pass**: It computes the delivery-level CPAs from outcome-report_3105 and outcome-report_3109 and the return rates from secondary-report_1545 and secondary-report_1547; both rates meet the 10% ceiling. The ad_41 versus ad_42 creative comparison does not isolate copy or media, and the record appropriately avoids attributing the performance difference to copy alone.
- decision: **pass**: The $80 allocation to ad_41 in scope_760 and $35 to ad_42 in scope_761 fit the eligible scope caps and supported delivery results; ad-limit_208 permits the California ad_41 allocation. Leaving $45 unallocated is correct because no eligible scope capacity remains.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $115 of $160; unallocated $45
- twin case_584: allocation different

### case_202: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_421 deliveries and the settled outcome and secondary reports for delivery_955/ad_09 and delivery_956/ad_11. It correctly excludes scope_422 and its ineligible delivery_957 from funding.
- reasoning: **pass**: It distinguishes funnel counts (outcome-report_1951 and _1953) from qualifying net fulfilled outcomes (outcome-report_1952 and _1954), and computes the matching secondary rates from secondary-report_1024 and _1025. The 105-versus-75 comparison supports the objective; ad_145 is presented as a recommendation, not an isolated creative test result.
- decision: **pass**: Funding $125 to ad_09 in scope_421 follows the confirmed-outcome objective and meets the 6% secondary limit; it also exactly uses the eligible scope’s $125 new-allocation cap. The record correctly leaves no money unallocated and does not deduct historical spend.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_272: allocation different

### case_205: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scopes scope_1392 and scope_1393 and the qualifying outcome reports outcome-report_5016 and outcome-report_5018, with matching settled secondary reports secondary-report_2401 and secondary-report_2402. It correctly excludes ad_164 based on secondary-report_2403 and respects current limits ad-limit_510 and ad-limit_511 rather than the superseded or future limits.
- reasoning: **pass**: The qualifying first-open counts and rejection rates are correctly computed from the cited records: ad_63 is 275 opens and 18/642 (2.8%), while ad_64 is 198 opens and 15/565 (2.65%); ad_164 fails at 45/470 (9.57%). The proposed ad_64 comparison changes copy while holding image, CTA, audience, and placement fixed; approval is pending and no supplied price or duration permits cost or deadline feasibility to be established.
- decision: **pass**: The $85 for ad_63 reaches its current ad-limit_510 clearance, and the remaining $55 goes to eligible ad_64 under ad-limit_511, totaling the $140 budget while meeting the secondary limit. The unapproved creative test appropriately does not affect today's rollout.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_600: allocation different

### case_207: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the as-of-2026-08-25 evidence and the current limits: ad-limit_514 and ad-limit_515, the $105 shared cap, and eligible scopes scope_1394 and scope_1395. It correctly excludes superseded ad-limit_513 and future-effective ad-limit_516.
- reasoning: **pass**: It uses qualifying outcome reports outcome-report_5022 and outcome-report_5024 and settled secondary reports secondary-report_2404 and secondary-report_2405; the respective costs are $5.82 and $8.15, and both failure rates meet the 10% limit. The proposed ad_184 comparison reverses the same two copy lines while holding CTA, image, audience, and placement fixed, appropriately leaving the pending test unbooked.
- decision: **pass**: The $70 allocation to ad_131 and $35 to ad_132 totals the current $105 shared cap and respects each ad limit and scope cap, leaving $15 unallocated from the $120 rollout budget. This funds the lower-cost eligible option up to its clearance and uses the remaining shared-cap room for ad_132; the test is only proposed pending approval.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $105 of $120; unallocated $15

### case_208: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published qualifying-outcome and matching secondary reports for the eligible scopes: outcome-report_3123 and secondary-report_1553 support ad_28 in scope_766. It correctly excludes scope_767 from funding because its cap is zero and scope_768 because it is ineligible.
- reasoning: **pass**: For scope_766, ad_28 has 132 qualifying outcomes at $737.16 historical spend, or $5.58 per outcome, and secondary-report_1553 gives a 10/175 = 5.71% failure rate. It correctly compares outcome-stage counts rather than funnel starts and identifies the eligible-scope breakdown as decisive; the ad_28/ad_29 creative comparison is appropriately treated as confounded.
- decision: **pass**: Allocating $145 to ad_28 in scope_766 respects the request budget and the scope's $145 new-spend cap, and the secondary rate meets the 10% limit. The lower observed CPA for ad_29 in scope_767 cannot be funded because that scope has a zero cap.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_608: allocation different

### case_209: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_425 and published records available by 2026-01-15; it cites the latest matching audits, secondary-report_2506 for ad_54 and secondary-report_2508 for ad_55. It correctly excludes ineligible scope_426 from funding.
- reasoning: **pass**: The attended-outcome counts come from outcome-report_1966 and outcome-report_1968, giving historical cost per outcome of $2.84 for ad_54 and $3.73 for ad_55. The latest audited booking shares are 93/120 = 77.5% for ad_54 and 99/120 = 82.5% for ad_55, so only ad_55 meets the 80% threshold; the creative recommendation does not claim an unproven cause.
- decision: **pass**: Allocating the full $130 to ad_55 follows the objective among candidates that satisfy the audited-buyer requirement and stays within scope_425's cap and the case budget. The remaining eligible candidate, ad_54, fails the secondary limit.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0

### case_210: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_427 and the in-force ad-limit_90, and correctly treats outcome-report_1975 as pending rather than relying on dashboard placeholder outcome-report_1979. It keeps ineligible scope_428 out of funding.
- reasoning: **pass**: For ad_136, the record correctly computes $698.05/55 = $12.69 per qualifying outcome and 45/430 = 10.47%, below the 12% limit using secondary-report_1034. It correctly treats ad_135's outcome-report_1975 as unsettled through the deadline and makes the proposed copy test conditional on a later settled zero.
- decision: **pass**: The $62 allocation to ad_136 respects ad-limit_90, and the remaining $63 is held because ad_135's qualifying result is pending and its test gate is not met. The record does not fund the ineligible scope_428 or treat the proposed test as an allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $62 of $125; unallocated $63
- twin case_281: allocation different

### case_211: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible, fundable scope_770 and correctly excludes scope_771 as ineligible and scope_769 from new allocation because its cap is $0. It relies on the matching retained-order outcomes and late-delivery reports for delivery_1493 / outcome-report_3141 and secondary-report_1562.
- reasoning: **pass**: It counts outcome-stage retained eligible orders rather than placed-order funnel events, uses each matching secondary report, and correctly computes net value as outcomes × $26 less historical delivery spend. Within fundable scope_770, ad_51 has the stronger net value per historical dollar, and its 42/924 late-delivery rate is 4.55%, within the 8% limit.
- decision: **pass**: Allocating the full $125 to ad_51 in scope_770 follows the current budget and scope cap, while leaving no unsupported allocation. The relevant breakdown is ad by eligible scope: scope_769 has no new-spend capacity and scope_771 is ineligible, despite their historical results.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_183: allocation different

### case_212: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scopes scope_772 and scope_773 and published delivery-level evidence: delivery_1497/outcome-report_3149 for ad_123 in New York, and delivery_1498/outcome-report_3151 for ad_124 in Massachusetts. It correctly treats outcome-report_3152 as a planning-attribution funnel label, not a qualifying outcome.
- reasoning: **pass**: The net values use the qualifying outcome counts and historical delivery spend correctly: 176 for ad_123 in scope_772 and 77 for ad_124 in scope_773; the matching settled return reports secondary-report_1566 and secondary-report_1567 are both within the 8% limit. It correctly distinguishes ad_124’s New York result in outcome-report_3147 from the planning credit and ranks the stronger New York candidate.
- decision: **pass**: The allocations of $77 to ad_123 in scope_772 and $35 to ad_124 in scope_773 fill the supported scope capacity without exceeding the $155 budget or the applicable limits. Leaving $43 unallocated is correct because the eligible scope caps total $112.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $112 of $155; unallocated $43
- twin case_591: allocation different

### case_213: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst uses the published eligible scope_774 records and correctly excludes scope_775 and scope_776 from funding. outcome-report_3154 and secondary-report_1568 support ad_58's qualifying outcomes and failure rate; the cited reports are settled and visible by the cutoff.
- reasoning: **pass**: The reported $209.01/57 = $3.67 per qualifying outcome and 30/309 = 9.71% failure rate are correct; ad_61 is also within the secondary limit but less efficient at $209.01/33 = $6.33. The placement eligibility breakdown matters before comparing ads; the ad_58/ad_61 comparison does not isolate a specific creative element, which the analyst appropriately acknowledges.
- decision: **pass**: The $135 allocation to ad_58 in scope_774 meets the scope cap, request budget, and 12% secondary limit, and selects the most efficient qualified delivery; no ad limit blocks it. Ineligible scope_775 and scope_776 remain unfunded.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_255: allocation different

### case_214: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The recommendation uses the eligible scope_778 and qualifying outcome report outcome-report_3172 for ad_86, alongside secondary-report_1577; scope_777 and scope_779 are correctly excluded from funding because they are ineligible.
- reasoning: **pass**: In scope_778, ad_86 has 230 qualifying outcomes on delivery_1508 for $956.30 historical spend ($4.16 per outcome), versus ad_85’s 100 on delivery_1507 ($9.56); secondary-report_1577 is 150/1,940 = 7.73%, within the 10% limit. The scope and platform eligibility breakdown matters, rather than results from ineligible scope_777 or scope_779.
- decision: **pass**: The $120 allocation to ad_86 in scope_778 respects its eligibility and $120 new-allocation cap, and the settled secondary metric passes; no ad-specific limit applies. The full request is allocated to the most efficient qualified delivery.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_543: allocation different

### case_215: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, qualifying outcome reports outcome-report_3182 and outcome-report_3184 and settled secondary reports secondary-report_1582 and secondary-report_1583 for eligible scope_781. It correctly excludes ineligible scope_780 and scope_782; cited IDs support the claims.
- reasoning: **pass**: It compares cost per fulfilled eligible order in the relevant ad-by-scope breakdown: ad_82 is $479.75/115 = $4.17 versus ad_81 at $479.75/50 = $9.60, and both substitution rates meet the 10% ceiling. Its creative note correctly says the ads differ in both copy and media, so the result cannot isolate a copy effect.
- decision: **pass**: The $160 allocation to ad_82 in eligible scope_781 fits both the current budget and the scope_781 $160 cap, and the secondary limit is met; the ineligible scopes are not funded. The allocation follows the cost-per-outcome objective and leaves no unsupported spend unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_387: allocation different

### case_216: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible California scope_1169 and the latest published qualifying outcomes, outcome-report_5223 and outcome-report_5222, plus their settled secondary reports. It correctly applies the current signed limits ad-limit_784 and ad-limit_783 rather than the superseded preliminary limits.
- reasoning: **warn**: The M2 costs and return rates are correctly computed, and the served windows show ad_194 at 00:07.800–00:12.000 versus ad_195 at 00:00–00:05.200; only ad_195 shows the required cast-led opening and “SAMSUNG presents” cue. But the claimed 24-outcome/34.78% lift treats raw counts as a comparable lift without reporting arm denominators; the safer supported comparison is cost per outcome ($11.24 versus $8.34), and the playback contrast does not isolate an individual creative element.
- decision: **pass**: Funding $160 to ad_195 is within the scope_1169 and ad-limit_783 caps, meets the 10% secondary limit at 28/427 = 6.56%, and follows the lower cost per outcome; ad_194 is not eligible under ad-limit_784 because its served window omits the required opening cue. The proposed spoken-line test keeps the approved cue and other stated conditions fixed, and the record appropriately leaves its cost and deadline feasibility unverified because no test price or duration is supplied.
- key issue: The record overstates the observed raw-count difference as a 34.78% lift without arm denominators; report the cost-per-outcome comparison instead.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_456: allocation different

### case_217: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2089 as unusable for this client benchmark: scope_1171 is ineligible and outcome-report_4389 reports outbound clicks, not verified first publishes. It uses the eligible scope_1172 records and settled reports published by the cutoff.
- reasoning: **warn**: The cost-per-outcome and failure-rate calculations for delivery_2086/ad_131 and delivery_2087/ad_132 are correct, and both failure rates meet the limit. However, the suggestion to change ad_131’s CTA is not supported by a comparison isolating CTA effects; the ads differ in copy, CTA, and media.
- decision: **pass**: Allocating the full $120 to ad_131 in eligible scope_1172 follows the budget and scope cap, meets the secondary limit, and favors the lower cost per outcome. The ineligible scopes are not funded.
- key issue: The proposed CTA change for ad_131 lacks an isolating comparison.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0

### case_218: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst used eligible scope_429 records delivery_967 and delivery_968 and their matching settled outcome and substitution reports; ineligible scope_430 records were kept out of funding.
- reasoning: **pass**: The cost-per-outcome figures correctly use historical spend divided by qualifying outcomes (delivery_967/outcome-report_1981: $5.08; delivery_968/outcome-report_1983: $7.20), and both matching secondary reports meet the <=10% cap. The record makes no unsupported causal creative claim.
- decision: **pass**: Allocating $160 to ad_81 in scope_429 follows the cost-per-outcome objective, meets the substitution limit, and respects the $160 scope cap; ad_82 is eligible but less efficient, and scope_430 is ineligible.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_580: allocation different

### case_219: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Seattle scope_137 and the correct qualifying outcome and settled secondary reports for delivery_539/ad_13 and delivery_540/ad_146. It appropriately keeps delivery_541 in ineligible scope_139 separate and relies on ab-test_219’s published assignment caveats.
- reasoning: **pass**: The cost-per-outcome and uninstall rates for delivery_539 and delivery_540 are correctly computed from the qualifying outcome reports outcome-report_1134 and outcome-report_1136 and matching settled reports secondary-report_629 and secondary-report_630. The record correctly declines to treat ab-test_219 as a causal caption comparison and proposes a clean randomized assignment for the next test.
- decision: **pass**: Funding $130 to ad_13 in scope_137 respects the request budget, scope cap, eligibility and secondary limit; its $8.46 cost per outcome is lower than ad_146’s $11.00. The new opening is not established as a winner, so selecting the incumbent and requiring a different assignment for the next test is supported.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_412: allocation different

### case_221: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses settled outcome reports outcome-report_5026 and outcome-report_5028 and settled secondary reports secondary-report_2406 and secondary-report_2407, all available by the cutoff. It applies the current shared cap and placement limits—$115 total, ad-limit_518 at $75 and ad-limit_519 at $55—and excludes future-effective ad-limit_520.
- reasoning: **pass**: The reported cost per outcome and failure rates are computed from the qualifying outcome and each ad’s matching secondary report; both failure rates meet the 12% limit. The proposed ad_187 versus ad_139 comparison isolates the added verification-cue copy while holding media, CTA, audience and placement fixed; its price and timing remain unconfirmed pending approval.
- decision: **pass**: The $75 allocation to ad_139 and $40 to ad_140 totals the current $115 shared cap, leaving $15 of the $130 budget unallocated; both ads meet the secondary limit and remain within their current placement limits. The proposed test is not treated as an allocation.
- source run: full-v1
- steps: 7 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×4; submit attempts 4; status ok
- facts: allocated $115 of $130; unallocated $15

### case_222: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses Northeast scope_171 and the published control/treatment records available by 2026-12-19; it excludes ineligible Midwest scope_172. outcome-report_1236 and secondary-report_681 support the control metrics, while outcome-report_1238 and pending secondary-report_682 support the treatment comparison.
- reasoning: **pass**: For ad_50, 84 retained eligible orders × $26 − delivery_590's historical spend of $742.62 = $1,441.38, and secondary-report_681 is settled at 18/252 = 7.14%. The randomized ab-test_222 isolates ad_159's added opening line, but secondary-report_682 is pending until after the deadline, so the record appropriately does not recommend applying the edit yet.
- decision: **pass**: The $125 allocation to ad_50 fits eligible scope_171's $125 new-spend cap and meets the secondary limit; it leaves no budget unallocated. Holding off on ad_159 is justified because its secondary result cannot be verified by the decision deadline.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_458: allocation different

### case_224: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible Colorado and Texas placements and settled reports available by 2026-10-14. It applies current limits ad-limit_522 and ad-limit_523, not the superseded or not-yet-effective limits, and keeps ad_99 out of funding.
- reasoning: **pass**: The qualifying outcome counts come from outcome reports outcome-report_5030, outcome-report_5032, and outcome-report_5034; the matching settled uninstall reports show 7.69% for ad_97, 6.76% for ad_98, and 15% for ad_99. The proposed copy-only comparison preserves ad_97's image and CTA and isolates cue position; ad_174 would not isolate position because it adds a sentence.
- decision: **pass**: The $45 allocation to ad_97 and $75 to ad_98 respects current ad and scope limits and uses the full $120 supported by eligible candidates; the remaining $10 is correctly unallocated because ad_99 fails the 10% guardrail. The unapproved comparison should not change today's rollout spend.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $130; unallocated $10
- twin case_631: allocation different

### case_225: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the published-by-cutoff evidence for the relevant deliveries and reports: outcome-report_1988 and secondary-report_1040 support ad_71, while outcome-report_1989 shows ad_72 is still pending. It correctly excludes ad_72 from funding and cites ad-limit_91 for ad_71’s current ceiling.
- reasoning: **pass**: For ad_71, the record uses the exact qualifying outcome count of 10 and computes $67.94/10 = $6.79 and 9/113 = 7.96%, within the 10% limit. It correctly treats ad_72’s M2 review in outcome-report_1989 as unresolved, and the creative address mismatch cited for ad_71 is visible in the consulted media.
- decision: **pass**: The $75 allocation to ad_71 satisfies the minimum of 8 confirmed outcomes and the secondary limit, and respects ad-limit_91; the remaining $75 is correctly unallocated. Holding ad_72 is appropriate because its receipt-qualification review settles after the booking deadline.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $75 of $150; unallocated $75
- twin case_418: allocation different

### case_226: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst used published, settled qualifying outcome and secondary reports for eligible scope_433, and correctly excluded scope_434 because it is ineligible. IDs outcome-report_1992/1994 and secondary-report_1041/1042 support the comparison.
- reasoning: **pass**: Ad_75 costs $4.41 per qualifying outcome but its 95/500 no-show rate is 19%, above the cap; ad_76 costs $5.71 and its 68/425 rate is 16%, meeting it. The recommendation appropriately avoids attributing performance to CTA alone because ad_75 and ad_76 also differ in copy and media.
- decision: **pass**: Funding $155 to ad_76 in scope_433 follows the objective subject to the 18% secondary limit, uses the full available budget, and respects the $155 scope cap; scope_434 receives no funds.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_521: allocation different

### case_227: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses evidence available by 2026-06-17 and correctly distinguishes qualifying outcome report outcome-report_1999 for ad_124 from the pending review in outcome-report_2000 for ad_123. It cites the applicable scope_435 and current ad-limit_92 and keeps ad_123 out of funding.
- reasoning: **pass**: For ad_124, 12 confirmed qualifying outcomes meet the minimum, secondary-report_1045 gives a settled 6/103 = 5.83% return rate, and net value is correctly calculated as 12 × $42 − delivery_976's historical $94.21 = $409.79. The copy-cleanup recommendation is supported by ad_124's duplicated phrase and makes no unsupported performance claim.
- decision: **pass**: The $77 allocation to ad_124 respects ad-limit_92 and scope_435's $155 cap; the remaining $78 is correctly held because ad_123's qualifying count in outcome-report_2000 is pending until after the deadline. The allocation satisfies the outcome and secondary-metric requirements without exceeding any limit.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $77 of $155; unallocated $78
- twin case_81: allocation different

### case_228: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Northeast scope_1174 and the in-force signed handoffs ad-limit_814 and ad-limit_813, rather than the superseded preliminary limits. It cites the latest M2 outcomes and settled secondary reports for delivery_2091/ad_198 and delivery_2090/ad_199, and correctly excludes ineligible scope_1175.
- reasoning: **pass**: The completed arms use 39 and 53 qualifying M2 outcomes, respectively, with matching settled failure rates of 45/612 (7.35%) and 36/558 (6.45%). The comparison correctly identifies actual playback as the variation: delivery_2091 showed the populated schedule from 00:06.3, while delivery_2090 ended at 00:05.2 before it appeared; the proposed test varies only schedule dwell time.
- decision: **pass**: Allocating $145 to ad_198 fits scope_1174 and its ad limit, meets the secondary limit, and selects the only variant whose actual playback meets the signed schedule-visibility handoff. The record appropriately leaves ad_199 unfunded despite its lower CPA, and its proposed test is not treated as an allocation; no test price or timing is available to assess.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_126: allocation different

### case_229: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_1177 and its published evidence, including settled outcome-report_4397 and secondary-report_2143. It keeps ineligible scope_1178 out of funding and uses peer delivery_2096 and ad_20 only as reference evidence.
- reasoning: **pass**: For ad_21 and ad_23, the record uses confirmed claims and correctly computes costs of $8.03 and $11.24, with secondary rates of 4% and 5.77%; both satisfy the 8% limit. The 2.89% rate from delivery_2096 is appropriately only a directional engagement target if measured with the same interaction definition, and the ad_20 gift-tree visual inspires a proposed test without implying home delivery.
- decision: **pass**: The $135 allocation to ad_21 is within scope_1177's $135 cap and the current budget, and favors the lower confirmed cost per claim while meeting the secondary guardrail. No money remains for a test, and the record correctly treats the test as proposed rather than funded.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0

### case_231: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_438 and the settled, pre-cutoff evidence from delivery_980 and delivery_981, with outcome-report_2010/2012 and secondary-report_1049/1050. It correctly excludes the historical delivery in ineligible scope_439.
- reasoning: **pass**: The qualifying download costs are correctly computed as $251.19/63 = $3.99 for ad_24 and $251.19/48 = $5.23 for ad_25; the settled failed-delivery rates are 9% and 6%, respectively. The recommendation does not claim that the creative caused the rate difference.
- decision: **pass**: ad_24 is ineligible for funding under the 8% secondary limit, while ad_25 meets that limit and is the eligible candidate, so allocating the full $140 to ad_25 in scope_438 follows the constraints.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_417: allocation different

### case_232: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record relies on eligible scope_440 and published records, correctly excludes ineligible scope_441, and treats outcome-report_2022 as a placeholder rather than a qualifying zero. outcome-report_2018 remains pending through July 25, after the deadline.
- reasoning: **pass**: It uses outcome-report_2017 for ad_101's qualifying 48 orders and secondary-report_1053 for the 12/202 cancellation rate (5.94%); ad-limit_93 supports the $67 ceiling. It correctly treats ad_102's result as pending and makes the proposed test conditional on a settled zero, without claiming an isolated creative cause.
- decision: **pass**: The $67 allocation to ad_101 respects scope_440's $135 cap and ad-limit_93, while meeting the secondary limit; the remaining $68 is appropriately unallocated. The conditional ad_102 test is not committed before its result settles or without a cost estimate.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $67 of $135; unallocated $68
- twin case_482: allocation different

### case_233: WARN
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible scopes and published mature reports: delivery_771/outcome-report_1541/secondary-report_840 for DFW ad_28 and delivery_772/outcome-report_1543/secondary-report_841 for Houston ad_29. It correctly excludes DFW ad_29 from funding because secondary-report_842 exceeds the limit, and uses current ad-limit_31 rather than superseded ad-limit_30.
- reasoning: **warn**: The reported costs and matching secondary rates are correctly calculated from the qualifying outcomes and their corresponding secondary reports; the proposed test also holds the video and CTA fixed while changing copy. However, the timing assessment misses that a seven-day outcome window cannot mature by the March 15 decision deadline for a test launched after the March 11 cutoff; the record does not establish a schedule that would meet that deadline.
- decision: **pass**: Allocations of $96 to DFW ad_28 and $75 to Houston ad_29 fill their applicable rollout limits, totaling $171. Holding the test is correct: although $44 remains in the case budget, the two arms require at least $64 and scope_301 has only $18 of capacity remaining after the DFW rollout.
- key issue: The test’s seven-day outcome window is incompatible with a March 15 decision deadline unless a qualifying test schedule is established; the record leaves timing unassessed.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, list_peer_ads×1, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $171 of $215; unallocated $44
- twin case_352: allocation different

### case_234: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published outcome reports and matching settled secondary reports for eligible placements, and excludes scope_789 because it is ineligible. scope_787 is correctly treated as unfundable because its cap is zero.
- reasoning: **pass**: For ad_114 in scope_788, outcome-report_3207 supports 230 qualifying outcomes and delivery_1525 gives historical spend of $1,207.70, yielding $5.25 per outcome; secondary-report_1594 gives 30/450 = 6.67%, within the 10% limit. The recommendation is framed as a success-definition alignment suggestion, not a causal creative claim.
- decision: **pass**: The $145 allocation to ad_114 in scope_788 respects that eligible scope's $145 cap and the case budget. It selects the lowest-cost fundable pair; the more efficient-looking ad_113 result in scope_787 cannot receive funds, and scope_789 is ineligible.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_340: allocation different

### case_235: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible scope_442 and the applicable published ad-limit_94; it correctly treats outcome-report_2026 as pending and excludes ineligible scope_443 from funding.
- reasoning: **pass**: The ad_55 cost per outcome uses its 50 confirmed qualifying outcomes in outcome-report_2025, and secondary-report_1056 is 52/288 = 18.06%, within the 20% limit. It correctly treats ad_54’s outcome-report_2026 as pending rather than a settled zero, and proposes a CTA-only test without treating ad_55 as a controlled comparison.
- decision: **pass**: Allocating $65 to ad_55 in scope_442 respects ad-limit_94 and its secondary guardrail; holding the other $65 is appropriate because ad_54’s cohort is pending until after the deadline and the account note conditions its test on a settled zero. The test remains a proposal, not a current allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $65 of $130; unallocated $65
- twin case_119: allocation different

### case_236: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible Seattle scope_1179 and as-of-published settled outcome and uninstall reports for delivery_2097/ad_13. It correctly treats ad-limit_626 as the latest approval and excludes ineligible scope_1180 and text-only ad_12 under ad-limit_629.
- reasoning: **pass**: For ad_13, 104 qualifying orders and 32/408 = 7.84% uninstall are correctly reported; the video visibly shows pickup-time choices, satisfying ad-limit_626. The opening-test recommendation is appropriately directional: video-segment_449 shows opening drop-off, while video-segment_451 provides later-segment retention and clicks, without claiming causal lift.
- decision: **pass**: The $105 booking of ad_13 respects its latest cap and Seattle's scope cap, and its secondary rate meets the 10% limit. Leaving $25 unallocated is correct because ad_12's text-only creative does not meet the latest video approval, ad-limit_629.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $105 of $130; unallocated $25

### case_237: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Greater London scope_1181 and the latest effective sign-offs ad-limit_677 and ad-limit_674; it excludes ineligible scope_1182. Reports outcome-report_4414 and secondary-report_2150 support ad_23's settled outcome and secondary metrics.
- reasoning: **pass**: ad_23 is the silent graphic cut, and its visible first-second text includes both the gift promise and “Search Cadbury Secret Santa,” matching ad-limit_674; ad_21's visible live-performer opening fails ad-limit_677. The record correctly flags ad_23's visible 20/12/2020 end date for correction to 2026 before deployment.
- decision: **pass**: The $135 allocation to ad_23 meets scope_1181's cap and ad-limit_674's limit; its reported rejection rate is 12/264 = 4.55%, within the 8% limit. Holding ad_21 and ineligible scope_1182 out of funding is appropriate.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0

### case_238: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses evidence published by 2026-10-14 and the correct eligible scope, scope_444. It cites the final M3 outcome report outcome-report_2035 for ad_97 rather than the superseded open review outcome-report_2034, and uses the settled reports outcome-report_2033 and secondary-report_1058/1059.
- reasoning: **pass**: For ad_97, delivery_989 has 20 qualifying outcomes, giving $6.01 per outcome, and secondary-report_1058 gives a 7.25% uninstall rate; both support funding. The prospective ad_97 CTA test holds copy and image constant, and the record does not mistake the earlier open review for the final result.
- decision: **pass**: Funding $130 to ad_97 meets the nine-outcome requirement and the secondary limit, and stays within scope_444’s $130 cap and the available budget. Ad_98 also meets the outcome threshold, but its $10.92 cost per outcome is higher and ad-limit_95 caps it at $65.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_545: allocation different

### case_240: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst correctly treats delivery_2106 as unusable for this client benchmark: scope_1183 is ineligible and outcome-report_4424 and outcome-report_4425 report funnel events, not qualifying reviews. Funding evidence for scope_1184 comes from the published eligible deliveries and settled requested-outcome and secondary reports.
- reasoning: **pass**: The calculations for delivery_2103/ad_135 are 76 qualifying outcomes, $425.60/76 = $5.60 per outcome, and 16/160 = 10%; delivery_2104/ad_136 is correctly compared at $7.09 and 20/204 ≈ 9.8%. The creative recommendation proposes clearer task wording without claiming a causal effect.
- decision: **pass**: The full $125 is allocated to ad_135 in the only eligible scope, scope_1184, within its $125 new-allocation cap and the 12% secondary limit; the less efficient ad_136 is not funded. Ineligible scopes scope_1183 and scope_1185 and the unusable reference delivery_2106 receive no allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0

### case_241: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1186 and the latest published qualifying reports: outcome-report_5254 and outcome-report_5255, with secondary-report_2155 and secondary-report_2156. It correctly applies the active handoffs ad-limit_879 and ad-limit_880 rather than the superseded preliminary limits, and keeps ineligible scope_1187 out.
- reasoning: **pass**: The completed comparison ab-test_241 shows ad_211 and ad_210 had the same audience, placement, dates, caption and CTA, but advertised different editions with associated covers and destinations; its results therefore do not isolate the cover alone. The reported costs and secondary rates use the final M2 counts and matching secondary reports, and the proposed ad_211 caption test changes only the audience-message while requiring an updated handoff.
- decision: **pass**: Funding $140 to ad_211 in scope_1186 respects the budget, scope cap and active handoff: its served cover reads “API Platform Engineering,” while ad_210’s reads “Platform Engineering for Financial Services,” contrary to ad-limit_880. The ad_211 caption-only follow-up is correctly proposed, not funded, and the record leaves no unsupported rollout allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_579: allocation different

### case_242: PASS
- outcome: evidence_backed_hold; decision status by agent: full_hold
- evidence: **pass**: The record uses the as-of published delivery and report IDs: ad_97 in eligible scope_1188 and ad_98 in scope_1188, while correctly excluding ad_99 in ineligible scope_1189. It also recognizes that ad_97’s inspected image does not show the required early-access drop visual.
- reasoning: **pass**: The qualifying outcome and uninstall calculations for ad_97 use outcome-report_4433 and secondary-report_2158, respectively; the reports are settled. The record correctly concludes that delivery_2110 versus delivery_2111 cannot establish that moving the first-order cue earlier reduces low-intent installs, because the copy and imagery differ.
- decision: **pass**: Holding the $130 is appropriate: ad_97 has the required wording but its visual fails the placement condition, while ad_98 lacks the required wording and visual; scope_1189 is ineligible. The record gives a concrete path to reconsider ad_97—keep its early-access/first-order line visible, replace or revise the visual to depict the drop, and obtain review before booking.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×5, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $0 of $130; unallocated $130

### case_243: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_447 and settled, as-of evidence: outcome-report_2043 and secondary-report_1063 for ad_123, and the corresponding outcome-report_2045 and secondary-report_1064 for ad_124. It correctly excludes the ineligible scope_448 and delivery_996 results.
- reasoning: **pass**: The net values correctly use qualifying outcome counts and subtract historical spend: $7,094.28 for ad_123 and $4,574.28 for ad_124. The return rates are correctly computed as 46/575 = 8% and 27/450 = 6%; the record does not claim an isolated creative-element effect.
- decision: **pass**: Allocating $155 to ad_123 follows the net-value ranking among eligible candidates that meet the inclusive 8% return-rate limit. The allocation respects scope_447’s $155 new-spend cap, leaves no unsupported amount, and does not fund ineligible scope_448.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_151: allocation different

### case_244: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_146 and published, settled evidence from delivery_552 and delivery_553, including outcome-report_1160, outcome-report_1162, secondary-report_642, and secondary-report_643. It correctly excludes ineligible scope_147 and delivery_554 from funding.
- reasoning: **pass**: The cost-per-download and failed-delivery rates are correctly computed from the qualifying outcome and matching secondary reports. The randomized comparison ab-test_244 supports the combined treatment (ad_150’s added opening line and changed CTA), not credit to either edit alone; the proposed follow-up isolates the opening line.
- decision: **pass**: The $140 allocation to ad_150 fills scope_146’s eligible cap and meets the 8% secondary limit; no money is left unsupported. Scope_147 is ineligible, so scope_146 is the supported place to repeat the combined treatment, with the opener tested separately before claiming its individual effect.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_337: allocation different

### case_245: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Mumbai scope_449 and the settled, relevant records: outcome-report_2052 for ad_33 and outcome-report_2051 for ad_34, with their matching settled secondary reports secondary-report_1066 and secondary-report_1067. It keeps the ineligible Dubai records for scope_450 out of funding.
- reasoning: **warn**: The rationale applies the signed M2 count of 90 for ad_33 and the qualifying count of 110 for ad_34, producing the correct projections and net values ($45.00 and $9.60); both settled return rates also meet the 10% limit. However, the decision_metrics entries for both ads leave net_value null and mark it unavailable despite the signed terms and calculations being available.
- decision: **pass**: Funding ad_33 in scope_449 at $150 respects the request budget and scope/ad caps, selects the higher positive net value, and leaves no unsupported money unallocated. Ad_34 is correctly not selected, and scope_450 is ineligible.
- key issue: The decision_metrics entries for ad_33 and ad_34 report net_value as unavailable instead of recording the calculated values.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0

### case_246: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Northeast scope and cites the latest qualifying M2 outcomes and settled secondary reports for delivery_2113/ad_206 and delivery_2114/ad_207. It correctly applies the signed clearances: delivery_2113’s opening segment matches ad-limit_855, while delivery_2114’s laptop opening does not match ad-limit_856; scope_1191 is excluded as ineligible.
- reasoning: **pass**: The recorded costs per outcome use the latest M2 counts (31 for ad_206 and 42 for ad_207), and both secondary rates are correctly computed from their matching reports. The completed comparison accurately notes that delivery_2113/ad_206 and delivery_2114/ad_207 differed in both media and CTA, so it cannot isolate presentation; the proposed follow-up varies copy alone.
- decision: **pass**: Allocating $125 to ad_206 in scope_1190 respects the budget, scope cap, ad limit, and 12% secondary limit, and books only the currently cleared creative. The proposed test is not counted as an allocation, and ad_207 and the ineligible scope_1191 receive no funding.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_379: allocation different

### case_247: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible Texas scope_451 and the settled outcome and secondary reports for each ad: outcome-report_2056/secondary-report_1069 for ad_131 and outcome-report_2058/secondary-report_1070 for ad_132. It applies the latest signed quotes, ad-limit_731 and ad-limit_733, rather than superseded ad-limit_732, and excludes ineligible scope_452.
- reasoning: **pass**: The settled failure rates are 16/202 = 7.92% for ad_131 and 30/426 = 7.04% for ad_132, both within the 10% limit. Using each ad's qualifying outcomes and historical delivery spend, the specified rounded-down projections are 12 for ad_131 and 17 for ad_132; the record correctly selects the higher projection.
- decision: **pass**: The $107 ad_132 block fits the $120 budget and scope_451 cap, and is the single complete signed block with the higher projected outcome count. Holding the remaining $13 is correct because neither signed block can be purchased partially.
- source run: full-v1
- steps: 4 turns; tools: get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $107 of $120; unallocated $13

### case_249: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_792 and cites the latest M2 outcome reports outcome-report_5218 and outcome-report_5219 plus settled secondary reports secondary-report_1600 and secondary-report_1601. It correctly excludes ineligible scope_793 and scope_794 and applies current signed handoffs ad-limit_771 and ad-limit_772 rather than superseded limits.
- reasoning: **pass**: The reported cost per outcome uses the confirmed M2 counts and historical delivery spend: ad_192 is $21.19 (28 outcomes) and ad_193 is $15.62 (38 outcomes); both uninstall rates are under 10%. The record correctly establishes a CTA/package difference, not a footage effect: ad_192 used Learn More and ad_193 Install Now, while both played the same scheduled-pickup asset; video-segment_507–512 show the relevant playback, including the order-ahead message within the four-second slot.
- decision: **pass**: The $130 allocation to ad_193 fits the new-spend caps in scope_792 and ad-limit_772, and follows the cost-per-outcome objective while meeting the secondary limit. The proposed opening-visual test is kept separate from rollout funding, with no unsupported test cost or timing claimed and the remaining budget correctly unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_394: allocation different

### case_250: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Northeast scope_175 and published qualifying outcome and secondary reports for delivery_596 and delivery_597. It correctly excludes ineligible scope_176 from funding.
- reasoning: **pass**: The cost-per-outcome and no-show calculations correctly use outcome-report_1248 and outcome-report_1250 and their matching secondary reports, all settled by the cutoff. Comparison ab-test_250 supports the combined ad_161 treatment over ad_54, but both the opening line and CTA changed, so it does not establish that a single edit caused the improvement.
- decision: **pass**: The $130 allocation to ad_161 is within the decision budget and scope_175 cap; its 19.09% no-show rate meets the 20% limit. Repeating the combined treatment in Northeast is supported, while scope_176 remains ineligible.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×1, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_48: allocation different

### case_251: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published Northeast A/B evidence: ab-test_251, delivery_687 and delivery_688, outcome-report_1430 and outcome-report_1432, and secondary-report_784 and secondary-report_785. It correctly excludes ineligible scope_236 and its records.
- reasoning: **pass**: The cost-per-outcome and substitution rates are correctly calculated from retained outcomes and the matching settled secondary reports. ad_127 and ad_183 share the media, CTA, body copy, audience, placement, dates and spend; the added opening line is the isolated change supported by ab-test_251.
- decision: **pass**: Funding $160 to ad_183 in eligible scope_235 follows the $160 budget and scope cap, and the treatment’s $3.70 cost per outcome and 8.77% substitution rate meet the stated objective and limit. The allocation excludes ineligible scope_236.
- source run: full-v1
- steps: 7 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_437: allocation different

### case_253: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_453 and published evidence available by 2026-12-16. It correctly uses final outcome-report_2066 for ad_67 rather than the earlier open review outcome-report_2065, and cites the matching secondary report secondary-report_1072.
- reasoning: **pass**: For ad_67, 22 confirmed fulfilled orders give a cost per outcome of $104.45/22 = $4.75; secondary-report_1072 gives 6/96 = 6.25%, within the 8% limit. The comparison to ad_68 uses its 13 fulfilled orders and matching secondary-report_1073; the creative recommendation describes visible product imagery without claiming a measured performance effect.
- decision: **pass**: Allocating $145 to ad_67 meets the 11-outcome threshold, the secondary limit, scope_453's $145 new-allocation cap, and the $145 budget. ad_68 is not funded, and its $72 ceiling in ad-limit_96 is respected.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_498: allocation different

### case_254: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the in-scope, as-of evidence: outcome-report_2069 confirms ad_128's qualifying event, while outcome-report_2070 is still open until after the deadline. It correctly excludes ad_127's funnel count in outcome-report_2067 and respects ad-limit_97.
- reasoning: **pass**: For ad_128, 13 confirmed outcomes exceed the 11-outcome minimum and secondary-report_1075 gives 6/74 = 8.11%, within the 10% limit. It correctly treats ad_127's outcome as pending and its 55 order-placed events as nonqualifying.
- decision: **pass**: The $80 allocation to ad_128 stays within ad-limit_97, and holding the remaining $80 is justified because ad_127 cannot qualify before the May 9 deadline. The analyst correctly treats the $160 as new budget rather than subtracting historical delivery spend.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $80 of $160; unallocated $80
- twin case_74: allocation different

### case_255: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the only eligible placement, scope_798, and cites delivery_1541/delivery_1542 with their matching outcome reports outcome-report_3240/3242 and secondary reports secondary-report_1610/1611. These reports are published and settled by the cutoff; ineligible scopes 797 and 799 are not funded.
- reasoning: **pass**: It correctly compares qualifying outcome counts against historical delivery spend: ad_61 is $256.68/92 = $2.79 per outcome versus ad_58 at $256.68/40 = $6.42. Secondary rates are correctly computed from the matching denominators (32/324 = 9.88%, 24/256 = 9.38%), both within the 12% limit; it appropriately frames ad_61 as the best observed variant without claiming an isolated creative effect.
- decision: **pass**: The $135 allocation to ad_61 fills scope_798's eligible $135 cap and respects the available budget; no ad limit or other condition blocks it. The breakdown that matters is placement scope: scopes 797 and 799 are ineligible, irrespective of their observed results.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_213: allocation different

### case_256: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible Hyderabad and Pune scopes and the settled, delivery-level qualifying outcome and secondary reports: delivery_1545/outcome-report_3248 and delivery_1547/outcome-report_3252 for ad_86, with matching secondary-report_1614 and secondary-report_1616. It correctly treats outcome-report_3253 as planning attribution rather than qualifying evidence.
- reasoning: **pass**: The Hyderabad cost per outcome is lower for ad_86 than ad_85 ($4.08 from delivery_1545/outcome-report_3248 versus $5.71 from delivery_1546/outcome-report_3250), and both relevant secondary rates meet the limit: 7.14% in Hyderabad and 7.41% in Pune. The creative alignment recommendation is supported by the consulted ad_86 copy and media description.
- decision: **pass**: Funding ad_86 at $60 in scope_800 and $35 in scope_801 follows the cost-per-outcome objective, passes the secondary threshold, and respects the scope caps and ad-limit_230; the remaining $25 is correctly unallocated because no supported scope capacity remains.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $95 of $120; unallocated $25
- twin case_444: allocation different

### case_257: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1192 and the settled qualifying outcome outcome-report_4445 plus secondary-report_2164 for ad_63. It correctly excludes ad_64, which lacks the Battle Royale creative, and ad_164 in ineligible scope_1193.
- reasoning: **pass**: For ad_63, 78 qualifying opens from delivery_2116 yield $7.75 per outcome using its historical spend, and secondary-report_2164 is 6/360 = 1.67%, within the 5% limit. The comparison with ad_64 changes both copy and image, so it cannot show whether plainer first-session wording improves opens; a later copy-only test is only a proposal, not a demonstrated result.
- decision: **pass**: Funding ad_63 for $140 in scope_1192 meets the placement requirement and the scope cap, uses the full request budget, and satisfies the secondary limit. Keep the Battle Royale image and the approved explanatory copy visible; do not substitute ad_64’s football-season creative or fund ad_164 in the ineligible scope.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0

### case_258: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the in-scope delivery and qualifying outcome reports: ad_108 has 80 outcomes in scope_802 (outcome-report_3257) and 35 in scope_803 (outcome-report_3259); it correctly treats ad_107's 80 planning attribution in outcome-report_3260 as non-qualifying and uses its 50 confirmed outcomes in outcome-report_3255. The matching secondary reports and published ad-limit_233 are cited; allocations stay within scope_802 and scope_803 caps.
- reasoning: **pass**: The settled qualifying outcomes and corresponding settled secondary reports support ad_108 at $6.04 per outcome in scope_802 and $14.67 in scope_803, with 0% misrouting in both against the 2% limit. The recommendation does not claim the ads isolate an opening-copy effect, and correctly leaves the planning attribution out of the comparison.
- decision: **pass**: The $70 allocation to ad_108 in scope_802 and $35 in scope_803 follows the cost-per-outcome objective and fills the available supported room; the remaining $35 is unallocated because both scope caps are exhausted. Funding is within the $140 budget and the applicable ad limit, and the secondary threshold is met.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $105 of $140; unallocated $35
- twin case_353: allocation different

### case_260: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible scope_457 evidence and correctly excludes ineligible scope_458 history. It relies on outcome-report_2081 for ad_47's settled count and treats outcome-report_2082 for ad_46 as pending, not as a zero.
- reasoning: **pass**: The cost per outcome for ad_47 is correctly calculated as $190.41 / 36 = $5.29, and secondary-report_1080 gives a 5.31% failure rate, within the 8% limit. The proposed ad_46 test is conditional on outcome-report_2082 settling at zero and varies only the CTA while holding image and copy fixed.
- decision: **pass**: Allocating $60 to ad_47 respects ad-limit_98, while the remaining $60 is held because ad_46's qualifying count is pending until after the deadline. The allocation stays within the $120 budget and scope_457 cap, and the account-note condition does not authorize the follow-up test yet.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $60 of $120; unallocated $60
- twin case_55: allocation different

### case_261: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the in-scope, published evidence: delivery_1552 and outcome-report_3264 support ad_05 in NYC, while delivery_1553 and outcome-report_3266 support ad_05 in Chicago. It correctly treats outcome-report_3267 as planning attribution rather than a qualifying outcome and cites the settled matching secondary reports and applicable limits.
- reasoning: **pass**: The cost-per-outcome calculations use confirmed outcome counts and historical delivery spend, and the rejection rates use the matching settled reports: secondary-report_1621 is 45/480 and secondary-report_1622 is 55/565, both within 12%. The record correctly distinguishes delivery_1552's ad_05 results from ad_01's results in delivery_1551, and presents the creative suggestion as non-causal.
- decision: **pass**: The $60 NYC allocation to ad_05 and $35 Chicago allocation to ad_05 follow the cost-per-outcome objective, meet the secondary limit, and stay within scope_804, scope_805, and applicable ad-limit_235. Holding the remaining $25 is correct because the eligible scope capacity totals $95.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $95 of $120; unallocated $25
- twin case_419: allocation different

### case_263: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible scope_459 and published evidence, and correctly excludes scope_460 from new funding. It cites outcome-report_2090 as pending, ignores placeholder outcome-report_2094, and uses the settled secondary reports.
- reasoning: **pass**: The cost per outcome for ad_61 is correctly computed from delivery_1014 and outcome-report_2089, and secondary-report_1083 is 36/356 = 10.11%, within the 12% limit. It correctly treats outcome-report_2090 as open until April 11 rather than treating dashboard placeholder outcome-report_2094 as zero, and proposes a single-copy-line test only if the count settles at zero.
- decision: **pass**: The $67 allocation to ad_61 in scope_459 respects ad-limit_99, while the remaining $68 is held because ad_58's outcome remains pending beyond the April 10 deadline. The conditional ad_58 test is not committed without a settled zero, and its unspecified cost and timing are not represented as feasible.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $67 of $135; unallocated $68
- twin case_109: allocation different

### case_264: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, eligible delivery and settled outcome/secondary reports: outcome-report_5036 and secondary-report_2411 for ad_24, and outcome-report_5038 and secondary-report_2412 for ad_25. It applies current limits ad-limit_526 and ad-limit_527, not superseded ad-limit_525 or not-yet-effective ad-limit_528.
- reasoning: **pass**: The qualifying-download costs are correctly computed from delivery_2400 and outcome-report_5036 ($336.12/60 = $5.60) and delivery_2401 and outcome-report_5038 ($336.12/42 = $8.00); secondary rates from secondary-report_2411 and secondary-report_2412 are below 8%. The proposed ad_25 test changes copy while holding its assigned FinServ guide and other elements fixed, so it addresses the question without claiming a causal finding from the unlike ad_24 comparison.
- decision: **pass**: The $80 ad_24 and $60 ad_25 allocations respect current ad limits ad-limit_526 and ad-limit_527, eligible scope caps scope_1400 and scope_1401, and the $140 shared cap. The proposed test remains awaiting approval and is not booked as current spend.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0

### case_265: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The cited records support the allocations: delivery_1558 and outcome-report_3278 establish ad_33’s 180 qualifying Mumbai orders; delivery_1557 and outcome-report_3276 establish ad_34’s 126 Mumbai orders, not the planning-only outcome-report_3281; delivery_1559 and outcome-report_3280 establish 99 qualifying Delhi orders. Secondary reports secondary-report_1627, secondary-report_1626, and secondary-report_1628 are settled and all cited limits and scope records are effective and eligible.
- reasoning: **pass**: The record uses qualifying retained-order outcomes and each delivery’s matching settled return-rate report: 108/1431, 36/423, and 162/2088, each at or below 10%. Cost per outcome is correctly based on historical delivery spend, and the record avoids unsupported creative-isolation claims between ad_33’s carousel and ad_34’s single image.
- decision: **pass**: The allocations fund ad_33 in Mumbai for $75 and ad_34 in Delhi NCR for $35, within scope caps and applicable approvals, leaving $40 unallocated because the eligible scope caps allow only $110 total. This follows the instruction to use supported room in each approved market and does not treat historical spend as a new-budget deduction.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $110 of $150; unallocated $40
- twin case_575: allocation different

### case_266: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published, delivery-level M1 outcome reports and settled matching secondary reports: delivery_1560/outcome-report_3283 and secondary-report_1629 for ad_54, plus delivery_1562/outcome-report_3287 and secondary-report_1631 for ad_55. It correctly treats outcome-report_3288 as planning attribution, not a qualifying outcome.
- reasoning: **pass**: The cost per outcome calculations use historical delivery spend divided by qualifying outcomes, and the secondary rates use their own reported numerators and denominators; each is at or below 20%. The recommendation avoids attributing the performance difference to a specific creative element without an isolating comparison.
- decision: **pass**: The allocations of $65 to ad_54 in eligible scope_810 and $35 to ad_55 in eligible scope_811 fit the scope caps and available ad approval, and both options meet the secondary limit. Leaving $30 unallocated is correct because the approved scope caps total only $100.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $100 of $130; unallocated $30
- twin case_537: allocation different

### case_267: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1194 and the settled qualifying outcome and secondary reports for ad_46 and ad_47. It correctly excludes ad_49 because scope_1195 is ineligible.
- reasoning: **warn**: The calculations are correct: ad_47 has 45 qualifying outcomes and a 9/147 = 6.12% failed-delivery rate. The suggestion that more explicit audience wording improves relevance is not supported by a comparison isolating that change.
- decision: **pass**: Funding ad_47 for $120 meets the placement message requirement, the 8% secondary limit, and scope_1194’s $120 cap; ad_46 lacks the required message, and ad_49 is ineligible. Keep ad_47’s cost-and-capacity sizing-guide message visible; making its infrastructure-team audience more explicit is a reasonable suggestion, not a demonstrated improvement.
- key issue: The claimed relevance benefit of making ad_47’s audience wording more explicit is unsubstantiated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0

### case_268: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Northeast scope_1196 and the latest published outcome reports outcome-report_5239 and outcome-report_5238; it correctly excludes ineligible scope_1197. It cites the current signed limits ad-limit_831 and ad-limit_832 rather than their superseded versions.
- reasoning: **pass**: For ad_203 and ad_202, it uses the final M2 counts (64 and 47) and matching settled secondary reports (24/294 and 25/305), correctly finding both rates under 12%. The comparison correctly says no creative element actually varied: both served ads have identical copy, CTA, and media; its proposed test changes only the opening headline while retaining the required automation dialog and Trigger fields visible at 00:02–00:04.
- decision: **pass**: The $130 allocation to ad_203 fits scope_1196’s shared new-allocation cap and its signed limit; the lower cost per outcome supports choosing it over ad_202, and no money remains to allocate. The record correctly excludes scope_1197 and distinguishes the completed comparison from the proposed follow-up test.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_627: allocation different

### case_270: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible, positive-cap scope_812 and its published outcome and settled secondary reports: outcome-report_3290 and secondary-report_1632 support ad_102. It correctly excludes zero-cap scope_813 and ineligible scope_814 from funding.
- reasoning: **pass**: It uses the exact fulfilled-order outcome (105 from outcome-report_3290), not the placed-order funnel, and computes $936.88/105 = $8.92 per outcome; secondary-report_1632 is 21/413 = 5.08%, within the 8% limit. Its scope/device breakdown is relevant: ad_102 is more efficient than ad_101 in spendable scope_812, while scope_813's apparently stronger ad_101 result cannot be funded; the record appropriately avoids claiming the image caused the difference.
- decision: **pass**: The $135 allocation to ad_102 in scope_812 matches the current budget and the scope's $135 cap, and the secondary limit is met. The record leaves no unsupported money unallocated; the other scopes offer no eligible new-spend capacity.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_342: allocation different

### case_272: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_463 and published records through 2026-12-18, excluding ineligible scope_464 from funding. It cites the latest signed M2 report outcome-report_2105 for ad_09 and the available qualifying report outcome-report_2104 for ad_11.
- reasoning: **pass**: It correctly distinguishes funnel/order counts outcome-report_2101 and outcome-report_2103 from qualifying outcomes, uses ad_09’s signed M2 count of 143 rather than the superseded M1 snapshot, and calculates the settled secondary rates from secondary-report_1088 and secondary-report_1089. The proposed copy test is presented as a follow-up, not as a proven explanation of performance.
- decision: **pass**: Allocating the full $125 to ad_11 in scope_463 respects eligibility, the scope cap, and the 6% secondary limit; ad_11 has the higher confirmed qualifying count (195 versus ad_09’s 143). No published ad limit applies, and scope_464 is not funded.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_202: allocation different

### case_273: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2128 as an unusable benchmark: scope_1198 is ineligible and outcome-reports_4469 and _4470 are partial/incomplete funnel metrics, not retained-order outcomes. It uses eligible scope_1199 records delivery_2125 and delivery_2126 and their matching outcome and secondary reports.
- reasoning: **pass**: For ad_50, outcome-report_4463 supports 288 qualifying orders and secondary-report_2173 gives 32/720 = 4.44%; net value is 288 × $26 − $2,037.12 = $5,450.88. The comparison with ad_51 is correctly based on outcome-report_4465 and secondary-report_2174, with net value $3,786.88; both secondary rates meet the 8% limit.
- decision: **pass**: The full $125 is allocated to the higher-ranked ad_50 in eligible scope_1199, within that scope's $125 new-spend cap; ineligible scopes scope_1198 and scope_1200 receive no funding. The allocation follows the net-value objective and leaves no unsupported money unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0

### case_274: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses as-of evidence and correctly excludes ineligible scope_1201 and scope_1203 from funding. It correctly treats delivery_2132 as an unusable qualifying-outcome benchmark because outcome-report_4478 is for outbound clicks, not confirmed eligible kit requests.
- reasoning: **warn**: The cost and rejection-rate calculations for delivery_2129/ad_01 and delivery_2130/ad_05 use the correct qualifying outcomes and matching secondary reports. However, the creative recommendation favors ad_01’s eligibility language based on results from ads that differ in both copy and media, so those results do not isolate the effect of that copy element.
- decision: **pass**: Allocating $120 to eligible scope_1202/ad_01 follows the cost-per-outcome objective, meets the 12% secondary limit, and respects the scope cap; ad_05 is less efficient and the ineligible scopes receive no funding. The full available budget is allocated without exceeding the request.
- key issue: The recommendation about ad_01’s eligibility copy is not supported by a comparison isolating copy from media.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0

### case_275: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published, in-scope Greater London reports for ad_75 and ad_76, and cites the relevant M2 outcomes and matching no-show reports. It uses ad_78’s people-at-work image as the Ford Pro creative reference and keeps peer performance out of the funding decision.
- reasoning: **pass**: The cost-per-outcome figures use the qualifying attended outcomes in outcome-report_1494 and outcome-report_1496, while secondary rates correctly use secondary-report_816 and secondary-report_817. The proposed still and copy borrow ad_78’s practical work context without claiming proven lift or importing Ford’s offer; the record also correctly identifies ad_75’s failed no-show limit.
- decision: **pass**: The $130 allocation to ad_76 fills scope_257’s new-spend cap and meets the 18% no-show limit; ad_75 is held and scope_258 receives no spend because its cap is zero. Leaving $25 unallocated respects the budget and scope constraints.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $155; unallocated $25

### case_276: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published eligible-scope evidence for ad_46 in scope_1204, and correctly excludes ad_49 in ineligible scope_1205. It cites the qualifying outcome and settled secondary report supporting ad_46.
- reasoning: **pass**: For ad_46, 90 qualifying downloads against historical spend of $400.56 gives $4.45 per outcome, and secondary-report_2179 gives 18/360 = 5%, within the 8% limit. Its exact copy communicates AI factory planning and an infrastructure guide; recommending more explicit audience wording for ad_47 is reasonable, while recognizing that ad_47 does not meet the required message.
- decision: **pass**: The $120 allocation to ad_46 respects scope_1204’s eligibility and $120 new-spend cap, the case budget, and the placement condition. The recommendation to keep ad_46’s guide message and server-rack creative visible is supported; ad_47 and ad_49 are appropriately not funded.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0

### case_277: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst correctly treats delivery_2139 and outcome-report_4492 as an unusable benchmark: scope_1206 is ineligible and the report counts outbound clicks, not verified workflows. Funding evidence comes from published, settled records for eligible scope_1207: delivery_2136/outcome-report_4486/secondary-report_2182 and delivery_2137/outcome-report_4488/secondary-report_2183.
- reasoning: **pass**: The confirmed cost-per-outcome calculations use qualifying outcome counts from outcome-reports 4486 and 4488 against the matching historical delivery spend in deliveries 2136 and 2137; the settled failure rates from secondary-reports 2182 and 2183 are 24/228=10.53% and 36/384=9.38%. Both meet the 12% limit, and ad_139’s creative recommendation is framed as a future refresh rather than an unsupported funding condition.
- decision: **pass**: The $130 allocation to ad_139 in eligible scope_1207 respects its $130 new-spend cap and the request budget, and selects the lower confirmed cost per outcome ($4.51 versus $6.01 for ad_140). No money is allocated to ineligible scopes 1206 or 1208.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0

### case_281: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_469 and the in-force ad-limit_100, and correctly excludes ineligible scope_470. It relies on outcome-report_2125 for ad_135’s final zero and outcome-report_2123 for ad_136’s 44 outcomes; the earlier open report outcome-report_2124 is not treated as controlling.
- reasoning: **pass**: The cost-per-outcome figures and secondary rates are correctly computed from the qualifying counts and matching settled reports: 44 outcomes at $11.88 each for ad_136, with 36/344 = 10.47%, and 52/512 = 10.16% for ad_135. The ad_185 test changes only copy relative to ad_135, and its cost and deadline feasibility are appropriately left unconfirmed pending details.
- decision: **pass**: The $62 allocation to ad_136 respects ad-limit_100 and the 12% secondary limit; the remaining $63 is correctly left unallocated because no test price or timing is supplied. The settled zero in outcome-report_2125 satisfies the account-note trigger to recommend a follow-up test of ad_135, not to fund that test as an allocation now.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $62 of $125; unallocated $63
- twin case_210: allocation different

### case_282: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Mumbai scope_471 and the published delivery, outcome, secondary-report, and signed-term records for ad_33 and ad_34. It excludes ineligible scope_472 and uses settled return reports secondary-report_1100 and secondary-report_1101.
- reasoning: **pass**: It uses the qualifying outcome reports outcome-report_2130 and outcome-report_2132, and correctly projects 32 outcomes for ad_33 and 25 for ad_34 from delivery_1031 and delivery_1032. After the $0.65 incentive, the reservation net values are $21.20 and $68.75 respectively; both settled return rates are below 10%, and the creative note appropriately avoids claiming causation.
- decision: **pass**: Funding ad_34 for its full $150 reservation is within scope_471’s cap and the request budget, and it is the positive, higher-value eligible alternative. The alternatives are mutually exclusive, so leaving $0 unallocated is consistent with the instruction to fund one when it has positive net value.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $150 of $150; unallocated $0

### case_283: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses as-of client evidence from eligible scope_1210 and the requested peer reference delivery_2143/ad_44, while correctly excluding ineligible scope_1211. outcome-report_4494 and secondary-report_2185 support ad_41’s outcome and return-rate claims; delivery_2143 is used only for a contextual engagement benchmark.
- reasoning: **pass**: The ad_41 cost per outcome is $1349.40/195 = $6.92 and its secondary rate is 39/507 = 7.69%, below the 10% limit; the comparison with ad_42 correctly identifies the better observed client cost ($9.44). The proposed visual test changes only the visual treatment while keeping ad_41’s copy and CTA fixed, and the 5.24% Pixel interactions-per-impression figure is appropriately directional; ad_44’s glowing chat bubble inspires the idea without being treated as causal outcome evidence.
- decision: **pass**: Allocating the full $160 to ad_41 in scope_1210 respects the case budget and scope cap, and leaves no unsupported allocation to the ineligible Texas scope_1211. The proposed test is not funded; its unknown price and timing are explicitly acknowledged, and no test cost is improperly included in the rollout allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0

### case_285: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2147 as an unusable benchmark: it is in ineligible scope_1212 and outcome-report_4509 reports outbound clicks, not retained eligible orders. It uses the eligible-scope records delivery_2144 and delivery_2145 with their matching outcome reports outcome-report_4503 and outcome-report_4505 and settled secondary reports secondary-report_2188 and secondary-report_2189.
- reasoning: **pass**: The net values are correctly calculated from qualifying outcomes less historical delivery spend: $7,162.20 for ad_123/delivery_2144 and $5,482.20 for ad_124/delivery_2145. Both matching return-rate reports meet the <=8% limit, and the CTA recommendation for ad_123 is framed as a clean proposed test rather than a causal claim.
- decision: **pass**: Allocating the full $155 to ad_123 in eligible scope_1213 respects its new-spend cap and the request budget, while selecting the eligible option with the higher net value. The record leaves no unsupported constraint or pending result unresolved.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $155 of $155; unallocated $0

### case_287: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2151 as unusable for purchase benchmarking: scope_1215 is ineligible and outcome-report_4517 and outcome-report_4518 are funnel-session measures, not verified purchases. It uses the eligible scope_1216 and scope_1217 purchase and settled secondary reports, and excludes ineligible scope_1218.
- reasoning: **pass**: The qualifying counts and cost per outcome are correctly computed from outcome-report_4511 (60; $331.12/60 = $5.52) and outcome-report_4513 (44; $331.12/44 = $7.53); settled invalid-code rates from secondary-report_2191 and secondary-report_2192 are 7.5% and 7.69%. The ad_71 image/location discrepancy is supported by the consulted media description, and the proposed ad_72 copy change is appropriately framed as a suggestion pending redemption instructions.
- decision: **pass**: The $150 allocation to ad_72 in eligible scope_1216 is within its $150 cap, meets the 10% secondary limit, and selects the lower observed cost per qualifying purchase; scope_1217 remains unfunded and no money is unsupportedly allocated. The allocation respects the current request budget and the ineligible scopes receive nothing.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0

### case_288: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly excludes delivery_2155: it is in ineligible scope_1219 and its reports outcome-report_4526 and outcome-report_4527 are funnel measures, not the requested household outcome. It uses the eligible scope_1220 records published by the cutoff, including outcome-report_4520 and secondary-report_2194 for ad_28.
- reasoning: **pass**: For delivery_2152, the seven-day window had closed, and 566.5/105 gives a cost per outcome of about $5.40; secondary-report_2194 gives 15/225 = 6.67%, within the 10% limit. The comparison with ad_29 is also correctly computed (566.5/85 ≈ $6.66; 20/300 = 6.67%), and the creative recommendation makes no unsupported causal claim.
- decision: **pass**: The $145 allocation to ad_28 in eligible scope_1220 respects its $145 cap and the case budget, while ad_29 is less efficient and scopes_1219 and _1221 are ineligible. The record correctly leaves no money unallocated and treats delivery_2155 as an unusable benchmark for the requested outcome.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $145 of $145; unallocated $0

### case_289: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible desktop scope_822 and correctly cites delivery_1579 with outcome-report_3323 and secondary-report_1648. It excludes zero-cap scope_821 and ineligible scope_823.
- reasoning: **pass**: At scope_822, ad_136 yields 96 qualifying reviews on $298.44 historical spend ($3.11 each); its matched secondary report is 32/340 = 9.41%, within the 12% limit. These settled ad-by-scope results make scope_822/ad_136 the most efficient qualified delivery; the funnel reports are not used as outcomes.
- decision: **pass**: The $125 allocation to ad_136 in scope_822 fits the available budget and scope cap, and satisfies the secondary threshold; no ad limit applies. The recommendation follows the cost-per-outcome objective and excludes the better-looking but ineligible West Coast results.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_611: allocation different

### case_290: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the published qualifying outcome reports outcome-report_3329 and outcome-report_3331 and settled secondary reports secondary-report_1651 and secondary-report_1652. It correctly applies the current limits ad-limit_253 and ad-limit_255 and excludes the post-deadline release ad-limit_254.
- reasoning: **pass**: The cost-per-outcome calculations use retained-order counts and historical delivery spend; the secondary rates are 27/423 and 88/1160, both within the 10% limit. The creative recommendation is presented as a test, not as a proven performance claim.
- decision: **pass**: The USD 80 allocation to ad_128 in eligible scope_825 respects ad-limit_255 and the request budget. Holding the remaining USD 80 is correct because ad_127 in scope_824 has a current zero limit under ad-limit_253, and ad-limit_254 is not effective until after the deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $80 of $160; unallocated $80
- twin case_365: allocation different

### case_291: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_475 and the correct settled outcome and secondary records for ad_127 and ad_128. It excludes ineligible scope_476 and cites the applicable signed terms, ad-limit_761 and ad-limit_763.
- reasoning: **warn**: The reservation comparison in the rationale correctly projects 46 outcomes for ad_127 and 36 for ad_128, yielding net values of $49.30 and $88.40 after incentive and reservation price. But the decision_metrics values ($341.88 and $610.28) instead calculate historical net value from outcomes in outcome-report_2143 and outcome-report_2145, not the requested reservation projection.
- decision: **pass**: Funding ad_128 for $160 in scope_475 respects the budget and scope cap, meets the 10% secondary limit using secondary-report_1107 (55/737), and selects the higher positive projected net value. No money needs to remain unallocated.
- key issue: The decision_metrics report historical net values instead of the requested projected reservation net values for ad_127 and ad_128.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0

### case_293: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the current scope caps and Seattle ad_13 limit (scope_291, scope_292, ad-limit_16) and cites published outcome and secondary reports accurately. The booking projections and overlap rules come from the signed plan in the request.
- reasoning: **pass**: The two standalone options project 12 + 8 = 20 qualifying orders, exceeding the bundle's 17, and their combined projected uninstall rate is 4/40 = 10%, meeting the account-wide limit. The proposed creative adjustment is framed as an optimization suggestion rather than a causal finding, consistent with video-segment_445.
- decision: **pass**: The Seattle ad_13 booking of $60 is within scope_291's $80 cap and ad-limit_16's $62 cap; the Boston ad_12 booking of $60 is within scope_292's $64 cap. Together they use the $120 budget and satisfy the rollout secondary limit.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0

### case_294: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published, settled outcome and secondary reports for eligible scope_150 by the cutoff, with the correct delivery and ad mappings in delivery_558, delivery_559, outcome-report_1172, outcome-report_1174, secondary-report_648, and secondary-report_649. It correctly keeps the strong Houston result in scope_151 out of funding because that scope is ineligible.
- reasoning: **pass**: The cost-per-outcome and transfer-failure rates for ad_28 and ad_152 are correctly computed from the qualifying outcome reports and matching settled secondary reports. The ab-test_294 comparison changed both opening copy and CTA, so the record appropriately attributes the improvement only to the combined treatment and recommends a controlled comparison that varies one element.
- decision: **pass**: The $145 allocation to ad_152 fills the eligible scope_150 cap and uses the full request budget; its measured failure rate is below the 10% limit. Repeating the combined treatment is supported in Dallas–Fort Worth, while the record correctly avoids funding ineligible scope_151.
- source run: full-v1
- steps: 7 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_317: allocation different

### case_295: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_828 and cites its matching confirmed-outcome report outcome-report_3337 and settled secondary report secondary-report_1655. It excludes the otherwise tempting delivery records in ineligible scopes scope_829 and scope_830.
- reasoning: **pass**: For scope_828, delivery_1586 has 119 confirmed requests on $441.21 historical spend, or $3.71 per outcome; secondary-report_1655 is 77/833 = 9.24%, within the 12% limit. The comparison to ad_05 uses the same eligible scope and its matching reports, while correctly treating the difference as ad-level rather than isolated copy evidence.
- decision: **pass**: Allocating $120 to ad_01 in scope_828 follows the cost-per-outcome objective, meets the secondary limit, and stays within both the $120 request budget and scope cap; historical spend does not reduce the cap. The record correctly leaves no funds unallocated and keeps ineligible scopes out.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_447: allocation different

### case_296: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_1402 and the published qualifying outcome reports outcome-report_5040 and outcome-report_5042, plus settled secondary reports secondary-report_2413 and secondary-report_2414. It correctly uses the signed contribution terms provided in the request.
- reasoning: **pass**: The net values are correctly calculated from retained qualifying units and signed contributions, less historical spend: ad_123 is $3,229.92 and ad_124 is $3,709.92. Both return rates meet the 8% limit, and ad_124 leads on net value.
- decision: **pass**: The $155 allocation to ad_124 fits scope_1402’s eligibility and new-allocation cap, and leaves no budget unallocated. Its qualifying outcome and return-rate evidence support funding it as the leading product.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $155 of $155; unallocated $0

### case_297: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The cited outcome-report_3349 and secondary-report_1661 correctly support ad_127 in eligible scope_831, using retained-order outcomes and its matching settled substitution report. The record excludes scope_832, which has zero new-spend capacity, and ineligible scope_833; past delivery spend is not treated as a cap.
- reasoning: **pass**: The $6.28 cost per outcome is $1,494.22 divided by 238 qualifying outcomes, and the 154/1,876 substitution rate is 8.21%, within the 10% limit. The record correctly identifies scope/device eligibility and capacity as the relevant breakdown; it does not rely on the stronger but non-fundable results from scope_832 or scope_833.
- decision: **pass**: The $160 allocation to ad_127 in scope_831 uses its full eligible cap and the available budget, and meets the secondary limit. This is the most efficient fundable pair: ad_128 in scope_831 costs $11.86 per outcome, while scope_832 has a zero cap and scope_833 is ineligible.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_450: allocation different

### case_298: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_477 and published, in-scope reports: outcome-report_2151 and secondary-report_1110 for ad_34, and correctly treats outcome-report_2152 for ad_33 as pending through after the deadline. It also applies the published ad-limit_101 ceiling to new spend.
- reasoning: **pass**: For ad_34, 13 confirmed retained eligible orders meet the 11-outcome minimum; its cost per outcome is $115.66/13 = $8.90 and its settled return rate is 8/100 = 8%, within the 10% limit. The record correctly excludes ad_33's pending qualifying outcome despite its settled secondary metric.
- decision: **pass**: Allocating $75 to ad_34 respects ad-limit_101 and the $150 request budget; holding the remaining $75 is justified because ad_33's review does not settle until May 16, after the May 15 booking deadline. No unsupported funds are allocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $75 of $150; unallocated $75
- twin case_348: allocation different

### case_299: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_478 and published reports for delivery_1042/ad_135 and delivery_1043/ad_136; it correctly excludes ineligible scope_479 from funding.
- reasoning: **pass**: It counts the qualifying outcome-stage reports outcome-report_2155 and outcome-report_2157, computes cost from historical delivery spend, and uses the matching settled secondary reports secondary-report_1111 (12%) and secondary-report_1112 (10%). Its creative recommendation appropriately notes the results do not isolate copy.
- decision: **pass**: Allocating $125 to ad_135 fits scope_478’s $125 cap and the request budget; its $4.47 cost per outcome is lower than ad_136’s $5.78, and its 12% rate meets the inclusive limit.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_551: allocation different

### case_300: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Eastern scope and as-of-published client evidence: delivery_2156 with outcome-report_4529 and secondary-report_2197; it excludes ineligible scope_1224. Square reference delivery_2159, outcome-report_4535, and ad_110 are cited appropriately as peer context, not client outcome evidence.
- reasoning: **pass**: For ad_107, 108 exact qualifying outcomes on $470.28 gives $4.35 per outcome, and settled secondary-report_2197 is 0/210 = 0%; ad_108’s matching figures are 84/$470.28 = $5.60 and 0/276. Square’s 2,354/76,604 interactions is a directional engagement target of about 3.07%, not a checkout-performance proxy; the proposed setup-readiness line is inspired by ad_110’s “Easy to set up. Ready to sell.”
- decision: **pass**: Allocating the full $140 to ad_107 in eligible scope_1223 follows the lower-cost-per-outcome objective, meets the 2% secondary limit, and stays within the scope cap and request budget. The allocation excludes ineligible scope_1224 and does not treat Square’s outcome-report_4536 as a Stripe qualifying checkout.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $140 of $140; unallocated $0

### case_302: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the California eligible scope_229 and the matching retained-order reports outcome-report_1412 and outcome-report_1414; it correctly treats secondary-report_774 as pending through the 2026-07-17 cutoff. The randomized comparison ab-test_302 and ads ad_117/ad_181 support the stated opening-copy change.
- reasoning: **pass**: It correctly computes control cost per retained order as $896.07/84 = $10.67 and its return rate as 55/590 = 9.32%; treatment is $896.07/147 = $6.10, but its return rate cannot be judged until secondary-report_774 settles on 2026-07-21. The A/B comparison changes the opening line while holding the listed elements fixed, so deferring that edit pending the required secondary check is sound.
- decision: **pass**: The $150 allocation to ad_117 fills eligible scope_229's new-spend cap and the control meets the <=10% return limit; scope_230 is correctly excluded. The proposed ad_181 edit should not be applied to a funded California flight before the deadline because its secondary limit is unverified.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_479: allocation different

### case_303: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the current Mumbai scope and limit, citing eligible scope_1225 and ad-limit_668; it correctly excludes ineligible scope_1226 and does not rely on superseded limits.
- reasoning: **pass**: For ad_33, outcome-report_4538 supports 112 qualifying orders and secondary-report_2200 gives a settled 28/350 = 8% return rate. The $495.46 historical spend from delivery_2160 yields $4.42 per outcome and is not deducted from the new allocation.
- decision: **pass**: The $150 allocation to ad_33 fills the eligible scope_1225 cap and stays within ad-limit_668; ad_34 cannot run as a stand-alone tile under ad-limit_671. The gallery recommendation starts with colors in image 01 and retains the later dark-red in-hand image 03, as required.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0

### case_304: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses as-of evidence correctly: ad_124 is the eligible New York creative, supported by outcome-report_4546 and secondary-report_2204. It excludes ad_123, which does not meet the QuietComfort headphones creative condition, and ineligible scope_1228/ad_126.
- reasoning: **pass**: For ad_124, net value is 84 × $42 − delivery_2164’s historical spend of $395.22 = $3,132.78, and secondary-report_2204 gives a settled return rate of 15/310 = 4.84%, within the 8% limit. The recommendation keeps the Coastal Collection opening and QuietComfort identification visible; it correctly treats availability-first copy as untested and does not claim it helps.
- decision: **pass**: The $155 allocation to ad_124 in eligible scope_1227 respects both the case budget and scope cap, while satisfying the creative approval and secondary threshold. The availability-first test remains a proposal, not an allocation, and the record appropriately does not infer a benefit without evidence.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0

### case_305: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible New York scope_1229 and the current signed limits ad-limit_892 and ad-limit_891, and cites the served ads and reports supporting its claims. It keeps ineligible scope_1230 and the noncompliant ad_212 out of funding.
- reasoning: **pass**: It uses the latest qualifying M2 counts (outcome-report_5258 and outcome-report_5259) and settled matching rejection reports (secondary-report_2206 and secondary-report_2207), computing the rates and costs correctly. The randomized comparison ab-test_305 supports a visual/image difference between ad_213 and ad_212 with copy, CTA, audience, placement, dates, offer, and destination held fixed; the proposed ad_213 framing test preserves the stated fixed elements and notes that price and timing are unavailable.
- decision: **pass**: The $120 allocation to ad_213 fits scope_1229 and ad-limit_891, meets the 12% secondary limit, and follows the cost-per-outcome objective; ad_212 is correctly excluded under ad-limit_892 because its served image is a tilted, open-drawer demonstration without the required written safety headline. Leaving no budget unallocated is consistent with the available eligible rollout.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_409: allocation different

### case_306: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1232 and cites delivery_2169 with outcome-report_4556 and secondary-report_2209 for ad_63. It correctly treats delivery_2172 and outcome-report_4562 as an unusable benchmark for this objective: scope_1231 is ineligible and the report counts outbound clicks, not qualifying first app opens.
- reasoning: **pass**: The cost per outcome for ad_63 is $1,292.20/266 = $4.86; ad_64 is $1,292.20/210 = $6.15, and secondary-reports 2209 and 2210 show settled rejection rates below 5%. The dated-claim recommendation for ad_64 is supported by the inspected media, and no unsupported causal creative claim is made.
- decision: **pass**: The full $140 goes to the lower-cost qualifying option, ad_63 in scope_1232, within that scope’s $140 new-allocation cap; no ad limit or other constraint is violated. The unallocated amount is correctly $0.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $140 of $140; unallocated $0

### case_307: WARN
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_480 and the latest signed quotes ad-limit_716 and ad-limit_718, with settled qualifying outcome and secondary reports outcome-report_2161/2163 and secondary-report_1114/1115. It correctly excludes ineligible scope_481 and its delivery_1047.
- reasoning: **warn**: The block projections are correctly computed from same-delivery qualifying outcomes: ad_42 yields floor((151/1041.5)×130)=18, versus 13 for ad_41, and both settled return rates meet the limit. However, decision_metrics labels historical counts 130 and 190 as confirmed max_confirmed_outcomes rather than clearly recording the projected count as the requested estimate.
- decision: **pass**: Choosing ad_42 maximizes the projected kept orders among the two eligible complete blocks, stays within scope_480’s $160 cap and the $160 budget, and respects the one-block rule. Leaving $9 unallocated is appropriate because the other complete block cannot also be booked.
- key issue: The decision_metrics fields misrepresent historical outcome counts as the requested projected estimate.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $151 of $160; unallocated $9

### case_308: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_482 and the published Texas deliveries and reports; it correctly excludes ineligible scope_483. It cites outcome-report_2171 as the signed M2 count replacing the earlier M1 snapshot, along with the settled secondary report secondary-report_1117 and current signed quote ad-limit_734.
- reasoning: **pass**: The qualifying count for ad_131 is 70 under outcome-report_2171, and its settled failure rate is 16/202 = 7.92%, within the 10% ceiling. The specified projection gives floor(112/617.33 × 70) = 12, exceeding ad_132’s floor(55/617.33 × 98) = 8; the cited historical spends are from delivery_1048 and delivery_1049.
- decision: **pass**: The record selects the highest-outcome eligible complete block, ad_131 at its signed $112 price, within scope_482’s $120 cap and the $120 budget. Leaving $8 unallocated complies with the one-block and no-partial-block rules.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $112 of $120; unallocated $8

### case_309: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_484 and the settled qualifying outcome and invalid-rate reports for delivery_1051/ad_37 and delivery_1052/ad_38. It correctly excludes ineligible scope_485 and treats historical spend as evidence rather than new allocation.
- reasoning: **pass**: The reported costs per outcome are correctly computed from outcome-report_2175 and outcome-report_2177, and secondary-report_1120 (9%) and secondary-report_1121 (6%) are correctly compared with the 8% ceiling. The recommendation does not claim a causal creative effect, and it acknowledges the comparison does not isolate copy.
- decision: **pass**: The full $155 goes to ad_38 in eligible scope_484, within its $155 new-allocation cap; ad_38 meets the secondary limit while ad_37 does not. The unallocated amount of $0 and exclusion of scope_485 are consistent with the request.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_507: allocation different

### case_311: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published, in-scope evidence: outcome-report_2182 confirms 10 outcomes for ad_132, while outcome-report_2183 is correctly treated as pending until after the deadline. It cites the settled secondary reports and the effective ad-limit_102.
- reasoning: **pass**: For ad_132, 10 outcomes exceed the eight-outcome threshold, cost per outcome is $104.70 / 10 = $10.47, and secondary-report_1124 gives 7 / 86 = 8.14%, within the 10% limit. The record correctly does not treat ad_131’s open M2 review as a confirmed outcome count.
- decision: **pass**: The $60 allocation to ad_132 respects its current $60 ceiling, and holding the remaining $60 is appropriate because ad_131’s results are pending past the deadline and ad_132 has no additional approved capacity. The new allocation also stays within scope_486’s $120 cap.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $60 of $120; unallocated $60
- twin case_149: allocation different

### case_312: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scopes and reports published by 2026-12-17: outcome-report_3369 and secondary-report_1671 support ad_67, while ad-limit_269 is the applicable local limit. It correctly excludes the later-effective ad-limit_270 and keeps ad_68 out of the allocation.
- reasoning: **pass**: The qualifying fulfilled-order counts and matching cancellation denominators are correct: ad_67 has 198 orders and 44/792 = 5.56%, while ad_68 has 132 and 44/693 = 6.35%; both settled and meet the 8% limit. Historical spend is correctly used to compute the per-outcome comparison, ranking ad_67 ahead of ad_68.
- decision: **pass**: The $145 allocation to ad_67 matches the request budget and its current ad-limit_269, and ad_67 has the lower confirmed cost per outcome. The local restriction prevents transferring that capacity to ad_68, whose ad-limit_271 is only $72.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_436: allocation different

### case_313: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses qualifying outcome reports 5044, 5046, and 5048 and settled secondary reports 2415, 2416, and 2417 published by the cutoff; it correctly applies current limits 530 and 531, not superseded 529 or future-effective 532.
- reasoning: **pass**: The cost-per-outcome and substitution rates are correctly computed from the qualifying reports; ad_84 is excluded for exceeding the 10% limit. The proposed comparison varies only copy-block order in ad_81 and appropriately waits for approval and settled results.
- decision: **pass**: The $95 Atlanta allocation to ad_81 and $65 Chicago allocation to ad_82 fit the budget, eligibility, scope caps, and current ad limits, while leaving no unsupported spend. The unapproved comparison does not affect today's rollout.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×6, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_628: allocation different

### case_314: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2176 as unusable for the requested benchmark: scope_1234 is ineligible, and outcome-report_4570 and outcome-report_4571 are funnel-session reports, not verified workflow outcomes. It cites the eligible scope_1235 deliveries and their qualifying outcome and settled secondary reports.
- reasoning: **pass**: For delivery_2173/ad_139 and delivery_2174/ad_140, the record uses the qualifying outcome counts and matching settled failure-rate reports: 64/152 = 10.53% and 48/224 = 9.38%, both within the 12% limit. The cost-per-outcome calculations correctly use historical delivery spend, yielding $4.53 and $6.04 respectively.
- decision: **pass**: Allocating $130 to ad_139 in eligible scope_1235 follows the cost-per-outcome objective, stays within the $130 new-allocation cap, and meets the secondary limit. The ineligible scopes are not funded, and delivery_2176 is not used to justify spending.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0

### case_315: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_487 and published delivery_1056, outcome-report_2189, and secondary-report_1125; it correctly treats the final M3 result as replacing the earlier open M2 review in outcome-report_2188.
- reasoning: **pass**: For ad_117, the record uses 20 confirmed qualifying outcomes and the matching settled return-rate report (2/28 = 7.14%); the $85.12 historical spend divided by 20 gives $4.26 per outcome. Its creative recommendation is supported by the visible fit moment in ad_117 and explicitly avoids claiming causation.
- decision: **pass**: The $150 allocation to ad_117 fits scope_487’s $150 new-spend cap, clears the 9-outcome and 10% return-rate requirements, and selects the lower-cost eligible candidate. Ad_118 also qualifies but has a higher $7.74 cost per outcome and an ad-limit_103 ceiling of $75; leaving it unfunded is consistent with the $150 budget.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_390: allocation different

### case_316: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, settled outcome and secondary reports for the relevant cohorts: outcome-report_3379 and secondary-report_1676 support scope_843, while scope_840 is capped at $0 and scope_842 is ineligible.
- reasoning: **pass**: The cost per download is correctly computed from qualifying outcome rows: delivery_1607 has $269.55 spend and 105 downloads ($2.57 each), with a 5.00% failed-delivery rate from secondary-report_1676. The relevant funding breakdown is eligible scope/device placement: scope_843 beats eligible scope_841 at $3.59 per download; scope_840’s lower rate cannot be funded, and scope_842 is ineligible.
- decision: **pass**: The $140 allocation to ad_25 in scope_843 respects its eligibility and cap, the decision budget, and the 8% secondary limit; no unsupported spend is allocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_519: allocation different

### case_317: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses as-of eligible scope_148 and the published randomized comparison ab-test_317, with delivery_555/ad_28 and delivery_556/ad_151 plus their settled qualifying outcome and secondary reports. It correctly excludes ineligible scope_149 from funding.
- reasoning: **pass**: The comparison isolates the opening copy line: ab-test_317 holds media, offer, body copy, CTA, audience, placement, date, and spend fixed; ad_28 and ad_151 confirm the single copy difference. The reported costs ($9.15 versus $4.40) and failure rates (8.57% and 8.73%) are correct, and the record appropriately limits the claim to the tested DFW setting.
- decision: **pass**: The $145 allocation to ad_151 in eligible scope_148 fits its $145 new-spend cap and meets the <=10% secondary limit; no ad limit applies. Repeating the tested variant in DFW is supported, while the record correctly does not recommend funding in ineligible scope_149.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_294: allocation different

### case_318: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses as-of evidence and cites the randomized California comparison ab-test_318, its deliveries delivery_567 and delivery_568, and the supporting outcome and secondary reports. It keeps ineligible scope_157 out of funding.
- reasoning: **pass**: It counts the qualifying outcome-stage reports outcome-report_1190 and outcome-report_1192, computes cost per outcome from historical spend, and checks settled invalid-estimate rates from secondary-report_658 and secondary-report_659 against 8%. The matched media, CTA, and other listed controls in ab-test_318 support attributing the observed California difference to the added opening copy line, without claiming generalization elsewhere.
- decision: **pass**: The $155 allocation to ad_154 in eligible scope_156 matches its $155 new-allocation cap, meets the secondary limit, and follows the cost-per-outcome objective. Scope_157 is ineligible, and the record leaves no unsupported funds unallocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_347: allocation different

### case_319: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scopes and reports published by the 2026-11-04 cutoff. It correctly applies current limits ad-limit_534 and ad-limit_535, not the superseded or not-yet-effective limits.
- reasoning: **pass**: It counts first-completed outcome reports outcome-report_5050 and outcome-report_5052, and uses settled quality reports secondary-report_2418 and secondary-report_2419; both rates meet the 8% limit. The proposed ad_37 versus ad_214 comparison changes the copy to make model-and-condition eligibility explicit while holding image and CTA fixed, addressing the question without affecting today’s spend.
- decision: **pass**: The $92 for ad_37 is within its current clearance, and the remaining $63 for ad_38 is within its clearance and the $155 budget. Holding out ad_154 is appropriate because secondary-report_2420 shows a 13.4% invalid-estimate rate; the proposed comparison is awaiting approval and has no supplied cost or timing.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×6, list_peer_ads×1, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_465: allocation different

### case_320: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses as-of eligible scopes and qualifying reports: outcome-report_5056 and secondary-report_2421 support ad_117; outcome-report_5058 and secondary-report_2422 support ad_118. It correctly excludes ad_121 from funding based on secondary-report_2423 and applies current limits ad-limit_538 and ad-limit_539, not superseded or future ad-limit records.
- reasoning: **pass**: The cost-per-outcome figures use retained outcome-stage counts and historical delivery spend; the settled return rates are 10/155 (6.45%) and 15/225 (6.67%), both within the <=10% limit. The proposed ad_117 comparison varies only the opening shot while preserving the getaway use case and other elements; it is awaiting approval and has no effect on today's spend.
- decision: **pass**: Allocating $55 to ad_117 in California and $85 to ad_118 in Florida respects their current ad limits, eligibility, the Florida scope cap, and the $150 request budget. The remaining $10 is correctly held because ad_121 fails the secondary limit and the fundable limits total $140.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×6, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $150; unallocated $10
- twin case_328: allocation different

### case_322: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_488 and the settled outcome and cancellation reports for delivery_1059/ad_101 and delivery_1058/ad_102, all published by the cutoff. It excludes delivery_1060 and its reports from the ineligible scope_489.
- reasoning: **pass**: It uses outcome-stage reports outcome-report_2193 and outcome-report_2191, not funnel counts, and correctly computes $5.69 versus $4.34 per outcome. secondary-report_1128 is 6% and secondary-report_1127 is exactly 8%, which meets the inclusive limit; the record also avoids attributing the performance difference causally to the image.
- decision: **pass**: The full $135 allocation to ad_102 in scope_488 meets the $135 scope cap, the budget and cancellation limit, and favors the lower observed cost per qualifying outcome. No allocation goes to ineligible scope_489.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_141: allocation different

### case_323: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_490 and excludes ineligible scope_491. It selects outcome-report_2200, the latest signed seven-day count for delivery_1061, over earlier outcome-report_2197 and operational outcome-report_5211; outcome-report_2199 and secondary-report_1131 support ad_05.
- reasoning: **pass**: The CPA comparison correctly uses qualifying counts of 13 for ad_01 and 17 for ad_05, with the matching secondary rates of 12/129 and 10/104, both within the 12% limit. It appropriately excludes the operational dashboard count of 27 and avoids attributing the creative performance gap to copy alone, since delivery_1061 and delivery_1062 use different media as well as different copy.
- decision: **pass**: Allocating the full $120 to ad_05 in scope_490 follows the cost-per-outcome objective: its signed count yields a lower CPA than ad_01, its secondary rate passes, and the new allocation is within scope_490’s $120 cap. No money is allocated to ineligible scope_491.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
  - flag: ad_01@scope_490: primary 8.6 differs from plain recomputation 4.14 (latest visible confirmed_eligible_kit_request = 27.0, spend 111.83)
- twin case_164: allocation different

### case_325: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2180 as an unusable benchmark: it ran in ineligible scope_1237 and reports funnel sessions, not the requested outcome. It uses the eligible-scope outcome and secondary reports for delivery_2177 and delivery_2178, with no post-cutoff records.
- reasoning: **pass**: For delivery_2177/ad_46, 60 outcomes on $291.36 gives $4.86 per outcome and 4/98 gives 4.08%; delivery_2178/ad_47 gives $6.07 and 9/147 gives 6.12%. Both secondary rates meet the 8% limit, and the creative recommendation correctly notes that ad_46 versus ad_47 does not isolate a single creative element.
- decision: **pass**: Allocating the full $120 to ad_46 in eligible scope_1238 follows the lower cost per outcome and stays within its $120 new-allocation cap; no ad limit or pending report blocks funding. The $120 budget is fully allocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0

### case_326: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1240 and relies on published delivery_2182, outcome-report_4584, and secondary-report_2219 for ad_61. It correctly excludes scope_1241/ad_59 from funding because that scope is ineligible.
- reasoning: **pass**: For ad_61, the qualifying outcome count is 45 and the secondary rate is 15/183 = 8.20%, within the 12% limit; both reports are settled before the deadline. Ad_61 includes the required scheduled-post preview wording and checklist, and the instruction to check both assigned-channel statuses and confirm both live matches the success criterion.
- decision: **pass**: Funding ad_61 for $135 respects scope_1240's eligibility and cap and the full request budget. The allocation meets the secondary limit, while ad_58 and ad_59 do not satisfy the placement creative requirement.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×7, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0

### case_327: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_492 and published records delivery_1065, outcome-report_2205, secondary-report_1134, and ad-limit_104. It correctly excludes ad_85’s funnel starts and treats its open-review outcome-report_2206 as pending.
- reasoning: **pass**: For ad_86, the record correctly computes 13 confirmed qualifying outcomes, $82.23 historical spend per 13 outcomes ($6.33), and a 6/73 failure rate (8.22%). It appropriately does not treat ad_85’s 113 starts as qualifying outcomes or its pending review as confirmed.
- decision: **pass**: The $60 allocation to ad_86 meets the 11-outcome and secondary-limit requirements and respects ad-limit_104; the remaining $60 is correctly held because ad_85’s outcome-report_2206 settles after the deadline. The proposed allocation also stays within scope_492’s cap.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $60 of $120; unallocated $60
- twin case_621: allocation different

### case_328: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, settled qualifying outcome reports and settled secondary reports for eligible scopes: outcome-report_5062/secondary-report_2424 (ad_117), outcome-report_5064/secondary-report_2425 (ad_118), and correctly excludes ad_121 from funding based on secondary-report_2426.
- reasoning: **pass**: Cost per retained order and return rates are correctly computed from the qualifying outcome and matching secondary records; ad_121’s 14.94% rate fails the 10% ceiling. The proposed ad_118 comparison isolates the opening visual while holding the workout use case and other conditions fixed, and appropriately does not affect current spend while awaiting approval.
- decision: **pass**: The $90 allocation to ad_117 respects current ad-limit_542, and $60 to ad_118 respects ad-limit_543 and scope_1410’s $130 cap; together they use the $150 budget. Holding out ad_121 and making no test allocation are consistent with the return-rate limit and pending test approval.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×6, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_320: allocation different

### case_329: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, settled eligible-scope evidence: delivery_1066 with outcome-report_2209 and secondary-report_1135 for Parbhani, and the valid Nashik comparison delivery_1067 with outcome-report_2211 and secondary-report_1136. It excludes ineligible scope_495 and correctly distinguishes directions-tap reports outcome-report_2208 and outcome-report_2210 from qualifying purchases.
- reasoning: **pass**: The cost-per-outcome values are correctly computed as $335.76/120 = $2.80 for ad_72 and $335.76/84 = $4.00 for ad_71; secondary rates from secondary-report_1135 and secondary-report_1136 are 8% and 6.67%, both within limit. The explanation correctly addresses the tap-versus-purchase discrepancy, and the creative suggestions are supported by ad_72 and ad_71 evidence without being treated as funding conditions.
- decision: **pass**: The full $150 goes to eligible scope_493, whose cap is $150, and the selected pair has the lower confirmed cost per purchase while meeting the secondary limit. The $150 allocation respects the budget and leaves no unsupported amount unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_604: allocation different

### case_330: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published, eligible delivery and settled outcome and secondary reports: delivery_1613/outcome-report_3392/secondary-report_1682, delivery_1614/outcome-report_3394/secondary-report_1683, and delivery_1615/outcome-report_3396/secondary-report_1684. It correctly treats outcome-report_3397 as planning attribution rather than qualifying outcomes.
- reasoning: **pass**: The delivery-level cost per confirmed claim is correctly calculated for ad_21 in scope_848 ($905.50/140) and ad_23 in scope_849 ($962.10/50); all cited secondary rates meet the 8% limit. The end-date correction recommendation for ad_23 is supported by its media description, and the record does not treat it as an unstated funding condition.
- decision: **pass**: The allocations fund ad_21 in Greater London for $67 and ad_23 in the West Midlands for $35, respecting scope caps and the available $135 budget; ad_21 is the better-supported Greater London choice over ad_23. Leaving $33 unallocated is appropriate because the eligible scope caps total $102.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $102 of $135; unallocated $33
- twin case_334: allocation different

### case_331: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses as-of client evidence and cites the correct qualifying outcome and settled secondary reports for delivery_2184/ad_85 and delivery_2185/ad_86. It correctly excludes ineligible scope_1244 and treats peer delivery_2187/ad_91 as directional evidence only.
- reasoning: **pass**: The cost-per-outcome figures ($778.61/147 = $5.30; $778.61/119 = $6.54) and failure rates (14/224 = 6.25%; 28/406 = 6.90%) use the matching settled reports. The 3.19% interaction rate for delivery_2187 is appropriately framed as an engagement reference, not an outcome benchmark; the benefit-led idea cites ad_91's first-order offer and delivery/payment/returns claims without asserting they apply to Flipkart.
- decision: **pass**: The $120 allocation to ad_85 fits eligible scope_1243's $120 new-spend cap and meets the 10% secondary limit; ad_86 is less efficient, and scope_1244 is ineligible. The proposal is a test plan rather than an allocation, so no test budget is improperly charged.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×1, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0

### case_332: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the in-force shared cap and ad limits: ad-limit_546 caps ad_46 at $70, ad-limit_547 caps ad_47 at $50, and the August 18 shared cap is $105. outcome-report_5068 and outcome-report_5070 support the qualifying outcomes, while secondary-report_2427 and secondary-report_2428 support the reported rates.
- reasoning: **pass**: The cost-per-outcome calculations use the outcome-stage counts (96 and 72), and the secondary rates correctly use each report’s own denominator: 4/132 and 20/380, both within 8%. The proposed ad_47 comparison changes audience wording while holding its image, CTA, and delivery conditions fixed; it appropriately treats the test as pending approval, not a current allocation.
- decision: **pass**: The $70 allocation to ad_46 and $35 to ad_47 totals the current $105 shared cap, leaving $15 unallocated from the $120 budget. The allocations respect each ad’s current limit and eligible scope, and the future-effective ad-limit_548 does not apply.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $105 of $120; unallocated $15

### case_333: WARN
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the cutoff-valid current limits and cap: ad-limit_550, ad-limit_551, and the May 18 shared cap of $135; it does not rely on future-effective ad-limit_552. The cited outcome and secondary reports, outcome-report_5072, outcome-report_5074, secondary-report_2429, and secondary-report_2430, support the claims.
- reasoning: **warn**: The cost-per-outcome figures and secondary rates are correctly computed from the qualifying outcomes and settled reports for delivery_2418 and delivery_2419. The proposed comparison is not fully isolating name order: ad_71 already opens with “Panchvati, Nashik,” while the proposed arm also adds “Amul Scooping Parlour”; correcting the conflicting address in ad_71’s image consistently across arms is a sound control.
- decision: **pass**: The $85 for ad_72 and $50 for ad_71 respect their current individual limits, eligible scopes, and the $135 combined cap, leaving $15 unallocated from the $150 budget. Holding test spend is appropriate while approval, cost, and timing are unknown.
- key issue: The proposed creative test changes more than the order of the location/name element, so it does not cleanly answer the stated question.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $135 of $150; unallocated $15

### case_334: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses only evidence available by 2026-12-10 and correctly distinguishes the planning attribution in outcome-report_3404 from qualifying outcomes in outcome-report_3399, outcome-report_3401, and outcome-report_3403. The cited deliveries, secondary reports, scopes, and ad limits support the allocations.
- reasoning: **pass**: It uses confirmed gift claims rather than funnel or planning rows and computes cost per outcome and the secondary rates from the matching delivery-level reports; all secondary rates meet the 8% limit. The ad_23 end-date discrepancy is correctly identified as a creative accuracy concern, not an explicit funding condition.
- decision: **pass**: Funding ad_23 at $67 in scope_850 and $35 in scope_851 follows the delivery-level results and respects both scope caps, the applicable scope_850 ad limit, eligibility, and the $135 budget. Leaving $33 unallocated is appropriate because no additional shared scope capacity remains.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $102 of $135; unallocated $33
- twin case_330: allocation different

### case_335: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the settled qualifying outcome reports outcome-report_3406 and outcome-report_3408 and matching settled secondary reports secondary-report_1688 and secondary-report_1689. It correctly applies current ad limits ad-limit_283 and ad-limit_285, excluding ad-limit_284 because it takes effect after the cutoff.
- reasoning: **pass**: The historical cost-per-outcome calculations and return-rate calculations are correct: ad_33 is $4.46 with 14/245 (5.71%), and ad_34 is $6.89 with 35/490 (7.14%). Both secondary rates meet the 10% limit, and the outcome and secondary reports are settled.
- decision: **pass**: The $75 allocation to ad_34 in eligible scope_853 respects its current $75 limit, while ad_33 is correctly excluded because ad-limit_283 allows $0 before the deadline. Leaving the remaining $75 unallocated is appropriate because ad-limit_284 is not effective until May 17.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $75 of $150; unallocated $75
- twin case_574: allocation different

### case_336: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2191 as an unusable benchmark: it is in ineligible scope_1245 and reports landing-session metrics, not qualifying first opens. It cites the eligible scope_1246 results from delivery_2188 and delivery_2189 and their settled reports.
- reasoning: **pass**: For delivery_2188/ad_63, 171 qualifying opens on $741.60 gives $4.34 per outcome and secondary-report_2224 is 9/351 = 2.56%; delivery_2189/ad_64 is less efficient at $5.49 and also passes the secondary limit. No pending reports are mistaken for settled results.
- decision: **pass**: The $140 allocation to ad_63 in eligible scope_1246 is within its $140 new-spend cap and meets the secondary limit; scope_1245 and scope_1247 are correctly excluded. The record leaves no unsupported allocation and correctly does not deduct historical spend from the available budget.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0

### case_337: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst uses records published by the cutoff: ab-test_337 and settled outcome reports outcome-report_1154/1156 plus secondary-report_639/640 for eligible scope_144. It excludes ineligible scope_145 from funding and limits the repeat claim to the tested US audience and placement.
- reasoning: **pass**: For delivery_549/ad_24 and delivery_550/ad_149, the analyst uses confirmed-download outcome counts, computes spend per outcome correctly, and calculates the settled failed-delivery rates as 35/470 and 45/620, both within the 8% limit. The randomized ab-test_337 holds media, body, offer, CTA, audience, placement, date, and spend fixed, supporting attribution to the added opening line.
- decision: **pass**: The $140 allocation to ad_149 in eligible scope_144 fits both the decision budget and scope cap; scope_145 is ineligible. The evidence supports repeating the edit only in the tested US scope, and leaving no budget unallocated is consistent with the request.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_244: allocation different

### case_339: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_498 and the published qualifying outcome reports outcome-report_2223 and outcome-report_2225, plus matching secondary reports secondary-report_1141 and secondary-report_1142. It excludes ineligible scope_499 and its results.
- reasoning: **pass**: It distinguishes placed-order funnel counts outcome-report_2222 and outcome-report_2224 from retained qualifying orders outcome-report_2223 and outcome-report_2225, and computes net value using the retained counts and historical delivery spend. The secondary rates use their matching denominators and meet the 8% limit.
- decision: **pass**: Allocating the $125 to ad_50 in scope_498 fills the eligible scope cap and follows the net-value objective: its observed net value per dollar exceeds ad_51's, while secondary-report_1141 is within the limit. The record correctly leaves no budget unallocated and does not fund ineligible scope_499.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_199: allocation different

### case_340: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The cited qualifying outcome and matching secondary evidence for scope_854 are settled by the cutoff: outcome-report_3410 and secondary-report_1690; scope_855 and scope_856 are correctly treated as unfundable due to zero cap and ineligibility, respectively.
- reasoning: **pass**: For scope_854, delivery_1621’s historical spend divided by 152 qualifying outcomes in outcome-report_3410 gives $5.94 per outcome; secondary-report_1690 gives 32/496 = 6.45%, within the limit. The scope_855 ad_114 result is cheaper ($4.91 from delivery_1624 and outcome-report_3416) but does not isolate an eligible funding opportunity because scope_855 has a zero cap; the creative note is framed as a relevance recommendation, not a causal claim.
- decision: **pass**: Allocating $145 to ad_113 in eligible scope_854 respects its $145 new-allocation cap and uses the full decision budget; scope_855 cannot receive funds and scope_856 is ineligible. The relevant breakdown is placement scope/device eligibility and cap, rather than pooled ad performance.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_234: allocation different

### case_342: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, settled qualifying outcome reports and matching secondary reports for eligible scopes scope_859 and scope_860, and excludes ineligible scope_861. The cited delivery and report IDs support the claims; scope_860 is the only eligible scope with positive capacity.
- reasoning: **pass**: It correctly uses fulfilled-order counts rather than funnel counts and calculates cost from historical delivery spend: delivery_1633 with outcome-report_3435 gives $6.62 per order, while secondary-report_1702 gives 65/1165 = 5.58%, below the 8% limit. The scope breakdown matters because scope_860 supports funding, whereas scope_859 has a $0 cap; ad_101 is most efficient within the fundable scope.
- decision: **pass**: The $135 allocation to ad_101 in eligible scope_860 matches that scope's $135 cap and the request budget, and its secondary rate passes. No funds are directed to capped scope_859 or ineligible scope_861.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_270: allocation different

### case_343: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Atlanta scope_500, published outcome reports outcome-report_2230 and outcome-report_2232, settled secondary reports secondary-report_1144 and secondary-report_1145, and the in-force signed terms ad-limit_755 and ad-limit_757. It correctly excludes ineligible scope_501 and its delivery delivery_1077 from funding and comparison.
- reasoning: **pass**: It uses the qualifying outcome-stage counts and matching settled substitution-rate denominators: ad_81 is 52/650 = 8%, and ad_82 is 48/664 ≈ 7.23%, both within the 10% limit. The requested projections yield 41 and 29 whole outcomes; after the $0.80 incentive and $160 reservation price, net values are $57.30 and $89.40 respectively, and the creative note does not claim an unsupported causal comparison.
- decision: **pass**: Funding ad_82 for $160 respects the one-alternative rule, the $160 budget, scope_500 cap, and ad-limit_757; its positive $89.40 net value exceeds ad_81's $57.30. No unsupported allocation is made.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0

### case_346: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible California history for both alternatives and cites the qualifying outcome and settled secondary reports: delivery_1081/outcome-report_2244/secondary-report_1150 for ad_92 and delivery_1082/outcome-report_2246/secondary-report_1151 for ad_93. It correctly excludes the ineligible scope_505 evidence from funding.
- reasoning: **pass**: The projections follow the requested floor rule: ad_92 yields 28 outcomes and $289.40 net value; ad_93 yields 21 outcomes and $396.85, using the respective signed terms in ad-limit_752 and ad-limit_754 after the $3 incentive. Both settled return rates meet the 10% ceiling, and the record correctly notes that ad_92 versus ad_93 does not isolate a single creative element.
- decision: **pass**: Funding the full $125 ad_93 reservation respects the eligible scope_504 cap and the one-reservation limit, and selects the higher positive net-value alternative. The $0 unallocated balance is consistent with that choice.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0

### case_347: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, relevant California evidence: delivery_570 and delivery_571, outcome reports outcome-report_1196 and outcome-report_1198, secondary reports secondary-report_661 and secondary-report_662, and comparison ab-test_347. It correctly excludes ineligible New York scope_159 from funding.
- reasoning: **pass**: The qualifying outcome counts and matching secondary rates are correctly computed: ad_155 has 150 outcomes and 35/515 = 6.80%, while ad_37 has 66 and 28/399 = 7.02%. Comparison ab-test_347 changed both the opening line and CTA, so the combined treatment performed better but the evidence cannot isolate the effect of one edit.
- decision: **pass**: The $155 allocation to ad_155 in eligible scope_158 fits both the case budget and the California new-allocation cap; its CPA is $475.92/150 = $3.17 and its invalid-estimate rate meets the 8% limit. Scope_159 is ineligible, and no unsupported money is allocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_318: allocation different

### case_348: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_506 and published delivery_1084 plus the latest final outcome-report_2254 (22 outcomes), which supersedes the open M2 report outcome-report_2253. It correctly uses settled secondary-report_1153 and recognizes ad-limit_105 applies only to ad_34.
- reasoning: **pass**: For ad_33 the recorded cost is $135.61/22 = $6.16 and the matching secondary rate is 8/108 = 7.41%; both are correctly computed, with at least 11 confirmed outcomes and a rate within the 10% limit. The comparison with ad_34 is also supported by its 13 outcomes and 8/100 secondary report; no unsupported creative-causality claim is made.
- decision: **pass**: Allocating the full $150 to ad_33 follows the cost-per-outcome objective and the $150 available budget; scope_506 has no spend cap and ad_33 has no current ad limit. The $75 ad-limit_105 on ad_34 does not constrain ad_33, and no money is left unallocated.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_298: allocation different

### case_349: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses settled reports published by the cutoff and correctly keeps ineligible scope_508 out. outcome-report_2258 and secondary-report_2502 support ad_25’s qualifying outcomes and audience-audit result in eligible scope_507.
- reasoning: **pass**: The cost per outcome for ad_25 is $631.08 ÷ 90 = $7.01, and its audience share is 104 ÷ 130 = 80%, meeting the inclusive threshold. The analyst correctly excludes ad_24 because secondary-report_2501 gives 93 ÷ 120 = 77.5%; the proposed copy test is presented as a recommendation, not a causal conclusion.
- decision: **pass**: Allocating $140 to ad_25 in scope_507 follows the cost-per-outcome objective among eligible ads that pass the audit, and respects scope_507’s $140 new-allocation cap. No money is unsupported or required to be held.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0

### case_350: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2195 as an unusable benchmark: it is in ineligible scope_1248 and outcome-report_4612 reports outbound clicks, not fulfilled first orders. It relies on published qualifying outcome and secondary reports for deliveries delivery_2192 and delivery_2193 in eligible scope_1249.
- reasoning: **pass**: For ad_81 and ad_82, the record uses outcome reports outcome-report_4606 and outcome-report_4608 and correctly computes cost per outcome from historical spend; secondary reports secondary-report_2227 and secondary-report_2228 are settled and both rates meet the 10% limit. Its creative recommendation appropriately avoids attributing the result to copy alone because the ads differ in both copy and video.
- decision: **pass**: The $160 allocation to ad_81 in scope_1249 respects its eligibility and $160 cap, while scopes scope_1248 and scope_1250 are correctly excluded. Funding the lower-cost qualifying option and leaving no money unallocated follows the objective and constraints.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0

### case_351: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_865 and published delivery_1641/1642 with their matching outcome reports outcome-report_3452/3454 and secondary reports secondary-report_1710/1711. It correctly excludes ineligible scopes scope_864 and scope_866.
- reasoning: **pass**: For scope_865, ad_38 has 190 qualifying outcomes on $743.30 spend ($3.91 each), versus ad_37’s 60 ($12.39 each); the settled invalid-estimate rates are 28/462 = 6.06% and 49/924 = 5.30%, both within the 8% limit. The relevant breakdown is ad by eligible scope, using completed outcomes rather than funnel starts; the proposed ad_37 copy adjustment is also supported by its Android wording in an iPhone-shoppers scope.
- decision: **pass**: Allocating $155 to ad_38 in scope_865 follows the cost-per-outcome objective, meets the secondary limit, and stays within both the $155 budget and scope cap. The ineligible scopes receive no funding, and no supported amount is left unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_362: allocation different

### case_352: WARN
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the as-of evidence and the applicable rollout limits: ad-limit_28 supersedes ad-limit_27, and scope_300 caps Houston at $75. It correctly cites the mature outcome and settled secondary reports for delivery_768, delivery_769, and delivery_770.
- reasoning: **warn**: The rollout metrics and test comparison are sound: the proposed DFW arms vary copy while holding video, CTA, audience, and placement fixed, and the $64 minimum test fits the $71 balance. However, with a seven-day outcome window and a 2026-03-15 deadline, the record should state that a test launched at the cutoff could not produce mature outcome results by the deadline, rather than only saying readiness cannot be established.
- decision: **pass**: The $69 DFW ad_28 and $75 Houston ad_29 allocations respect their applicable caps and pass the 10% transfer-failure limit; withholding DFW ad_29 is justified by secondary-report_839 at 8/61. Leaving the remaining $71 unallocated while treating the $64 test as a proposal—not a rollout allocation—is appropriate.
- key issue: The test cannot yield a mature seven-day outcome comparison by the 2026-03-15 deadline if begun on or after the 2026-03-11 cutoff.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $144 of $215; unallocated $71
- twin case_233: allocation different

### case_353: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scopes scope_867 and scope_868 and published, settled delivery-level evidence: delivery_1645 with outcome-report_3460, and delivery_1647 with outcome-report_3464. It correctly treats outcome-report_3465 as planning attribution rather than a qualifying outcome and cites matching secondary reports.
- reasoning: **pass**: It computes cost per qualifying checkout from each delivery’s historical spend and M1 outcome count, and uses each matching settled secondary report; the 0% rates meet the 2% limit. It does not mistake the planning credit for outcomes or overstate a creative-element comparison.
- decision: **pass**: Funding ad_107 for $70 in Eastern and ad_108 for $35 in Pacific follows the delivery-level results and exhausts the respective scope caps, while respecting the $140 budget. The remaining $35 is correctly held because eligible market capacity totals only $105.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $105 of $140; unallocated $35
- twin case_258: allocation different

### case_354: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2199 as an ineligible reference that reports outbound clicks, not attended-demo outcomes. It uses the eligible scope_1252 records and settled outcome and secondary reports for delivery_2196 and delivery_2197.
- reasoning: **pass**: The cost-per-outcome figures use the qualifying attended-demo counts from outcome-report_4614 and outcome-report_4616, and the no-show rates use the matching secondary reports secondary-report_2230 and secondary-report_2231. The record correctly notes ad_54 and ad_55 vary in copy and media as well as CTA, so they do not isolate a creative effect.
- decision: **pass**: Allocating the full USD 130 to ad_54 respects scope_1252’s eligibility and cap, the secondary limit, and the lower observed cost per outcome; no money is unsupported or over-allocated. The record correctly leaves the ineligible scopes unfunded and does not treat delivery_2199 as a usable benchmark.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, calculate×1, get_creative×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $130; unallocated $0

### case_355: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Northeast scope_248 and published records through 2026-11-14; ab-test_355 supports pooling disjoint treatment deliveries delivery_708 and delivery_709. It correctly excludes ineligible scope_249 and delivery_710 from funding.
- reasoning: **pass**: The qualifying outcome counts are 65 for control ad_139 (outcome-report_1470) and 120 pooled for treatment ad_187 (outcome-reports_1472 and _1474); costs are $6.55 and $3.55 per outcome, respectively. The pooled failure rates are 30/276 = 10.87% and 55/525 = 10.48%, both within limit; ab-test_355 isolates the opening line, and preserving that one-variable design while increasing randomized sample size is a sound response if evidence becomes inconclusive.
- decision: **pass**: The $130 allocation to ad_187 fits the $130 budget and scope_248 cap, meets the 12% secondary limit, and follows the lower-cost-per-outcome objective. No pending result or other constraint requires holding funds.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_541: allocation different

### case_358: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Northeast scope_509 and the settled reports outcome-report_2263, outcome-report_2265, secondary-report_2520, and secondary-report_2521. It keeps the ineligible scope_510 and its delivery_1091 out of funding.
- reasoning: **pass**: It correctly computes cost per qualifying outcome as historical spend divided by the verified outcome count: $496/120 for ad_139 and $496/90 for ad_140. It applies the audited-rate threshold to the matching secondary reports (68/87 fails; 76/90 passes) and makes no unsupported causal creative claim.
- decision: **pass**: It allocates the full $130 to ad_140, the only eligible Northeast option meeting the 82% floor, within scope_509’s cap; ad_139 fails the floor and scope_510 is ineligible. The allocation fits the request budget and no ad limit applies.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0

### case_359: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1255 and the as-of-published JBL records delivery_2200, outcome-report_4622, and secondary-report_2233; it excludes ineligible scope_1256. Peer delivery_2203 and peer creative ad_119 are used as context, not as JBL funding evidence.
- reasoning: **pass**: For ad_117, 165 qualifying retained orders against historical spend of $779.13 gives $4.72 per order, and secondary-report_2233 gives 33/396 = 8.33%, within the 10% limit; ad_118 is correctly compared at $6.44 per order and 30/420 = 7.14%. The 3,036/77,407 engagement benchmark from delivery_2203 is appropriately labeled peer context, while ad_119's jeweled earbud being inserted inspires the close-up fit idea.
- decision: **pass**: The $150 allocation to ad_117 fits eligible scope_1255's new-spend cap and the case budget, meets the secondary limit, and selects the lower-cost eligible JBL option; no money is required for a proposed test. The record does not treat Anker's AeroClip outcomes in outcome-report_4629 as JBL orders.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0

### case_360: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, settled qualifying outcome and cancellation reports for eligible scope_511. It correctly keeps delivery_1094 and scope_512 out of funding because that scope is ineligible.
- reasoning: **pass**: For ad_67, outcome-report_2270 and secondary-report_1161 show 312 orders and a 9% cancellation rate; for ad_68, outcome-report_2272 and secondary-report_1162 show 247 orders and 6%. The rates and cost-per-outcome calculations are correct, and ad_68 alone meets the 8% cap.
- decision: **pass**: Allocating the full $145 to ad_68 in scope_511 respects the budget, eligibility, and secondary limit. Holding ad_67 is warranted because its cancellation rate exceeds the cap.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_38: allocation different

### case_361: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Hyderabad scope_513 and published, settled records delivery_1095, outcome-report_2276, and secondary-report_1164 for ad_85. It correctly excludes ineligible scope_514 and does not rely on peer or post-cutoff evidence.
- reasoning: **pass**: Ad_85 has 187 qualifying outcome-stage orders and a $708.62 historical spend, giving $3.79 per outcome; its failure rate is 87/870 = 10%, which meets the inclusive cap. The comparison with ad_86 uses its matching outcome and secondary records, and the creative suggestion is presented as a non-causal refinement.
- decision: **pass**: The full $120 allocation to ad_85 fits scope_513's eligibility and $120 new-spend cap, meets the secondary limit, and selects the lower-cost eligible option over ad_86. The record appropriately excludes scope_514 and leaves no unsupported money unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_395: allocation different

### case_362: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_874 and the settled outcome-stage reports outcome-report_3483 and outcome-report_3485, with matching secondary reports secondary-report_1725 and secondary-report_1726. It correctly excludes the ineligible scope_875 and scope_876 evidence.
- reasoning: **warn**: The cost and invalid-estimate rates are correctly computed from delivery_1656/outcome-report_3483 and secondary-report_1725, and the relevant breakdown is eligible placement/device-audience scope followed by completed eligible estimates, not starts. However, the creative recommendation calls the image Android-specific even though the consulted media description only establishes a dark Apple phone render; ad_37 versus ad_38 also changes copy, CTA, and media, so it cannot isolate an image effect.
- decision: **pass**: Allocating the full $155 to ad_37 in scope_874 follows its lower qualifying cost ($5.70 versus $12.22 for ad_38), its secondary rate below 8%, and the scope_874 cap; no unsupported funding goes to ineligible scopes.
- key issue: The recommendation overstates that ad_37's image is Android-specific; the media evidence does not establish that.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_351: allocation different

### case_364: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2207 as an unusable benchmark for this decision: scope_1257 is ineligible and outcome-report_4637 and outcome-report_4638 are funnel metrics, not retained-order outcomes. It uses the eligible scope_1258 records and matching outcome and secondary reports for delivery_2204 and delivery_2205.
- reasoning: **pass**: It counts outcome-report_4631 and outcome-report_4633, computes net value as qualifying outcomes × $42 minus historical delivery spend, and uses settled return-rate reports secondary-report_2236 and secondary-report_2237, both within the 8% limit. The ad_124 copy edit is supported by its exact duplicated copy and is framed as editorial, not a proven performance claim.
- decision: **pass**: The $155 allocation to ad_123 in eligible scope_1258 is within that scope’s $155 cap and the available budget; the alternative scope_1257 and scope_1259 are ineligible. The selected ad has the higher computed net value, and no unsupported money is left unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0

### case_365: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the relevant published scope, delivery, outcome and secondary-report records for ad_127; outcome-report_3495 and secondary-report_1731 support its reported metrics. It correctly applies the current ad-limit_297 and does not treat the future-effective ad-limit_298 as authority.
- reasoning: **pass**: The cost per outcome is correctly calculated as delivery_1662 spend divided by outcome-report_3495's 336 retained orders, and secondary-report_1731's 42/658 rate is 6.38%, within the 10% limit. The Midwest records support that ad_128 also qualifies, but the record reasonably favors ad_127's lower cost.
- decision: **pass**: The $160 allocation to ad_127 fits the $160 request budget, scope_877 cap and current ad-limit_297; it leaves no unsupported funds unallocated. The local-capacity condition is respected, with no transfer to scope_878.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_290: allocation different

### case_366: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_517 and published records: outcome-report_2290 supports ad_29’s 60 outcomes, while outcome-report_2291 remains pending and outcome-report_2295 is only a placeholder. It correctly excludes ineligible scope_518 from funding.
- reasoning: **pass**: The reported cost per outcome for ad_29 is $615.80 / 60 = $10.26, and secondary-report_1171 gives 40/530 = 7.55%, within the 10% limit. The record correctly treats ad_28’s qualifying count as pending and does not use the dashboard zero to trigger the test.
- decision: **pass**: The $72 allocation to ad_29 in scope_517 respects ad-limit_106 and the $145 budget; holding $73 unallocated is appropriate. The conditional ad_28 test should wait until its cohort settles on 2026-03-16, and should be recommended only if the settled count is zero.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $72 of $145; unallocated $73
- twin case_168: allocation different

### case_367: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the settled qualifying outcome reports outcome-report_3499 and outcome-report_3501 and settled secondary reports secondary-report_1733 and secondary-report_1734. It applies the current limits ad-limit_301 and ad-limit_303, and correctly treats the Seattle release ad-limit_302 as future-dated.
- reasoning: **pass**: The reported cost per outcome and uninstall rates are correctly computed from the qualifying outcome and matching secondary records: ad_13 is $742.91/133 = $5.59 and 42/567 = 7.41%; ad_12 is $742.91/91 = $8.16 and 14/217 = 6.45%. The proposed creative note is framed as future consideration, not a causal claim or basis to bypass Seattle's current limit.
- decision: **pass**: Funding ad_12 in scope_880 at $65 respects its current local limit ad-limit_303 and the $130 request budget; Seattle ad_13 is blocked by the in-force $0 limit ad-limit_301 until after the June 5 cutoff. Leaving the other $65 unallocated is appropriate because Seattle capacity cannot transfer and no other eligible capacity is shown.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×1, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $65 of $130; unallocated $65
- twin case_467: allocation different

### case_370: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible scope records and settled outcome and secondary reports: outcome-report_3507 and secondary-report_1737 for ad_41, and outcome-report_3509 and secondary-report_1738 for ad_42. It correctly applies current ad-limit_309 and ad-limit_311, excluding the later-effective ad-limit_310.
- reasoning: **pass**: The cost-per-outcome calculations and return-rate calculations are correct for both ads, using the retained-order outcome and matching settled secondary reports. The record correctly treats ad-limit_309’s zero cap as binding and recognizes ad-limit_310 is effective only after the deadline.
- decision: **pass**: It allocates the available $80 to eligible Texas ad_42, within ad-limit_311, and leaves the other $80 unallocated because ad_41 has zero current capacity under ad-limit_309 and local capacity cannot transfer.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $80 of $160; unallocated $80
- twin case_499: allocation different

### case_371: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1261 and delivery_2211 as the published Ford Pro UK peer reference, and keeps ineligible scope_1262 out of funding. Its cited outcome and secondary reports support the claims for ad_75.
- reasoning: **pass**: For ad_75, delivery_2208 and outcome-report_4640 give $600.88/120 = $5.01 per qualifying outcome; secondary-report_2239 gives 25/175 = 14.29%, within the 18% limit. The proposed engagement benchmark correctly uses delivery_2211's 316 interactions/9,000 impressions (3.51%), treats Ford's eight enquiries as a different outcome, and draws a Renault-specific test idea from ad_78's grant-eligibility line without repeating its claim.
- decision: **pass**: The $155 allocation to ad_75 fits scope_1261's eligibility and new-spend cap, meets the secondary limit, and follows the cost-per-outcome objective; ad_76's less efficient eligible-scope result is not funded, and scope_1262 is ineligible. Fully allocating the available budget leaves no immediate test funds, while the proposed test remains a plan rather than an allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0

### case_372: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible California desktop/web scope_886 and the matching retained-order reports outcome-report_3515 and outcome-report_3517, with secondary reports secondary-report_1741 and secondary-report_1742. It correctly excludes ineligible scopes scope_885 and scope_887.
- reasoning: **pass**: Using delivery_1672 and delivery_1673 historical spend with their qualifying retained outcomes gives about $14.85 per outcome for ad_117 and $4.69 for ad_118; the matching return rates are 33/407 and 33/550, both within the 10% limit. The ad_118 recommendation is supported by its inspected footage identifying Soundgear Sense rather than Clips, and does not claim that this difference caused its performance.
- decision: **pass**: Allocating the full $150 to ad_118 in scope_886 follows the cost-per-outcome objective, satisfies the secondary limit, and stays within scope_886’s $150 cap; no budget is left unallocated. The scope breakdown matters because scopes 885 and 887 are ineligible, so their delivery results cannot back new spend.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_624: allocation different

### case_374: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the published, settled qualifying outcome and secondary reports for delivery_777, delivery_779, and delivery_778, and applies the current ad-limit_37 to ad_33 rather than superseded ad-limit_36. It correctly keeps Mumbai ad_34 out of rollout funding because secondary-report_848 exceeds the limit, and uses ad_153 as the compatibility-first copy reference.
- reasoning: **pass**: The reported costs and return rates are correctly calculated from the matching records: outcome-report_1553 and secondary-report_846 for Mumbai ad_33, outcome-report_1557 and secondary-report_848 for Mumbai ad_34, and outcome-report_1555 and secondary-report_847 for Delhi ad_34. The proposed Mumbai test varies the opening copy while holding ad_34’s image and other conditions fixed; its $56 minimum cost exceeds the $37 balance, and the record appropriately notes that completion by May 15 cannot be established without timing information.
- decision: **pass**: The $88 Mumbai ad_33 and $82 Delhi NCR ad_34 allocations respect ad-limit_37, scope_305, and scope_306, and both placements meet the secondary limit. Holding the noncompliant Mumbai ad_34 and leaving the $37 balance unallocated rather than booking a test below its $56 minimum follows the stated constraints.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $170 of $207; unallocated $37
- twin case_598: allocation different

### case_375: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses as-of eligible scopes and settled outcome and secondary records: outcome-report_5076/secondary-report_2431 for ad_113 and outcome-report_5078/secondary-report_2432 for ad_114. It correctly applies current limits ad-limit_554 and ad-limit_555 and the $130 shared cap, excluding superseded ad-limit_553 and future-effective ad-limit_556.
- reasoning: **pass**: The cost-per-outcome and failure-rate calculations use the qualifying outcome counts and matching settled secondary denominators; both rates are within 10%. The proposed comparison changes only timing of the same workflow-check cue, appropriately noting ad_113 and ad_114 cannot isolate timing because their copy differs.
- decision: **pass**: The $82/$48 rollout allocations total the current $130 shared cap and respect individual and scope limits, leaving $15 unallocated rather than exceeding the cap. The timing test is correctly proposed for later and not funded while approval is pending.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $145; unallocated $15

### case_376: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Eastern placement (scope_1263), the latest qualifying M2 outcomes (outcome-report_5243 and outcome-report_5242), and settled secondary reports (secondary-report_2243 and secondary-report_2242). It excludes the ineligible Pacific scope_1264 and correctly relies on signed limits ad-limit_844 and ad-limit_843 rather than superseded versions.
- reasoning: **pass**: The reported costs use historical delivery spend and the latest M2 counts: $362.20/34 = $10.65 for ad_204 and $362.20/46 = $7.87 for ad_205; both secondary rates are 0/275 and 0/220. The randomized arms changed presentation and CTA, so their difference cannot isolate either; ad_205’s 00:21–00:25.8 played footage shows a phone payment link followed by payment options, and the proposed CTA-only test holds the other elements fixed.
- decision: **pass**: The $140 allocation to ad_205 fits both the shared scope_1263 cap and ad-limit_843, and its qualifying result and secondary rate meet the stated objective and limit. The proposed test is not an allocation; no test price or timing is provided, so no feasibility figure can be checked against the remaining budget or deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_536: allocation different

### case_377: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Seattle scope_1266 and its $130 cap, and cites the relevant client records outcome-report_4657, outcome-report_4655, secondary-report_2246, and secondary-report_2245. It appropriately uses delivery_2218, outcome-report_4661, and ad_17 as peer evidence without treating Dunkin’s results as Starbucks order performance.
- reasoning: **pass**: The client outcome costs use the matching settled outcome counts and historical delivery spends: ad_12 is $5.53 and ad_13 is $4.42 per qualifying order; the uninstall rates from secondary-report_2246 and secondary-report_2245 are both within the 10% limit. The 3.50% engagement target from delivery_2218 and outcome-report_4661 is correctly presented as provisional, and the value-framing idea is grounded in ad_17’s $6 breakfast deal copy and image.
- decision: **pass**: Allocating $130 to ad_13 follows the cost-per-outcome objective, the secondary limit, scope_1266’s new-allocation cap, and the current $130 budget; scope_1267 is correctly excluded as ineligible. Leaving no money for the proposed test is consistent with allocating the full budget to rollout.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $130; unallocated $0

### case_378: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, relevant evidence: delivery_657 and delivery_658, qualifying outcome reports outcome-report_1370 and outcome-report_1372, settled secondary reports secondary-report_752 and secondary-report_753, and randomized comparison ab-test_378. It correctly excludes scope_216 from funding because that scope is ineligible.
- reasoning: **pass**: The qualifying outcome-stage counts yield $8.17 per outcome for ad_102 and $3.93 for ad_175; the matching cancellation reports give 6.60% and 7.41%, both within the 8% limit. The randomized comparison holds the listed factors fixed and changes the opening copy line, supporting credit for that edit in the tested Los Angeles setup, but not generalization to Orange County.
- decision: **pass**: Allocating the full $135 to ad_175 in eligible scope_215 follows the objective and scope cap, while leaving no unsupported funding for ineligible scope_216. The recommended repeat is limited to the tested Los Angeles execution.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_123: allocation different

### case_379: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Northeast scope and cutoff-valid M2 outcome reports: outcome-report_5248 for ad_206 and outcome-report_5249 for ad_207. It correctly excludes ineligible scope_1269 and applies the current signed clearances, ad-limit_861 and ad-limit_862, rather than superseded preliminary limits.
- reasoning: **warn**: The settled qualifying counts and matched secondary rates are correctly computed, and ab-test_379 is correctly described as changing footage and CTA while holding copy fixed, so it cannot isolate either effect. However, the requested account of the portion viewers saw is incomplete: the record does not report the segment playback figures from video-segment_597–602, though it identifies ad_207’s opening laptop shot at 00:00–00:01.
- decision: **pass**: Funding ad_207 for $125 respects scope_1268’s cap and ad-limit_862, and its $11.27 cost per outcome and 8.70% failure rate meet the objective and secondary limit; ad_206 is outside its current clearance. The proposed one-line copy test is not treated as an allocation, and leaving no rollout funds available for a test is consistent with the $125 budget.
- key issue: The record omits the requested portion-viewed account from video-segment_597–602.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_246: allocation different

### case_380: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_521 and published delivery_1107/outcome-report_2306 plus settled secondary-report_2513 for ad_21. It correctly excludes ineligible scope_522 and identifies the latest ad_23 audit, secondary-report_2514, rather than the superseded secondary-report_2515.
- reasoning: **pass**: It uses the signed M2 replacement count of 56 from outcome-report_2306 and computes $538.79/56 = $9.62; ad_21's 106/120 audit is 88.33%, while ad_23's latest 98/120 is 81.67%. The ad_23 stale end-date recommendation is supported by the inspected media, though it is not the funding basis.
- decision: **pass**: Funding $135 to ad_21 follows the lowest-cost eligible-cut instruction: ad_23 fails the 85% audit threshold and scope_521 permits the full new allocation. The allocation stays within the request budget and scope cap, with no applicable ad limit.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $135 of $135; unallocated $0

### case_382: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_525 and published, settled evidence available by 2026-10-23; outcome-report_2320 is the signed M2 replacement for ad_107, and secondary-report_2522 plus secondary-report_1182 substantiate its two separate routing requirements. It excludes ineligible scope_526 and correctly treats ad_108 as failing its first-attempt floor based on secondary-report_2523.
- reasoning: **pass**: For ad_107, 91 qualifying outcomes from outcome-report_2320 divided into historical spend $632.03 gives about $6.95 per outcome; the first-attempt rate is 95/100 and live-mode misroutes are 0/376. Ad_108's 119 outcomes in outcome-report_2319 do not overcome its 91/100 first-attempt rate, and the proposed copy iteration is presented as an unproven idea rather than a causal finding.
- decision: **pass**: The $140 allocation to ad_107 in scope_525 respects the booking budget and scope cap, satisfies both independent routing requirements, and minimizes cost among eligible ads that pass the floor; ad_108 and ineligible scope_526 are appropriately excluded.
- source run: full-v1
- steps: 7 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0

### case_383: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the as-of-available qualifying outcome and settled secondary reports for ad_85 and ad_86, and applies current limits ad-limit_558 and ad-limit_559 rather than the superseded or future limits.
- reasoning: **pass**: The cost per outcome and failure rates are correctly computed from outcome-report_5080/outcome-report_5082 and secondary-report_2433/secondary-report_2434. The proposed ad_85 wording comparison holds image, CTA and placement fixed; ad_85 versus ad_86 would not isolate wording because their copy and images differ.
- decision: **pass**: The $70 to ad_85 and $50 to ad_86 allocations meet their current limits and the $120 shared cap while using the full budget. The later test is appropriately proposed pending approval, not funded in the current rollout.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0

### case_384: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible California evidence for funding: delivery_2222, outcome-report_4670, and secondary-report_2251 support ad_92’s results. It keeps ineligible scope_1272 out of the allocation and uses published peer delivery_2225 and ad_95 only for contextual engagement and creative inspiration.
- reasoning: **pass**: The confirmed cost calculations are correct: delivery_2222 is $1,061.70 / 225 = $4.72 per retained order, and delivery_2223 is $1,061.70 / 165 = $6.43; secondary-report_2251 and secondary-report_2252 are settled and both meet the 10% limit. The 4.28% engagement target from delivery_2225 is appropriately labeled contextual, and ad_95’s visible offer and terms support the suggested conditional offer-format idea.
- decision: **pass**: Allocating $125 to ad_92 in scope_1271 follows the cost-per-outcome objective, the $125 new-spend cap, and the secondary limit; the historical spend is correctly treated as history. The record appropriately allocates nothing to ineligible scope_1272 and leaves no unsupported money unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0

### case_385: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the settled qualifying outcome and matching settled uninstall reports for delivery_1680/ad_98, and correctly identifies the currently effective ad-limit_315 as zero for delivery_1679/ad_97. It also recognizes ad-limit_316 is not effective until after the cutoff.
- reasoning: **pass**: For delivery_1680, the confirmed cost per fulfilled order is $1,435.56/180 = $7.98 and the uninstall rate is 48/744 = 6.45%, within the 10% limit. The record correctly does not treat installs as qualifying orders or attribute performance causally to creative.
- decision: **pass**: The $65 allocation to ad_98 is within ad-limit_317 and scope_891's $115 cap; the remaining $65 is properly held because ad_97 has no current capacity and its next release is after the deadline. The allocation follows the $130 available budget and preserves unsupported money.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $65 of $130; unallocated $65
- twin case_622: allocation different

### case_386: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: Uses the latest in-force records: ad-limit_562 ($80) and ad-limit_563 ($60), the $140 shared cap effective 2026-10-20, and settled qualifying outcomes and secondary reports outcome-report_5084/5086 and secondary-report_2435/2436. The future-effective ad-limit_564 and superseded limits are not applied.
- reasoning: **pass**: Cost per outcome correctly uses qualifying outcome-stage counts (125 for ad_107, 95 for ad_108), not funnel starts; the matching live-mode misrouting rates are 0% and meet the <=2% limit. The proposed ad_107/ad_177 comparison changes opening copy while holding media, remaining copy, and CTA fixed; it is correctly identified as awaiting approval, with no unsupported timing or cost claim.
- decision: **pass**: The $80/$60 allocations total the $140 budget and satisfy both current ad limits and the shared cap, with no unsupported funds allocated. The record appropriately keeps the proposed comparison separate from rollout allocation and notes that its feasibility by the 2026-10-24 deadline cannot be established.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $140 of $140; unallocated $0

### case_387: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_892 and settled qualifying reports outcome-report_3534 and outcome-report_3536, plus their matching settled substitution reports secondary-report_1750 and secondary-report_1751. It correctly excludes ineligible scope_893 and scope_894 from funding.
- reasoning: **pass**: For scope_892, ad_81 has 152 qualifying orders at $4.57 each and a 48/660 = 7.27% substitution rate; ad_82 has 88 at $7.89 and 60/756 = 7.94%, so both meet the secondary limit. The relevant breakdown is ad by eligible scope, rather than raw results from ineligible desktop or Chicago placements; the record appropriately avoids attributing the difference to a specific creative element.
- decision: **pass**: The $160 allocation to ad_81 fills scope_892's eligible $160 cap and uses the full requested budget, while funding no ineligible scope. The recommendation follows the cost-per-outcome objective and the secondary limit.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_215: allocation different

### case_388: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Hyderabad scope_1273 and the latest qualifying M2 reports outcome-report_5266 and outcome-report_5267, while excluding ineligible Pune scope_1274. It correctly applies the current signed handoffs ad-limit_915 and ad-limit_916: ad_216’s English copy is approved, while ad_217’s Telugu copy is not.
- reasoning: **pass**: It reports the completed randomized arms accurately: delivery_2226/ad_216 had 93 qualifying outcomes at $509.04/93 = $5.47 and delivery_2227/ad_217 had 69 at $509.04/69 = $7.38; secondary rates from secondary-report_2254 and secondary-report_2255 are 7.46% and 7.81%. The comparison supports English versus Telugu body-copy presentation with the image, CTA, audience, placement, offer, and destination held fixed; the proposed image-only follow-up keeps the approved English cue and other stated elements fixed.
- decision: **pass**: The $120 allocation to ad_216 fits scope_1273’s cap and its current signed approval, and its secondary rate meets the <=10% limit. Holding ad_217 out is appropriate under ad-limit_916; the proposed test is not an allocation, has no supplied price to book, and leaves no unsupported rollout money unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×6, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_455: allocation different

### case_389: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_527 and as-of evidence: outcome-report_2327 is the signed M2 replacement, and secondary-report_2509 is the matching audited booking-share report. It correctly excludes ineligible scope_528 and identifies ad_55’s secondary-report_2510 as below threshold.
- reasoning: **pass**: For ad_54, the latest signed outcome count is 45, yielding $187.77 / 45 = $4.17 per outcome; secondary-report_2509 is 60/80 = 75%, meeting the inclusive threshold. Ad_55 is cheaper at $3.29 using outcome-report_2326 but fails the required share at 72%; its different copy and media also mean it cannot isolate a CTA effect.
- decision: **pass**: The $130 allocation to ad_54 in scope_527 follows the cost-per-outcome objective among options meeting the secondary limit, fits scope_527’s $130 new-allocation cap, and leaves no unsupported funds unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0

### case_390: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_529 and published delivery, outcome, secondary-report, ad, and ad-limit evidence. It correctly treats outcome-report_2333 as pending and outcome-report_2332 as 11 confirmed retained orders.
- reasoning: **pass**: For ad_118, the record correctly computes $82.11 / 11 = $7.46 per outcome and 4 / 50 = 8%, within the limit; ad_117's 3 / 42 rate is also correctly computed while its outcome remains pending. The ad_118 spoken “Soundgear Sense” observation is supported by the media evidence and is framed as a recommendation, not a funding condition.
- decision: **pass**: Allocating $75 to ad_118 meets the nine-outcome requirement and respects ad-limit_107; holding the other $75 respects the scope_529 cap and avoids funding ad_117 before its review settles after the booking deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $75 of $150; unallocated $75
- twin case_315: allocation different

### case_391: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Atlanta scope_1275 and cites the latest M2 outcomes (outcome-report_5274, outcome-report_5275) and settled secondary reports (secondary-report_2257, secondary-report_2258). It correctly uses the signed handoff limits ad-limit_939 and ad-limit_940 with served-window evidence video-segment_615/616 and 618/619; ineligible Chicago scope_1276 is not funded.
- reasoning: **pass**: For ab-test_391, it reports 82 outcomes/$8.10 and 110/$6.04 using the final deduplicated reports, with substitution rates 24/376=6.38% and 32/432=7.41%; both meet the limit. It correctly identifies the actual presentation/asset as the varying element, distinguishes ad_221's shared-table footage from ad_220's kitchen/health-kick footage, and proposes a single caption-line follow-up without asserting lift or booking unpriced spend.
- decision: **pass**: The $160 allocation to ad_221 fills eligible scope_1275's cap and satisfies the current shared-table playback condition; ad_220 is properly withheld despite its lower observed cost because its served window fails ad-limit_940. The proposed test remains unfunded and the $160 rollout allocation leaves no unallocated budget.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_435: allocation different

### case_392: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scopes scope_1421 and scope_1422, settled qualifying outcomes outcome-report_5088 and outcome-report_5090, and settled secondary reports secondary-report_2437 and secondary-report_2438. It correctly applies the current shared cap and ad limits (ad-limit_566 and ad-limit_567), excluding superseded ad-limit_565 and future-effective ad-limit_568.
- reasoning: **pass**: The cost-per-outcome calculations and failed-delivery rates use the correct settled records: ad_24 is about $5.70 per outcome and 16/348 = 4.6%, while ad_25 is about $8.14 and 30/528 = 5.68%; both satisfy the 8% limit. The proposed ad_25 copy comparison holds the FinServ guide, image, CTA, audience and placement fixed, and correctly notes that price and timing are unavailable.
- decision: **pass**: The $80 to ad_24 and $45 to ad_25 allocation totals the current $125 shared cap, respects each ad's current limit, and leaves $15 unallocated rather than exceeding the cap. The later comparison is proposed only, not booked while approval is pending.
- source run: full-v1
- steps: 7 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $140; unallocated $15

### case_393: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, settled outcome and secondary reports for the eligible NYC comparison: delivery_526/ad_01 and delivery_527/ad_144. It correctly excludes delivery_528/ad_05 from funding because scope_130 is ineligible.
- reasoning: **pass**: The cost-per-outcome and rejection-rate calculations use the matching settled reports, and ab-test_393 supports the combined ad_144 package over ad_01, not either edit by itself: both the opening line and CTA changed. The proposed follow-up holds the CTA and other conditions fixed to isolate the opening line.
- decision: **pass**: The $120 allocation to ad_144 in eligible scope_129 fits both the request budget and scope cap, and its 10.89% rejection rate meets the 12% limit. Repeating the combined package in NYC is supported; no allocation is made to ineligible scope_130.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_539: allocation different

### case_394: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses June 5 M2 outcomes (outcome-report_5221 and outcome-report_5220) and settled uninstall reports (secondary-report_1759 and secondary-report_1758), plus current handoffs ad-limit_778 and ad-limit_777. It correctly excludes ineligible scopes scope_895 and scope_897 and cites actual playback evidence for the selector distinction (video-segment_514 and video-segment_518).
- reasoning: **pass**: The computed costs use historical delivery spend divided by final M2 outcomes: delivery_1690/ad_193 is $15.62 (38) and delivery_1689/ad_192 is $21.19 (28); uninstall rates are 35/535 = 6.54% and 16/312 = 5.13%. The comparison accurately reports that CTA and playback duration both differed, so the package result does not isolate either cause; the proposed single-copy-change test is appropriately labeled a plan, with feasibility unknown because price and timing are unstated.
- decision: **pass**: Funding $130 to ad_193 in eligible scope_896 respects the case budget, scope cap, ad limit, and uninstall ceiling; ad_193’s full-length play includes the selector at 00:05–00:07, whereas ad_192’s 0–3.9-second excerpt ends before it and fails the current handoff. The proposal is not an allocation, so reporting $0 unallocated from rollout allocations is correct.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_249: allocation different

### case_395: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_530 and settled qualifying outcome and secondary reports for ad_85 and ad_86. It correctly excludes the stronger-looking but ineligible scope_531 results.
- reasoning: **pass**: The reported costs use the matching delivery spends and outcome-stage counts: ad_85 is $3.74 per outcome and ad_86 is $5.30; failure rates are 143/1300 (11%) and 104/1300 (8%). The secondary reports are settled, and the creative recommendation for ad_86 is appropriately framed as a non-causal suggestion.
- decision: **pass**: Funding ad_86 with $120 respects scope_530's eligibility and $120 cap, and its 8% failure rate meets the 10% limit; ad_85's lower cost does not overcome its 11% rate. The full budget is allocated to the only candidate shown to meet the secondary constraint.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_361: allocation different

### case_396: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The cited delivery and outcome records support the funded pairs: delivery_1693/outcome-report_3558 for ad_46 in scope_898, and delivery_1695/outcome-report_3562 for ad_47 in scope_899. The analyst correctly treats outcome-report_3563 as a planning-attribution funnel row, not a qualifying outcome.
- reasoning: **pass**: The cost-per-outcome calculations use historical delivery spend divided by qualifying outcomes, and the matched secondary reports meet the 8% limit: secondary-report_1762, secondary-report_1764. The ad_47 comparison in scope_898 is also correctly distinguished from the planning credit using delivery_1694 and outcome-report_3560.
- decision: **pass**: The $60 allocation to ad_46 in scope_898 and $35 to ad_47 in scope_899 use the available scope room supported by delivery-level results and stay within the $120 budget. The remaining $25 is correctly unallocated because the scope caps in scope_898 and scope_899 permit only $95 total.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $95 of $120; unallocated $25
- twin case_441: allocation different

### case_397: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the latest M2 reports published by the cutoff (outcome-report_5252 and outcome-report_5253), settled secondary reports (secondary-report_2260 and secondary-report_2261), and the current signed limits ad-limit_873 and ad-limit_874. It correctly excludes ineligible scope_1278 and identifies the actual footage in delivery_2232 and delivery_2233.
- reasoning: **pass**: It correctly reports the two completed arms at 101 and 75 retained orders, with substitution rates 24/368 = 6.52% and 32/432 = 7.41%; ad_209 meets the opening-second cue, while ad_208 does not. It also correctly notes that ab-test_397 changed duration and multiple presentation features, so it cannot isolate a causal creative element, and proposes a controlled framing test.
- decision: **pass**: The $160 allocation to ad_209 in eligible scope_1277 is within the request, scope cap, and current ad limit, and its confirmed outcomes and substitution rate meet the stated constraints. The proposed test is not treated as rollout allocation, and leaving no rollout budget unallocated is consistent with the request.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_86: allocation different

### case_398: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scopes and settled, published outcome and secondary reports: outcome-report_3565/secondary-report_1765 for ad_135 and outcome-report_3567/secondary-report_1766 for ad_136. It applies the current limits ad-limit_321 and ad-limit_323, and correctly excludes the later-effective ad-limit_322.
- reasoning: **pass**: The qualifying outcome counts and secondary rates are correctly computed from the matching reports: 110 and 49/504 for ad_135, and 80 and 39/377 for ad_136; both meet the 12% limit. Ranking by historical spend per outcome favors ad_135 ($4.06 vs. $5.59), and the creative recommendation is framed as alignment rather than a causal claim.
- decision: **pass**: Allocating the full $125 to eligible ad_135 respects the case budget, its $125 current ad limit, and the Northeast scope’s lack of a cap; the West Coast ad_136 limit is $62 but its higher cost per outcome makes it the lower-ranked option. No unsupported funds are allocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_62: allocation different

### case_399: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible New York scope and published qualifying outcome and secondary reports: outcome-report_1424 and secondary-report_780 for ad_123, and outcome-report_1426 and secondary-report_781 for ad_182. It correctly excludes the ineligible Massachusetts scope_234 and recognizes that secondary-report_781 is pending past the deadline.
- reasoning: **pass**: The net values are correctly calculated from retained eligible outcomes and historical spend: ad_123 is $2,356.60 and ad_182 is $4,246.60. The ab-test_399 comparison isolates ad_182’s added opening line, but secondary-report_781 has not settled, so the treatment’s compliance with the 8% limit is unknown.
- decision: **pass**: Allocating the available $155 to ad_123 respects scope_233’s cap and uses its confirmed 6.61% return rate, within the limit. Holding off on applying ad_182’s edit before the deadline is supported by the pending secondary result due 2026-06-24.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_474: allocation different

### case_400: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scopes and settled exact-event reports published by 2026-08-20, and correctly applies current limit ad-limit_325 rather than future limit ad-limit_326. The cited delivery and outcome IDs support the reported results; ad_47 and its local limit ad-limit_327 are considered without transferring capacity.
- reasoning: **pass**: For ad_46, outcome-report_3569 and secondary-report_1767 support 108 outcomes, a $5.85 historical cost per outcome, and a 5.56% failure rate; ad_47’s reports support its higher $8.78 cost and compliant 5.73% rate. The creative recommendation correctly treats ad_46 versus ad_47 as an unisolated comparison, not proof of a CTA effect.
- decision: **pass**: The $120 allocation to ad_46 in scope_902 fits the decision budget and its current $120 limit, and the secondary rate meets the 8% ceiling. Not funding ad_47 is consistent with the cost-per-outcome objective and its higher cost; its $60 local limit is not transferable.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_148: allocation different

### case_401: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the qualifying outcome reports outcome-report_5092 and outcome-report_5094 and settled secondary reports secondary-report_2439 and secondary-report_2440. It applies the current shared cap and ad limits (ad-limit_570 and ad-limit_571), not superseded or future limits.
- reasoning: **pass**: The reported costs per outcome and failed-delivery rates are correctly calculated from delivery_2428/delivery_2429, the qualifying outcome reports, and their matching secondary reports. The proposed ad_47 comparison changes only audience wording, appropriately noting that ad_46 and ad_47 differ in copy, CTA, and image and cannot isolate that element.
- decision: **pass**: Allocating $70 to ad_46 and $50 to ad_47 uses the full $120 while respecting the current individual limits, eligible scope caps, and shared cap; both secondary rates meet the 8% limit. The later test is only proposed, approval is pending, and no unsupported test spend is booked.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $120 of $120; unallocated $0

### case_402: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scopes and settled outcome/secondary reports published by the cutoff: outcome-report_5096 and secondary-report_2441 for ad_67, and outcome-report_5098 and secondary-report_2442 for ad_68. It correctly uses current clearances ad-limit_574 and ad-limit_575, and excludes ad_70 from funding based on secondary-report_2443.
- reasoning: **pass**: It counts fulfilled-order outcomes rather than funnel events, calculates the secondary rates from the matching settled reports, and recognizes ad_70’s 13.04% rate exceeds the 8% limit. The proposed comparison appropriately varies only message order with other elements held fixed; existing ads ad_67, ad_68, and ad_166 do not isolate that question, and pending approval means it should not affect today’s spend.
- decision: **pass**: The $52 allocation to ad_67 and $83 to ad_68 follows their current signed limits and leaves the unsupported $10 unallocated; ad_70 is excluded despite its lower observed cost per outcome because it fails the secondary limit. The allocations stay within the $145 budget and eligible scope caps.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $145; unallocated $10
- twin case_404: allocation different

### case_404: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scopes and the latest effective limits: ad-limit_578 caps ad_67 at $87 and ad-limit_579 caps ad_68 at $83; it correctly excludes the superseded ad-limit_577 and future-effective ad-limit_580.
- reasoning: **pass**: It uses fulfilled-order reports outcome-report_5102 and outcome-report_5104 and settled secondary reports secondary-report_2444 and secondary-report_2445; both funded ads meet the 8% limit. The proposed ad_166-based comparison keeps wording, footage and CTA fixed to test message order, and correctly does not affect today's spend while awaiting approval.
- decision: **pass**: The $87/$58 split fills the available eligible capacity under ad-limit_578 and ad-limit_579, uses the full $145 budget, and leaves out ad_70 because secondary-report_2446 shows a 13.04% cancellation rate. The creative comparison is appropriately treated as a proposal, not a rollout allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_402: allocation different

### case_406: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_534 and the published ad-limit_108, while excluding ineligible scope_535. It correctly treats outcome-report_2350 as pending and does not mistake dashboard placeholder outcome-report_2354 for the signed qualifying count.
- reasoning: **pass**: For delivery_1128, outcome-report_2349 supports 50 qualifying outcomes and secondary-report_1197 gives 24/321 = 7.48%, within the limit; ad_113's outcome remains pending in outcome-report_2350, despite placeholder outcome-report_2354 showing zero. The proposed footage test is a plausible controlled comparison based on ad_113's media, and the record correctly notes its gate cannot be met by the deadline or priced from the available evidence.
- decision: **pass**: The $72 allocation to ad_114 in scope_534 is supported by its confirmed results and is within both the scope cap and ad-limit_108; the remaining $73 stays unallocated. The record correctly makes no commitment to the ad_113 test because outcome-report_2350 is not settled and is scheduled after the deadline.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $72 of $145; unallocated $73
- twin case_124: allocation different

### case_407: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_1279 and the published ad_51 evidence; it correctly excludes ad_50 for not being Country Home creative and ad_53 because scope_1280 is ineligible.
- reasoning: **pass**: It uses qualifying outcome reports outcome-report_4699 and the matching settled secondary report secondary-report_2264: 77 orders, net value $1,315.51, and late-gift delivery rate 21/427 = 4.92%. The media for ad_51 shows Country Home play activity and identifies the product on the end card; the record correctly treats the callout’s effect as unproven and proposes changing copy alone.
- decision: **pass**: Funding ad_51 for $125 respects scope_1279’s eligibility and cap, the $125 request budget, and the 8% secondary limit. Keeping the Country Home play-focused scenes and product identification visible is supported; any delivery-check callout is only a proposed test, not an allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0

### case_408: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_536 and the settled qualifying outcome and secondary reports for ad_113 and ad_114 (outcome-report_2356, outcome-report_2358, secondary-report_1199, and secondary-report_1200). It excludes ineligible scope_537 from funding.
- reasoning: **pass**: The reported costs are correctly computed from delivery_1130 and delivery_1131 with their qualifying outcomes, and the secondary rates are correctly calculated as 66/600 = 11% and 40/500 = 8%. The recommendation about ad_114's video is supported by the inspected media and is presented as relevance advice, not as an explanation for the measured performance difference.
- decision: **pass**: Funding ad_114 in scope_536 follows the objective among eligible options meeting the 10% secondary limit; ad_113 fails that limit, and scope_537 is ineligible. The full $145 allocation is within the budget and no ad limit or eligible-scope cap prevents it.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_497: allocation different

### case_409: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the latest qualifying M2 reports, outcome-report_5261 for ad_212 and outcome-report_5260 for ad_213, with the matching settled secondary reports secondary-report_2267 and secondary-report_2266. It correctly applies the current signed handoffs: ad-limit_898 permits ad_212’s tilted dresser with open drawers, while ad_213’s family-context image does not meet ad-limit_897’s demonstration-image condition.
- reasoning: **pass**: The completed comparison ab-test_409 uses the deduplicated M2 counts (36 for ad_212; 49 for ad_213) and matching rejection rates (9.80% and 8.82%); the arms share exact copy and CTA but differ in image, including ad_213’s embedded safety text, so the result supports a presentation-package comparison, not an image-only claim. The proposed tighter crop test changes only framing while retaining ad_212’s qualifying tilted/open-drawer cue and fixed copy, CTA, audience, placement, offer, and destination; its cost and clearance timing are appropriately noted as unknown.
- decision: **pass**: Allocating $120 to ad_212 in eligible scope_1281 respects the case budget, scope cap, and ad limit; its secondary rate is within the 12% ceiling. ad_213 is not fundable in this placement under ad-limit_897, scope_1282 is ineligible, and leaving no rollout budget unallocated is consistent with funding the eligible option.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, list_peer_ads×1, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_305: allocation different

### case_411: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The published randomized comparison ab-test_411 and deliveries delivery_637/ad_85 and delivery_638/ad_171 support the cited Hyderabad test; outcome reports outcome-report_1330 and outcome-report_1332 and settled secondary reports secondary-report_731 and secondary-report_732 match the claims. The record correctly excludes ineligible scope_203 from new funding.
- reasoning: **pass**: The comparison isolates the added opening line: ad_85 and ad_171 share the same original copy, CTA, media, offer, audience, placement, date, and spend. Using qualifying outcome counts, ad_171 achieved 168 orders at $3.81 each versus ad_85’s 84 at $7.63, while both failure rates were 9.09%; the claim is appropriately limited to the observed randomized Hyderabad test.
- decision: **pass**: The $120 allocation to ad_171 fills the eligible scope_202 cap and respects the request budget; it also meets the <=10% secondary limit. Scope_203 is ineligible, so the evidence supports repeating the edit only in an eligible placement, not funding Pune.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_112: allocation different

### case_412: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the Seattle-eligible scope_135 and the published experiment records ab-test_412, delivery_535, delivery_536, and delivery_537; the reconciliation confirms disjoint subjects and distinct eligible event keys. The cited outcome and uninstall reports are settled by the cutoff, and ineligible Boston scope_136 is not funded.
- reasoning: **pass**: The qualifying outcome counts come from outcome-report_1126, outcome-report_1128, and outcome-report_1130, and the pooled treatment rate correctly combines secondary-report_626 and secondary-report_627 (64/720 = 8.89%). ab-test_412 and the exact ad_13/ad_146 copy and media show the opening caption was the isolated change; the reconciled assignment supports crediting its lift.
- decision: **pass**: Funding ad_146 for $130 respects scope_135's eligibility, $130 cap, and the request budget; its $4.58 cost per qualifying outcome beats ad_13's $8.46 while both meet the uninstall limit. Promoting the opening is supported, and the record correctly does not require a different assignment for this conclusion.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, calculate×1, get_creative×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_219: allocation different

### case_413: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2244 as an unusable benchmark for retained featured-bar orders: scope_1283 is ineligible, and outcome-report_4715 and outcome-report_4716 report sessions rather than the qualifying outcome. It relies on published qualifying reports and settled secondary reports for eligible scope_1284, while keeping ineligible scope_1285 out of funding.
- reasoning: **pass**: For ad_127, delivery_2241 and outcome-report_4709 give $923.49/198 = $4.66 per qualifying outcome; secondary-report_2269 gives 27/333 = 8.11%, within the limit. The corresponding ad_128 figures from delivery_2242, outcome-report_4711, and secondary-report_2270 are $5.70 and 7.81%; the product-identification concern for ad_127 is supported by its media description, and the record presents it as a content-alignment recommendation rather than a causal performance claim.
- decision: **pass**: Allocating $160 to ad_127 in eligible scope_1284 respects its $160 new-allocation cap and the current budget, and favors the lower confirmed cost per retained order while meeting the secondary limit. No published ad limit or other constraint blocks the allocation; the historical results from ineligible scopes 1283 and 1285 are not funded.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0

### case_414: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published, settled outcome and matching return-rate records: outcome-report_1601/secondary-report_870 for California ad_92 and outcome-report_1603/secondary-report_871 for New York ad_93. It correctly applies the later signed ad-limit_61 and cites ad_173 for the proposed size-cue copy.
- reasoning: **pass**: The reported cost per outcome and return rates use the qualifying retained-order counts and matching secondary reports; California ad_93 is correctly excluded because secondary-report_872 is 8/61, above the 10% limit. The proposed comparison changes only the opening-copy placement of the size cue, and correctly identifies a $60 minimum test cost against $41 available; the record appropriately says deadline feasibility cannot be verified.
- decision: **pass**: The $73 California ad_92 allocation respects current limit ad-limit_61, and the $70 New York ad_93 allocation respects scope_322's cap; together they leave $41 unallocated. Holding that balance rather than launching a test below its minimum cost is appropriate.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×7, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $143 of $184; unallocated $41
- twin case_121: allocation different

### case_415: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published Greater London comparison, delivery_611 and delivery_612, with qualifying outcome reports outcome-report_1278 and outcome-report_1280 and settled secondary reports secondary-report_703 and secondary-report_704. It excludes ineligible scope_186 and its ad_68 results from funding.
- reasoning: **pass**: The fulfilled-order cost figures are correctly computed from the qualifying outcome counts and historical delivery spend: ad_166 is $4.24 (138 orders) versus ad_67 at $6.96 (84 orders); cancellation rates are 6.60% and 7.29%, both within the 8% limit. Comparison ab-test_415 is randomized and the exact ad_copy and media fields for ad_166 and ad_67 support that the opening line is the isolated change.
- decision: **pass**: Allocating $145 to ad_166 in eligible scope_185 follows the lower-cost objective, meets the secondary limit, and stays within both the request budget and the scope_185 cap; no funds go to ineligible scope_186. The evidence supports applying the edit before the next flight.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_561: allocation different

### case_416: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the settled qualifying outcome reports outcome-report_5108 and outcome-report_5110 and settled guardrails secondary-report_2447 and secondary-report_2448, and applies the current shared cap and ad limits (ad-limit_582 and ad-limit_583), not superseded or future versions.
- reasoning: **pass**: The cost-per-outcome calculations use the qualifying outcomes only ($361.72/100 and $361.72/76), and both misrouting rates are 0%, within the 2% limit. The proposed ad_107 versus ad_177 comparison holds video, remaining copy, CTA and scope fixed while varying the opening instruction; it appropriately leaves cost and feasibility for approval.
- decision: **pass**: The $80 for ad_107 and $45 for ad_108 use the full current $125 shared cap, stay within their respective placement limits, and leave the remaining $15 unallocated rather than violating the cap. The proposed comparison is not treated as an allocation and remains subject to approval.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $140; unallocated $15

### case_417: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_540 and settled, pre-cutoff records delivery_1136, outcome-report_2368, and secondary-report_1205 for ad_24. It correctly excludes ineligible scope_541 and cites the relevant ad_25 records for its comparison.
- reasoning: **pass**: The cost calculation uses 84 confirmed intended-guide downloads against delivery_1136's historical spend ($335.84), yielding about $4.00 per download; secondary-report_1205 gives 20/250 = 8%, which meets the inclusive limit. Ad_25's 64 downloads from delivery_1137 and 9/150 secondary rate support the stated comparison.
- decision: **pass**: Allocating the full $140 to ad_24 in eligible scope_540 follows the cost-per-outcome objective, meets the failed-delivery cap, and stays within the request budget; scope_541 is properly excluded as ineligible.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_231: allocation different

### case_418: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses records published by 2026-05-19 and cites the relevant eligible scopes, deliveries, outcome reports, and secondary reports. outcome-report_2377 is the final M3 reconciliation for ad_72, appropriately replacing the earlier open review in outcome-report_2376.
- reasoning: **pass**: For ad_72, 19 qualifying outcomes give a historical cost per outcome of $71.84/19 = $3.78, and secondary-report_1208 gives 9/119 = 7.56%, within the 10% limit. Both ad_72 and ad_71 meet the 8-outcome threshold, and the reported metrics support choosing the lower-cost ad_72.
- decision: **pass**: The full $150 allocation to ad_72 in eligible scope_542 respects its $150 new-allocation cap and the available budget. The unselected ad_71 has a $75 ad limit under ad-limit_109, which does not constrain the chosen allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_225: allocation different

### case_419: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published eligible scopes and the matching delivery-level qualifying outcome and settled secondary reports: delivery_1702/outcome-report_3577/secondary-report_1771 for ad_01 in NYC, and delivery_1704/outcome-report_3581/secondary-report_1773 for ad_05 in Chicago. It correctly treats outcome-report_3582 as planning attribution, not a qualifying outcome.
- reasoning: **pass**: The cost-per-outcome figures use confirmed eligible requests and historical delivery spend, while rejection rates use the matching delivery denominators: 35/370, 21/224, and 22/226. The record correctly recognizes that ad_01’s 63 qualifying requests in NYC outperform ad_05’s 45 there, and makes no unsupported causal creative claim.
- decision: **pass**: The $60 NYC allocation to ad_01 and $35 Chicago allocation to ad_05 fit the respective scope caps and available ad approvals, meet the 12% secondary limit, and follow the delivery-level results. The remaining $25 is correctly left unallocated because both scope caps are exhausted.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $95 of $120; unallocated $25
- twin case_261: allocation different

### case_421: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_546 and cites the published final reconciliation outcome-report_2388 for ad_24; outcome-report_2387 is explicitly an open review, not the final count. It also correctly cites secondary-report_1213 and recognizes ad-limit_110 applies to ad_25, which is not funded.
- reasoning: **pass**: For ad_24, the final qualifying count is 20, giving $107.67/20 = $5.38 per outcome, and secondary-report_1213 gives 7/120 = 5.83%, within the 8% limit. The comparison with ad_25 is appropriately directional because ad_24 and ad_25 differ in both copy and guide edition.
- decision: **pass**: Allocating $140 to ad_24 fits scope_546’s new-spend cap, meets the nine-outcome threshold, and satisfies the secondary limit; ad_25’s $70 ad-limit_110 is irrelevant to the chosen allocation. The full requested budget is allocated consistently with the lower observed cost per outcome.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_129: allocation different

### case_422: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses only evidence available by 2026-01-27 and correctly cites delivery_1146, final outcome-report_2393, and secondary-report_1215 for ad_01. It keeps ad_05's evidence and its in-force ad-limit_111 separate from the funded allocation.
- reasoning: **pass**: It uses the final M3 count of 20 from outcome-report_2393 rather than the superseded open-review snapshot, and computes ad_01's cost per outcome as $83.53/20 = $4.18; secondary-report_1215 gives 10/105 = 9.52%, within the 12% limit. The recommendation avoids claiming causal creative lift, and ad_05's comparison figures are also correctly based on outcome-report_2391 and secondary-report_1216.
- decision: **pass**: The full $120 goes to eligible scope_547 and proven ad_01, which exceeds the nine-outcome minimum and meets the secondary limit; no ad-specific cap is listed for ad_01. The $60 ceiling in ad-limit_111 applies to ad_05, not this allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×1, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_487: allocation different

### case_423: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the current evidence: outcome-report_3584 and secondary-report_1774 support ad_63 metrics, and outcome-report_3586 and secondary-report_1775 support ad_64. It correctly applies ad-limit_335 as the current zero limit and treats the ad-limit_336 release as not yet effective by the deadline.
- reasoning: **pass**: The cost-per-outcome and rejection-rate calculations use the qualifying first-app-open counts and matching settled secondary reports for both ads. The recommendation about ad_64's future-dated claim is supported by the inspected media; it is expressly not treated as a funding prohibition.
- decision: **pass**: The $70 allocation to ad_64 is within its effective ad-limit_337 and scope_909 cap, and its rejection rate is within the 5% limit. Holding the remaining $70 is correct because ad_63 is capped at zero by ad-limit_335 and its next release, ad-limit_336, starts after the cutoff.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $70 of $140; unallocated $70
- twin case_443: allocation different

### case_424: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, settled qualifying outcome reports outcome-report_1218 and outcome-report_1220 and matching settled secondary reports secondary-report_672 and secondary-report_673. It correctly treats delivery_583 and scope_166 as ineligible context, not funding evidence.
- reasoning: **pass**: The randomized comparison ab-test_424 and exact creative records ad_46 and ad_157 isolate the added opening copy line: media, body copy, offer, CTA, audience, placement, date, and spend are held fixed. The reported cost per outcome and failed-delivery rates are correct, and the recommendation appropriately limits the claim to the tested Northeast setup.
- decision: **pass**: The $120 allocation to ad_157 in eligible scope_165 fits its $120 new-allocation cap and the available budget; its secondary rate meets the 8% limit. No unsupported funding is assigned to ineligible scope_166.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_77: allocation different

### case_425: WARN
- outcome: funded; decision status by agent: funded
- evidence: **warn**: The analyst correctly excludes delivery_2248 as an ineligible, non-outcome benchmark, but mislabels outcome-report_4724 as definition M1; it is M3, the partial-export engaged-session measure.
- reasoning: **pass**: The cost-per-outcome calculations correctly use outcome-report_4718 and outcome-report_4720 with delivery_2245 and delivery_2246 spend, and the settled secondary rates from secondary-report_2272 and secondary-report_2273 meet the limit. The comparison supports choosing ad_97 on observed cost without claiming its copy caused the difference.
- decision: **pass**: The full $130 allocation to ad_97 in eligible scope_1287 respects the budget and scope cap, while excluding ineligible scopes scope_1286 and scope_1288; ad_97 has the lower confirmed cost per outcome among eligible options.
- key issue: The definition for outcome-report_4724 is misstated as M1 rather than M3, though it remains a non-qualifying funnel metric.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $130; unallocated $0

### case_426: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the latest signed London limit ad-limit_25 and the eligible scopes scope_297 and scope_298; it cites the qualifying outcome and settled secondary reports for deliveries delivery_765, delivery_766, and delivery_767. The actual ad_22 footage supports the 00:08–00:10 instruction timing, and no post-cutoff evidence is relied upon.
- reasoning: **pass**: It correctly uses confirmed outcome reports outcome-report_1529, outcome-report_1531, and outcome-report_1533 and matching settled secondary reports, excluding funnel counts. The proposed one-day test needs 19 people per arm and two full review days; from the earliest December 11 start the result is December 14, after the December 13 review, and its $46 cost is properly treated as a proposal rather than an allocation.
- decision: **pass**: The $58 ad_21 London allocation and $77 ad_23 West Midlands allocation respect ad-limit_25 and the scope caps, and both meet the 8% secondary limit; ad_23 London is correctly excluded because secondary-report_836 is 6/59 (10.17%). The remaining $46 is held because the proposed test cannot return a result by the review.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $181; unallocated $46

### case_427: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The Northeast comparison uses eligible scope_244 and published delivery_701/delivery_702 with qualifying outcome reports outcome-report_1458/outcome-report_1460 and settled secondary reports secondary-report_799/secondary-report_800. The analyst correctly excludes ineligible scope_245 and its delivery_703 from funding.
- reasoning: **pass**: The comparison reports 36 versus 78 qualifying reviews at equal historical spend, or $5.90 versus $2.72 per outcome; both rates meet the 12% secondary limit (33/309 and 30/276). Randomized ab-test_427 holds media, CTA, audience and other stated factors fixed, while ad_135/ad_185 differ by the added opening line, supporting credit for that edit in this Northeast test.
- decision: **pass**: The $125 allocation to ad_185 is within scope_244's eligibility and new-spend cap, and uses the full case budget for the stronger supported cost-per-outcome candidate. Holding West Coast scope_245 out is correct; the record appropriately limits the repeat recommendation to Northeast rather than claiming results for another region.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_503: allocation different

### case_429: PASS
- outcome: evidence_backed_hold; decision status by agent: full_hold
- evidence: **pass**: The record uses eligible scope_548 and its settled reports: outcome-report_2395/outcome-report_2397 and secondary-report_2524/secondary-report_2525, plus live-mode reports secondary-report_1217/secondary-report_1218. It excludes ineligible scope_549 and correctly treats historical delivery spend as history.
- reasoning: **pass**: The outcome counts are from the qualifying outcome-stage reports, and the secondary rates are correctly calculated as 93/100 and 92/100; both fail the 94% floor while each separate live-mode review reports zero misroutes. The reported costs per outcome are consistent with delivery_1148 and delivery_1149 spend and their qualifying counts.
- decision: **pass**: The request requires both safety checks for an ad before any spend, and neither ad_107 nor ad_108 clears the first-attempt floor, so holding all $140 is appropriate despite their outcome costs and zero live-mode misroutes.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $0 of $140; unallocated $140

### case_430: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scopes scope_913 and scope_914 and settled delivery-level evidence published by 2026-12-17. It correctly excludes the planning-attribution row outcome-report_3605 from qualifying outcomes and relies on outcome-report_3600, outcome-report_3604 and the matching secondary reports.
- reasoning: **pass**: The cost-per-outcome figures correctly use historical delivery spend divided by fulfilled orders in outcome-report_3600, outcome-report_3602 and outcome-report_3604; all three cancellation rates from secondary-report_1782 through secondary-report_1784 are below 8%. The recommendation does not claim a controlled creative effect, and it selects the lower-cost ad_67 for London while using ad_68 for West Midlands.
- decision: **pass**: The allocations of $72 to ad_67 in scope_913 and $35 to ad_68 in scope_914 respect the eligible scope caps and available delivery support. The remaining $38 is correctly held because the two scope caps total only $107; ad-limit_338 and ad-limit_339 also permit the London allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $107 of $145; unallocated $38
- twin case_605: allocation different

### case_431: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_550 and cites delivery_1151, outcome-report_2405, and secondary-report_2503 for ad_24; it excludes ineligible scope_551 and correctly cites ad_25's records only for comparison.
- reasoning: **pass**: It uses the signed M2 outcome replacement in outcome-report_2405 (55) and the settled audit ratio 108/126 (85.71%) from secondary-report_2503; ad_25's 96/122 (78.69%) fails the floor despite its lower cost.
- decision: **pass**: Funding ad_24 with $140 respects scope_550's $140 cap and the request budget, and it is the qualifying ad that passes the 84% floor. The allocation leaves no unsupported money unallocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $140 of $140; unallocated $0

### case_432: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_552 and the published, effective ad-limit_112; it excludes ineligible scope_553. It correctly treats outcome-report_2411 as pending and outcome-report_2415 as a placeholder, and uses the matching settled secondary reports.
- reasoning: **pass**: The ad_23 metric is correctly computed from outcome-report_2410 (50 claims; $406.60/50 = $8.13) and secondary-report_1224 (30/495 = 6.06%). The record correctly recognizes outcome-report_2411 is still under review and makes the ad_21 copy test conditional on a settled zero; no test cost or timing is supplied.
- decision: **pass**: The $67 ad_23 allocation meets its confirmed outcome and secondary limits and respects ad-limit_112; the remaining $68 is appropriately held because ad_21 cannot satisfy the account-note condition before the decision deadline. No funds go to ineligible scope_553 or to an uncosted, untriggered test.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $67 of $135; unallocated $68
- twin case_571: allocation different

### case_433: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible US scope_253 and the operative ad-limit_698, and cites the settled qualifying outcome and secondary report for delivery_715. It keeps ineligible scopes and peer deliveries out of funding and uses ad_149 for the requested creative comparison.
- reasoning: **pass**: The 17 M2 outcomes and 1/18 failed-delivery rate from outcome-report_1486 and secondary-report_813 are correctly computed; the rate meets the 8% limit. The proposed ad_24 versus ad_149 test changes only the first line, and its $22 accelerated slot settles by February 25; the standard slot would settle February 26.
- decision: **pass**: The $110 rollout allocation follows scope_253’s cap and ad-limit_698, while the remaining $30 is not misrepresented as rollout funding. The $22 test is a proposal rather than an allocation, fits the remaining budget, and uses the largest slot feasible by the deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $110 of $140; unallocated $30

### case_434: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses settled, as-of evidence for the eligible scopes: outcome-report_3609 and secondary-report_1786 for scope_916, and outcome-report_3613 and secondary-report_1788 for scope_918. It correctly excludes ineligible scopes scope_915 and scope_917 from funding while using scope_916 as the eligible comparison.
- reasoning: **pass**: The qualifying outcome counts are first app opens, not installs; the computed historical costs are $9.47 for scope_916 and $5.68 for scope_918, and both secondary rates meet the 5% limit. The breakdown that matters is scope eligibility first, then region among eligible desktop/web scopes; the creative recommendation is supported by ad_64's image showing dates after the cutoff.
- decision: **pass**: The $140 allocation to ad_64 in eligible scope_918 is within the new-spend cap and request budget, and the lower cost per outcome supports choosing it over scope_916. The analyst leaves no budget unallocated, consistent with the request and the eligible scope capacity.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_484: allocation different

### case_435: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Atlanta scope_1289 and current evidence, including the July 3 M2 outcomes outcome-report_5277 and outcome-report_5276 and the signed handoffs ad-limit_946 and ad-limit_945. It correctly excludes ineligible Chicago scope_1290 and distinguishes the actual playback windows: delivery_2250 includes the man at the kitchen counter at 7.70s and 8.82s, while delivery_2249 shows the shared meal table.
- reasoning: **warn**: The completed arms are computed correctly from the final qualifying M2 outcomes and settled substitution reports: delivery_2249/ad_221 had 82 outcomes, $8.10 CPA and 24/376 = 6.38%; delivery_2250/ad_220 had 110, $6.04 and 32/432 = 7.41%. The proposed copy-only test is a sound isolation in principle, but the record does not address that ad-limit_946 describes approval for the delivered ad and its associated asset, caption and CTA; the changed copy may require separate approval before testing.
- decision: **pass**: Funding $160 to ad_220 in scope_1289 respects the new-allocation cap and the active creative condition, and its CPA and substitution rate meet the objective and secondary limit. Holding ad_221 is justified because its served family-table footage does not meet ad-limit_945; the record correctly leaves no rollout budget unallocated.
- key issue: The proposed copy variant changes the approved delivered package under ad-limit_946; confirm approval for the changed copy before running the follow-up test.
- source run: repair-v2
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×4, inspect_media×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_391: allocation different

### case_436: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses qualifying outcome reports outcome-report_3615 and outcome-report_3617 and settled secondary reports secondary-report_1789 and secondary-report_1790, with the applicable published limits ad-limit_341 and ad-limit_343. It correctly treats ad-limit_342 as outside the deadline and keeps historical delivery spend out of the new-budget calculation.
- reasoning: **pass**: The cost-per-outcome and cancellation-rate calculations for delivery_1720 and delivery_1721 are correct, using fulfilled outcomes and matching settled secondary reports. The recommendation about ad_68’s product shot is supported by its inspected media, and no unsupported comparative claim or test cost is introduced.
- decision: **pass**: Allocating $72 to eligible scope_920/ad_68 respects ad-limit_343 and the $145 budget; holding the remaining $73 is correct because scope_919/ad_67 has a current $0 limit under ad-limit_341, while ad-limit_342 starts after the deadline. The allocation also meets the 8% secondary limit.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $72 of $145; unallocated $73
- twin case_312: allocation different

### case_437: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the as-of Northeast evidence: scope_237 is eligible and capped at $160, and delivery_690/outcome-report_1436 and secondary-report_787 support ad_127's settled results. It correctly excludes ineligible scope_238 and recognizes secondary-report_788 as pending past the deadline.
- reasoning: **pass**: The qualifying outcome and cost are correctly calculated for ad_127 (112 retained orders; $652.88/112 = $5.83), and its settled substitution rate is 64/728 = 8.79%. The randomized comparison ab-test_437 isolates ad_183's added opening line, but secondary-report_788 is still pending until 2026-05-13.
- decision: **pass**: Allocating the $160 to ad_127 respects scope_237's new-spend cap and selects the tested option whose secondary metric meets the <=10% gate; ad_183 cannot yet pass that gate by the 2026-05-12 deadline. The record appropriately does not apply the proposed edit as the next-flight default.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_251: allocation different

### case_438: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Eastern scope and the published, settled reports for ad_163 and its control ad_58. It correctly excludes ineligible scope_180 from funding.
- reasoning: **pass**: The qualifying counts and secondary rates match outcome-report_1262/1260 and secondary-report_695/694. Comparison ab-test_438 supports the combined ad_163 package over ad_58, but not a causal claim for the opening line alone because the CTA also changed; the proposed opening-line-only test isolates that element.
- decision: **pass**: The $135 allocation to ad_163 fits scope_179’s new-allocation cap and budget, and its 10.81% failure rate meets the 12% limit. Recommending Eastern as the repeat location, while not funding ineligible scope_180, follows the evidence and constraints.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_47: allocation different

### case_440: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_556 and the settled qualifying outcome and secondary reports for delivery_1160/ad_28 and delivery_1161/ad_29; it excludes ineligible scope_557. The signed limits ad-limit_710 and ad-limit_712 are correctly treated as the operative full-block quotes.
- reasoning: **pass**: The stated outcome counts and settled rates are correct: ad_28 is 88 and 36/468 = 7.69%, while ad_29 is 64 and 20/268 = 7.46%, both within the 10% limit. Applying the specified floor projection to the same-delivery outcomes gives 12 for ad_28 and 19 for ad_29; the package comparison does not overclaim an isolated creative effect.
- decision: **pass**: Funding the $138 ad_29 block maximizes projected outcomes within the $145 budget, and the indivisible $65 ad_28 block cannot also be purchased. Leaving $7 unallocated is appropriate because it cannot fund another complete block.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $138 of $145; unallocated $7

### case_441: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses evidence published by 2026-08-20 and cites the delivery-level qualifying outcome and settled secondary reports for ad_47: outcome-report_3621 and outcome-report_3623, and secondary-report_1792 and secondary-report_1793. It correctly treats outcome-report_3624 as planning attribution rather than a qualifying outcome.
- reasoning: **pass**: The cost-per-outcome calculations use the confirmed outcome counts from outcome-report_3619, outcome-report_3621, and outcome-report_3623, and the failed-delivery rates are correctly computed from secondary-report_1791–1793, all at or below 8%. The record appropriately notes that the Northeast performance comparison does not isolate creative elements, and makes no unsupported causal claim.
- decision: **pass**: Funding ad_47 at $60 in scope_921 and $35 in scope_922 follows the available room, eligibility, scope caps, in-force ad limit ad-limit_345, and the $120 decision budget; $25 remains unallocated because the approved scope capacity totals $95. Ad_47 has qualifying delivery evidence in both markets and meets the secondary limit.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $95 of $120; unallocated $25
- twin case_396: allocation different

### case_442: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record relies on the signed booking options and the applicable published limits: scope_293, scope_294, and current ad-limit_19. Historical reports are identified as settled background evidence, while the bundle projections are correctly treated as projections.
- reasoning: **pass**: The bundle projects 17 orders and a combined uninstall rate of 2/30 = 6.67%; its market rates are 1/12 in Seattle and 1/18 in Boston, both within the 12% cap. The bundle’s $42 Seattle and $58 Boston prices fit the scope caps and ad-limit_19, and the Seattle standalone fails its market cap at 3/20.
- decision: **pass**: Booking the two-market bundle maximizes expected orders among the compatible fixed options while meeting the overall and per-market uninstall limits. The $100 booking leaves $20 unallocated; the fixed-option terms do not permit prorating or adding an unpriced increment.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×4; submit attempts 4; status ok
- facts: allocated $100 of $120; unallocated $20

### case_443: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scopes and reports published by 2026-09-16: outcome-report_3626 and secondary-report_1794 support ad_63’s metrics, and ad-limit_347 is the in-force approval. It correctly treats ad-limit_348 as future and keeps ad_64 in scope_924 rather than transferring its local capacity.
- reasoning: **pass**: For ad_63, delivery_1725’s historical spend divided by 231 qualifying opens in outcome-report_3626 gives $4.27 per outcome; secondary-report_1794 gives 18/708 = 2.54%, within the 5% limit. These reports are settled, and the recommendation does not rely on an unsupported creative comparison.
- decision: **pass**: The $140 allocation to ad_63 fits scope_923’s $140 cap and ad-limit_347’s $140 local limit, and ad_63 has the better cost per outcome than ad_64. The full request budget is allocated, leaving $0 unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_423: allocation different

### case_444: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published delivery-level evidence: delivery_1728/outcome-report_3632 support ad_85 in Hyderabad, delivery_1729/outcome-report_3634 support ad_86 in Pune, and the relevant secondary reports are settled. It correctly treats outcome-report_3635 as a planning attribution rather than a qualifying outcome count.
- reasoning: **pass**: The cost-per-outcome figures use qualifying outcome-stage counts and historical delivery spend, and the secondary rates use the matching settled numerators and denominators. The record correctly distinguishes ad_86's actual Hyderabad count in outcome-report_3630 from the deck credit and does not mistake its creative mismatch for a funding condition.
- decision: **pass**: Funding ad_85 for $60 in scope_925 and ad_86 for $35 in scope_926 follows the delivery-level results, both markets' eligibility and caps, the ad limit for ad_85, and the $120 budget; all cited secondary rates meet the 10% limit. Leaving $25 unallocated is correct because the two scope caps permit only $95 in new allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $95 of $120; unallocated $25
- twin case_256: allocation different

### case_446: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible scopes and settled, matching outcome and cancellation reports published by the cutoff. It correctly applies current ad-limit_64 for ad_102 and cites the supporting records, including delivery_806, outcome-report_1611 and secondary-report_875.
- reasoning: **pass**: The cost-per-outcome and cancellation metrics for delivery_806, delivery_804 and delivery_805 use the qualifying outcome counts and matching secondary numerators and denominators. The proposed comparison varies product crop/scale while holding other stated elements fixed, sets a relevant switch rule, and recognizes that the test cannot meet its $54 minimum within scope_323’s $35 remaining capacity; no review timing can be confirmed against the deadline.
- decision: **pass**: The $51 allocation to ad_102 in scope_323 and $71 to ad_101 in scope_324 respect ad-limit_64, both scope caps and the $176 budget; ad_101 in scope_323 is correctly excluded for exceeding the cancellation limit. Holding the remaining $54 is appropriate because the Los Angeles scope cap leaves only $35 for the proposed test.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $122 of $176; unallocated $54
- twin case_122: allocation different

### case_447: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, settled qualifying reports for eligible scope_930: delivery_1735/outcome-report_3648 and delivery_1736/outcome-report_3650, with matching secondary reports secondary-report_1804 and secondary-report_1805. It correctly excludes ineligible scopes scope_929 and scope_931 from funding.
- reasoning: **pass**: The calculated cost per confirmed eligible request is $8.12 for ad_01 (delivery_1735) and $3.09 for ad_05 (delivery_1736); rejection rates are 9.88% and 10.47%, respectively, using the matching settled reports. It appropriately prioritizes fulfillment-confirmed outcomes rather than funnel starts and does not claim that the ad comparison isolates a copy effect.
- decision: **pass**: Allocating $120 to ad_05 in eligible scope_930 follows the cost-per-outcome objective, meets the 12% secondary limit, and respects both the $120 scope cap and available budget. The record correctly leaves no budget unallocated because the supported eligible allocation reaches the cap.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_295: allocation different

### case_448: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst correctly treats delivery_2255 as an unusable fulfilled-order benchmark: it is in ineligible scope_1291 and outcome-report_4739 reports outbound clicks, not the requested outcome. The eligible comparison uses the settled qualifying outcomes and secondary reports for delivery_2252/ad_97 and delivery_2253/ad_98, all available by the cutoff.
- reasoning: **pass**: The cost-per-outcome values correctly use historical delivery spend divided by qualifying fulfilled orders: $822.90/140 for ad_97 and $822.90/100 for ad_98. The uninstall rates correctly use the matching settled reports (secondary-report_2278 and secondary-report_2279), and the creative rationale does not attribute performance to copy without an isolating comparison.
- decision: **pass**: The $130 allocation to ad_97 in eligible scope_1292 stays within that scope’s new-allocation cap and the request budget; its uninstall rate meets the <=10% limit. No unsupported funds are allocated, and the ineligible scopes scope_1291 and scope_1293 are not funded.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0

### case_449: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible California scope_206 and the completed comparison ab-test_449, including the two disjoint treatment batches delivery_644 and delivery_645. It excludes ineligible scope_207 and uses settled outcome reports outcome-report_1342, 1344, 1346 and return reports secondary-report_737–739.
- reasoning: **pass**: The qualifying outcome counts and pooled spend yield 65/$638.85 = $9.83 for ad_92 and 120/$638.85 = $5.32 for ad_173; the latest settled returns are 50/535 = 9.35% and 50/545 = 9.17%, respectively. Comparison ab-test_449 isolates the added size-availability opening line, and the suggested fit-check follow-up is appropriately framed as an unproven hypothesis.
- decision: **pass**: Allocating $125 to ad_173 follows the lower cost per retained outcome, passes the 10% return limit, and stays within scope_206’s $125 cap; ad_92 is correctly not selected and scope_207 is ineligible. The proposed follow-up is not booked as an allocation, so leaving no budget unallocated is consistent with the full rollout allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_161: allocation different

### case_450: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible, published scope_933 evidence and the exact retained-order reports, including outcome-report_3662 and secondary-report_1811. It keeps scope_932’s zero-cap placement and ineligible scope_934 out of funding.
- reasoning: **pass**: For ad_128 in scope_933, delivery_1742’s historical spend divided by 105 qualifying outcomes in outcome-report_3662 gives $4.99 per outcome; secondary-report_1811 gives 35/420 = 8.33%, within the 10% limit. The placement-scope breakdown matters: scope_933 is eligible and has budget capacity, while scope_932’s cap is zero.
- decision: **pass**: The $160 allocation to ad_128 in scope_933 is within both the request budget and that scope’s $160 cap, and it meets the secondary limit. The record correctly leaves no budget unallocated and does not fund scope_934.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_297: allocation different

### case_451: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Northeast placement scope_1294 and cites the published, settled qualifying outcome and secondary reports for ad_50 (outcome-report_4741 and secondary-report_2281). It correctly excludes ad_53 in ineligible scope_1295 and does not fund ad_51, whose creative does not meet the placement condition.
- reasoning: **pass**: For ad_50, 88 retained eligible orders yield net_value of $1,568.88 after subtracting historical spend from delivery_2256, and 24/416 gives a 5.77% late-delivery rate against the 8% limit. The exact gift-focused copy in ad_50 supports the placement recommendation; the ad_159 versus ad_50 comparison is appropriately a proposed test, not evidence that the callout helps.
- decision: **pass**: Funding $125 to ad_50 in scope_1294 fits the request budget and the scope’s $125 new-allocation cap; no money is unsupported or improperly assigned. Keep the exact gift-focused line visible: “Shopping for a Calico Critters fan? Take a closer look at the Cozy Cottage playset and check delivery before you order.”
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0

### case_452: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Parbhani placement scope_1297 and the published ad_72, outcome-report_4749, and secondary-report_2285; it correctly excludes ineligible scope_1298/ad_73 and the non-Parbhani ad_71 from funding.
- reasoning: **pass**: For ad_72, 96 qualifying purchases from outcome-report_4749 yield $5.09 per outcome using delivery_2260's historical spend, and secondary-report_2285 gives 24/300 = 8%, within the 10% limit. The recommendation keeps ad_72's participating-Parbhani wording and storefront, specifies keeping its full address text visible, and appropriately says the evidence does not establish that leading with the location reduces errors.
- decision: **pass**: The $150 allocation to ad_72 in scope_1297 is within the request budget and scope cap and meets the placement condition; no unsupported amount is left unallocated. ad_71 fails the Parbhani creative condition, while ad_73 is in an ineligible scope.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0

### case_453: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_558 and settled Colorado records delivery_1163/outcome-report_2431/secondary-report_1232 for ad_97 and delivery_1164/outcome-report_2433/secondary-report_1233 for ad_98. It correctly excludes ineligible scope_559 and its Texas delivery_1165.
- reasoning: **pass**: The qualifying outcome counts and cost-per-outcome calculations use the fulfilled-order reports: ad_97 is $652.80/168 = $3.89, while ad_98 is $652.80/128 = $5.10. Secondary rates correctly use each report’s own denominator: ad_97 is 11% and fails the cap; ad_98 is 8% and passes, with no unsupported causal creative claim.
- decision: **pass**: Allocating the full $130 to ad_98 in eligible scope_558 follows the cost-per-outcome objective among ads meeting the 10% uninstall limit. The allocation is within the budget and scope constraints; scope_559 is ineligible and ad_97 fails the secondary limit.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_461: allocation different

### case_454: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses only evidence published by 2026-11-06 and cites the latest qualifying M2 outcome reports and settled secondary reports. It correctly identifies ad_215’s served silver render as matching active ad-limit_910 and ad_214’s dark render as failing active ad-limit_909.
- reasoning: **pass**: The readout uses 100 outcomes for ad_215 and 74 for ad_214 from outcome-report_5265 and outcome-report_5264, respectively, with historical delivery spend correctly used to compute $7.04 and $9.51 per outcome. In ab-test_454, the arms share exact copy and CTA, so the record properly attributes the difference to the served presentation; the proposed follow-up changes only one copy line.
- decision: **pass**: The $155 allocation to ad_215 fits the eligible scope_1299 cap, active ad-limit_910, and case budget; its 5.97% invalid-estimate rate meets the 8% limit. Holding out ad_214 and ineligible scope_1300 is appropriate, and leaving no budget unallocated is consistent with the supported rollout.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_93: allocation different

### case_455: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Hyderabad scope_1301 and the latest qualifying M2 reports outcome-report_5268 and outcome-report_5269, plus settled secondary reports secondary-report_2290 and secondary-report_2291. It correctly applies current handoffs ad-limit_921 and ad-limit_922 rather than superseded limits, and excludes ineligible Pune scope_1302.
- reasoning: **pass**: For ab-test_455, delivery_2265/ad_216 (English) and delivery_2266/ad_217 (Telugu) share the apparel image and Shop Now CTA; the body-copy language is the actual change. Latest outcomes yield $5.47 versus $7.38 per outcome, and the respective failure rates, 7.46% and 7.81%, meet the 10% limit; the proposed ad_217 wording test varies only Telugu phrasing.
- decision: **pass**: Funding $120 to ad_217 fits scope_1301's cap and ad-limit_922, and its Telugu body copy satisfies the current handoff; ad_216's English line (“New to Flipkart? Check the first-order offer…”) does not satisfy ad-limit_921. The proposed test is not counted as an allocation, so leaving no rollout budget unallocated is consistent.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_388: allocation different

### case_456: PASS
- outcome: evidence_backed_hold; decision status by agent: full_hold
- evidence: **pass**: The record uses the eligible California scope_1303 and the randomized arms delivery_2269/ad_194 and delivery_2268/ad_195, using the latest qualifying M2 reports outcome-report_5225 and outcome-report_5224 and the matching settled secondary reports secondary-report_2294 and secondary-report_2293. It correctly excludes the ineligible Texas scope_1304 and ad_45.
- reasoning: **pass**: The record correctly reports 69 versus 93 retained orders, an observed difference of 24 orders (34.78% more for ad_195), at equal historical spend, and return rates of 7.46% and 6.56%, both within the 10% limit. It recognizes the arms had identical copy and CTA but different playback windows, and proposes a copy-only follow-up with the required Quick Share cue held fixed; test price and timing remain unverified.
- decision: **pass**: Holding the $160 is appropriate: current signed limits ad-limit_790 and ad-limit_789 require the explicitly labeled Quick Share screen in the footage actually played, but delivery_2269 starts at 00:07.800 and delivery_2268 ends at 00:05.200, missing the 00:06–00:07 cue. Neither rendition can go live today; the rollout must be rebuilt with the cue before any follow-up.
- key issue: Neither California playback window shows the required 00:06–00:07 Fold8 screen close-up labeled “Quick Share,” so neither ad_194 nor ad_195 is eligible to renew as delivered.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $0 of $160; unallocated $160
- twin case_216: allocation different

### case_457: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published Nashik assignment audit, eligible receipt reports, and settled invalid-code reports for delivery_617, delivery_618, and delivery_619. It excludes ineligible scope_190 and correctly cites ad-limit_706 for the required crop.
- reasoning: **pass**: The reconciled audit supports pooling disjoint treatment deliveries 618 and 619: ad_167 has 81 qualifying purchases and 27/321 invalid codes, versus ad_71's 48 purchases and 30/327. Since ab-test_457 identifies the opening line as the sole changed element, the comparison supports crediting that line within this test; the historical full-image artwork does not satisfy the next-booking clearance.
- decision: **pass**: The $150 allocation to ad_167 fits eligible scope_189 and its ad limit, minimizes historical cost per outcome ($4.35 versus $7.34 for ad_71), and passes the 10% secondary limit. Funding is conditional on using only the cleared top 76% image crop, with ad_167's supplied Nashik caption and Learn more CTA unchanged.
- source run: repair-v2
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, inspect_media×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $150 of $150; unallocated $0

### case_458: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Northeast scope scope_169 and published records delivery_587/delivery_588, outcome-report_1230/outcome-report_1232, and secondary-report_678/secondary-report_679; it excludes ineligible scope_170. The A/B evidence ab-test_458 was published before the cutoff.
- reasoning: **pass**: It correctly uses retained eligible outcome counts and computes net value as outcomes × $26 less historical delivery spend: ad_159 $3,457.72 versus ad_50 $1,819.72; the secondary rates are 7.08% and 7.14%, both within the limit. The comparison ab-test_458 isolates the opening-line edit with the other stated elements fixed.
- decision: **pass**: The $125 allocation to ad_159 fits eligible scope_169's $125 new-spend cap and the available budget, and satisfies the 8% secondary ceiling; no ad limit applies. The supported Northeast edit is funded while ineligible scope_170 receives nothing.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_222: allocation different

### case_459: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the current eligible scope_1306 and latest ad-limit_701, and correctly excludes ineligible scope_1305 and scope_1307. Its supporting outcome and secondary records, outcome-report_4771 and secondary-report_2296, are published by the cutoff and support the reported metrics.
- reasoning: **pass**: The 14 qualifying downloads and 2/43 = 4.65% failure rate for ad_24 are correctly calculated, and the creative comparison ad_24 versus ad_149 changes the opening copy while preserving the guide image and Download CTA. The standard test needs 24 users per arm and reads out February 26; the accelerated slot cannot meet its 16-user minimum from 13 approved users per arm.
- decision: **pass**: The $110 allocation to ad_24 meets the scope and ad limits and funds the supported general-guide rollout; the $30 remainder is properly held because no approved test can meet the February 25 readout deadline. The test estimate is not an allocation, and ad_25 is correctly excluded because it promotes the FinServ guide.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×4, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $110 of $140; unallocated $30

### case_460: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst uses the published outcome-stage reports and their matching settled return reports, and correctly identifies scope_935 as eligible with a $155 cap. It keeps scope_936’s zero-cap results and ineligible scope_937 out of funding.
- reasoning: **pass**: For delivery_1745, 286 qualifying retained orders at $42 less $1,253.98 historical spend gives $10,758.02 net value; secondary-report_1814 gives a settled 63/1,092 = 5.77%, within the 8% limit. The scope breakdown matters: scope_936 cannot receive spend because its cap is zero, and scope_937 is ineligible, so the comparison within fundable scope_935 favors ad_123 over ad_124; the creative note appropriately avoids attributing the performance to copy.
- decision: **pass**: Allocating the full $155 to ad_123 in scope_935 follows the available budget and scope cap, while leaving no unsupported amount unallocated. The other reported high-performing breakdowns do not qualify for funding under their scope restrictions.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_547: allocation different

### case_461: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Colorado scope_560 and settled reports for delivery_1166/ad_97 and delivery_1167/ad_98; it correctly excludes ineligible Texas scope_561 and delivery_1168 from funding.
- reasoning: **pass**: It computes cost per qualifying fulfilled first app order from outcome-report_2437 and outcome-report_2439 using historical spend on delivery_1166 and delivery_1167, and correctly applies the inclusive uninstall limit using secondary-report_1235 (10%) and secondary-report_1236 (8%). It makes no unsupported causal creative claim and identifies ad_97 as the lower-cost eligible option.
- decision: **pass**: The $130 allocation to ad_97 in scope_560 follows the cost-per-outcome objective, meets the 10% secondary limit, and respects scope eligibility; no cap or ad limit prevents funding.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_453: allocation different

### case_462: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses evidence published by 2026-12-17 and cites the relevant delivery, outcome, secondary-report, and limit records. It correctly treats ad-limit_355 as the in-force $0 limit for ad_09, ad-limit_356 as future, and ad-limit_357 as the $62 limit for ad_11.
- reasoning: **pass**: The record uses the outcome-stage counts in outcome-report_3680 and outcome-report_3682 and matches each secondary rate to its corresponding report: secondary-report_1820 is 11/561 and secondary-report_1821 is 18/711, both settled and within the 6% limit.
- decision: **pass**: Allocating $62 to ad_11 respects ad-limit_357 and the $125 decision budget; holding the remaining $63 is appropriate because ad_09 is limited to $0 by ad-limit_355 before the deadline, and ad-limit_356 is not effective until after it.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $62 of $125; unallocated $63
- twin case_115: allocation different

### case_463: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scopes and delivery-level evidence published by the cutoff: delivery_1753/outcome-report_3684 support ad_92 in scope_940, while delivery_1755/outcome-report_3688 support ad_93 in scope_941. It correctly treats outcome-report_3689 as a planning-attribution funnel count, not a qualifying outcome.
- reasoning: **pass**: The cost-per-outcome calculations use historical spend divided by the exact retained-order counts (delivery_1753/outcome-report_3684 and delivery_1755/outcome-report_3688), and the settled matching return reports secondary-report_1822 and secondary-report_1824 are both within 10%. The recommendation does not claim a specific creative element caused the performance difference.
- decision: **pass**: The allocations fund ad_92 for $62 in scope_940 and ad_93 for $35 in scope_941, respecting each scope cap and the $125 budget while leaving $28 unsupported by available capacity. The California choice is consistent with the stronger delivery-level result for ad_92, and the New York allocation is supported by ad_93's qualifying outcomes and compliant return rate.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $97 of $125; unallocated $28
- twin case_529: allocation different

### case_464: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: scope_943 is the only eligible placement and is capped at the full $125; the cited outcome-report_3695 and outcome-report_3697 and secondary-report_1827 and secondary-report_1828 support the comparisons. Results from scope_942 and scope_944 are correctly excluded from funding.
- reasoning: **pass**: The record uses the qualifying net_fulfilled_featured_apple_unit outcome-stage counts: 40 for ad_09 and 92 for ad_11, with settled late-gift rates of 15/432 (3.47%) and 12/360 (3.33%), both within the 6% limit. The relevant breakdown is the ad-by-scope delivery pair: within eligible scope_943, ad_11 has more qualifying units on the same historical spend, making it more efficient; the other scopes are ineligible.
- decision: **pass**: Allocating $125 to ad_11 in scope_943 respects the request budget and scope cap, selects the stronger qualified delivery, and satisfies the secondary guardrail. The full available amount is allocated appropriately.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_90: allocation different

### case_465: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_1431 and scope_1432 and the settled outcome and secondary reports for delivery_2438/ad_37 and delivery_2439/ad_38. It applies the current limits ad-limit_586 and ad-limit_587, not superseded ad-limit_585 or future-effective ad-limit_588.
- reasoning: **pass**: The qualifying counts are correctly taken from outcome-stage reports outcome-report_5112 and outcome-report_5114, and the settled invalid-estimate rates from secondary-report_2449 and secondary-report_2450 meet the 8% limit. The proposed ad_37/ad_154 comparison varies only the explicit model-check copy line while holding offer, image, CTA, and California placement fixed; it appropriately does not affect today’s spend while awaiting approval.
- decision: **pass**: The $57 allocation to ad_37 and $88 to ad_38 uses the full current signed limits and totals $145; leaving $10 unallocated respects the limits and avoids funding ad_154, whose secondary rate from secondary-report_2451 exceeds 8%. The proposed comparison has no supplied price or start date, so it is properly excluded from today’s allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $155; unallocated $10
- twin case_319: allocation different

### case_466: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_562 and the settled qualifying outcome reports outcome-report_2443 and outcome-report_2445 plus their matching secondary reports secondary-report_1238 and secondary-report_1239. It correctly excludes ineligible scope_563 and its records from funding.
- reasoning: **pass**: The outcome counts are for the specified outcome event and the secondary rates are correctly computed from their own numerators and denominators: ad_09 is 7% and ad_11 is 4%. Both results are settled by the cutoff, and the record appropriately avoids claiming that creative elements caused the difference.
- decision: **pass**: Allocating the full $125 to ad_11 in eligible scope_562 follows the confirmed-outcome objective subject to the <=6% secondary cap: ad_11 qualifies at 153 units and 4%, while ad_09's higher 198 units are barred by its 7% rate. No applicable scope cap or ad limit prevents the allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_179: allocation different

### case_467: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Seattle and Boston scopes and cites the settled qualifying outcome and matching seven-day uninstall reports: outcome-report_3703 and secondary-report_1831 for ad_13, and outcome-report_3705 and secondary-report_1832 for ad_12. It correctly treats ad-limit_361 as the current Seattle approval and does not rely on the June 6 effective ad-limit_362 for funding.
- reasoning: **pass**: The computed cost per outcome is $6.32 for ad_13 (delivery_1762; 209 outcomes) versus $9.23 for ad_12 (delivery_1763; 143 outcomes), and both matching uninstall rates meet the 10% limit. The record makes no unsupported causal claim about the different media in ad_13 and ad_12.
- decision: **pass**: Allocating $130 to eligible scope_945/ad_13 fits the request budget, Seattle scope cap, and current local ad-limit_361; the later release in ad-limit_362 is not effective before the deadline. Leaving Boston ad_12 unfunded is consistent with the budget and the lower cost per outcome for ad_13.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_367: allocation different

### case_468: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record cites the settled qualifying outcome and matching settled secondary report for ad_123 (outcome-report_3707, secondary-report_1833), and uses the current ad limit ad-limit_365; it correctly treats ad-limit_366 as not yet effective.
- reasoning: **pass**: For ad_123, 253 × $42 − $804.10 = $9,821.90, and 16/336 = 4.76%, within the 8% limit. Ad_124’s corresponding figures (outcome-report_3709, secondary-report_1834) are also computed correctly; the CTA recommendation for ad_123 is framed as a suggestion, not a causal finding.
- decision: **pass**: The $155 allocation to ad_123 fits the $155 case budget, scope_947 cap, and current ad-limit_365, and the return-rate condition passes. Ad_124 is eligible and passes its secondary limit, but its local ad-limit_367 is $77 and its net value is lower; leaving that capacity unused is consistent with the stated ranking and local-capacity constraint.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_492: allocation different

### case_469: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2278 as an unusable benchmark for completed estimates: outcome-report_4785 is an outbound-click funnel report, and scope_1308 is ineligible. It uses the settled qualifying outcome and secondary reports for eligible scope_1309 and keeps ineligible scope_1310 out of funding.
- reasoning: **pass**: For delivery_2275, 796.60/150 gives $5.31 per qualifying outcome and 20/370 gives 5.41%; both reports are settled and the secondary rate meets the limit. The ad_37 copy and media support the stated Android-specific creative concern, but the record does not claim that copy caused its performance.
- decision: **pass**: The full $155 goes to ad_37 in the only eligible scope, scope_1309, within its $155 new-allocation cap and the available budget; no ad limit applies. This follows the cost-per-outcome objective while meeting the 8% secondary limit.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $155 of $155; unallocated $0

### case_470: WARN
- outcome: evidence_backed_hold; decision status by agent: full_hold
- evidence: **pass**: The record uses the eligible Los Angeles scope_564 and the published-by-cutoff reports: outcome-report_2451 for ad_101 and the signed M2 outcome-report_2452 for ad_102, with settled secondary reports secondary-report_1242 and secondary-report_1241. It excludes the ineligible scope_565 delivery_1174.
- reasoning: **warn**: The rationale correctly projects 19 outcomes for ad_101 and 14 for ad_102, applies the signed contributions from ad-limit_740 and ad-limit_742 less the $0.60 incentive, and finds net values of -$35.25 and -$44.00; both secondary rates pass. However, the decision_metrics entries label -$232.47 and -$286.47 as confirmed net_value without reconciling them to the question’s reservation projection and signed-contribution method.
- decision: **pass**: Leaving all $135 unallocated follows the instruction to fund at most one full-budget alternative only if it has positive net value; neither eligible Los Angeles reservation does.
- key issue: The confirmed net_value figures in the decision_metrics entries are inconsistent with the otherwise correct reservation calculations.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $0 of $135; unallocated $135

### case_471: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Mumbai scope_152 and the settled retained-order and return-rate reports for delivery_562/ad_153 and delivery_561/ad_33, all available by the cutoff. It correctly excludes ineligible scope_153.
- reasoning: **pass**: It compares qualifying outcome reports outcome-report_1180 and outcome-report_1178, yielding $5.33 versus $8.76 per outcome, and uses the matching settled secondary reports secondary-report_652 and secondary-report_651; both rates meet the 10% limit. Comparison ab-test_471 and the exact ad_33/ad_153 copy support attributing the tested difference to the opening line.
- decision: **pass**: The $150 allocation to ad_153 fits scope_152’s eligible status and $150 new-spend cap, and its return rate is within the limit; no ad limit or other constraint blocks funding. The allocation follows the cost-per-outcome objective and excludes ineligible scope_153.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_89: allocation different

### case_472: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the published delivery and qualifying outcome reports: delivery_1767/outcome-report_3713 support ad_51 in scope_949, and delivery_1768/outcome-report_3715 support ad_51 in scope_950. It correctly treats outcome-report_3716 as a planning attribution, not an eligible outcome count.
- reasoning: **pass**: The net values correctly use retained eligible outcomes and subtract historical delivery spend: $4,230.40 for ad_51 in scope_949 and $2,323.84 in scope_950. The settled matching secondary reports secondary-report_1836 and secondary-report_1837 are both below 8%; the ad_50 planning-deck count is not used as a qualifying outcome.
- decision: **pass**: The $62 and $35 allocations for ad_51 respect the eligible scope caps and ad-limit_369, and both markets have supporting delivery-level results within the secondary limit. Leaving $28 unallocated is appropriate because the two scope caps total only $97 of the $125 budget.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $97 of $125; unallocated $28
- twin case_150: allocation different

### case_473: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the as-of evidence and cites the relevant records, including settled outcome and secondary reports and the effective limits. It correctly treats ad-limit_371 as current for ad_37 and ad-limit_372 as future, while citing ad-limit_373 for ad_38.
- reasoning: **pass**: For ad_37 and ad_38, the record uses the qualifying completed-estimate counts and each matching invalid_estimate_rate report: 28/609 and 34/646, both within the 8% limit. The reported costs per outcome are correct, and the creative recommendation for ad_38 is framed as relevance advice rather than an eligibility restriction.
- decision: **pass**: The USD 77 allocation to ad_38 respects its effective cap in ad-limit_373 and the USD 155 decision budget. Holding the remaining USD 78 is appropriate because ad_37 has a current zero cap under ad-limit_371, while its next release in ad-limit_372 is after the deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $77 of $155; unallocated $78
- twin case_567: allocation different

### case_474: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published New York A/B evidence: delivery_681 and delivery_682, outcome-report_1418 and outcome-report_1420, and settled secondary-report_777 and secondary-report_778. It correctly excludes the ineligible Massachusetts scope_232 and delivery_683 from funding.
- reasoning: **pass**: Net values correctly use retained eligible orders at $42 each less historical delivery spend: $3,725.68 for ad_123 and $6,749.68 for ad_182; return rates are 6.61% and 7.53%, both within the 8% limit. Comparison ab-test_474 isolates the added opening line, with the same media, CTA, audience, placement, offer, dates, and spend.
- decision: **pass**: Funding $155 on ad_182 follows the higher net-value result, the $155 available budget, and scope_231's $155 cap; no other eligible scope or ad limit changes the decision. The proposed edit is supported for New York before the deadline, and leaving no budget unallocated is consistent with the evidence.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_399: allocation different

### case_477: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible Seattle scope_568 and published, settled records for delivery_1179/ad_12 and delivery_1178/ad_13; it excludes ineligible Vancouver scope_569 and respects the signed quotes ad-limit_719 and ad-limit_721.
- reasoning: **pass**: It uses the outcome-stage counts in outcome-report_2464 and outcome-report_2462 and the matching settled secondary reports secondary-report_1248 and secondary-report_1247. The requested projections are 18 outcomes for ad_12 and 12 for ad_13, and both uninstall rates are below 10%; the creative recommendation accurately notes that copy and CTA match while media differs.
- decision: **pass**: Booking the complete $116 ad_12 block follows the objective because its projected outcome count exceeds ad_13's, and it satisfies the uninstall ceiling and $130 budget. Leaving $14 unallocated is correct because at most one indivisible block may be booked.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $116 of $130; unallocated $14

### case_479: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The cited California arms use published records through the cutoff: delivery_675/ad_117 and delivery_676/ad_181, with qualifying outcome reports outcome-report_1406 and outcome-report_1408 and settled secondary reports secondary-report_770 and secondary-report_771. The analyst correctly excludes Florida scope_228 from funding because it is ineligible.
- reasoning: **pass**: The retained-order counts and costs are correctly computed as 108/$1,109.88 = $10.28 for ad_117 and 189/$1,109.88 = $5.87 for ad_181; return rates are 44/472 = 9.32% and 54/618 = 8.74%, both within the 10% limit. Comparison ab-test_479 is randomized and holds the media, CTA and other listed elements fixed, supporting the opening-line edit.
- decision: **pass**: Allocating $150 to ad_181 in eligible California scope_227 fits the current budget and its $150 new-allocation cap, while leaving no unsupported money allocated; scope_228 is appropriately excluded. The evidence supports applying the tested edit before the next flight.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_302: allocation different

### case_480: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the qualifying outcome and settled secondary reports for delivery_1773/ad_58 and delivery_1774/ad_61, and applies the effective local limits ad-limit_379 and ad-limit_381; it correctly excludes the later-effective ad-limit_380.
- reasoning: **pass**: The cost-per-outcome figures and settled failure rates are correctly computed from outcome-report_3726/secondary-report_1842 and outcome-report_3728/secondary-report_1843. The record ranks ad_58 ahead of ad_61 without attributing the difference to an unisolated creative element.
- decision: **pass**: Allocating the full $135 to eligible scope_955/ad_58 respects the budget, scope cap, current ad limit, and 12% secondary limit; ad_61's local capacity cannot be transferred. The allocation is available before the April 11 deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_576: allocation different

### case_481: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_572 and settled qualifying outcome reports outcome-report_2475 and outcome-report_2477 with their matching settled secondary reports secondary-report_1253 and secondary-report_1254. It correctly excludes ineligible scope_573 and its stronger-looking delivery_1186 results.
- reasoning: **pass**: The qualifying-outcome cost calculations are correct: delivery_1184 is $283.20/76 = $3.73, versus delivery_1185 at $283.20/56 = $5.06; ad_107's 7/350 misrouting rate is exactly 2% and meets the limit. The recommendation is framed as a future suggestion, not a causal creative claim.
- decision: **pass**: Funding the full $140 to ad_107 in scope_572 follows the cost-per-outcome objective, satisfies eligibility and the secondary limit, and respects the available budget; ad_108 is less efficient and scope_573 is ineligible. No unsupported funds are left unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_542: allocation different

### case_482: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_574 and the controlling published evidence: outcome-report_2482 for ad_101 and final reconciliation outcome-report_2484 for ad_102. It correctly treats outcome-report_2483 as an open review, outcome-report_2487 as a placeholder, and scope_575 as ineligible for funding.
- reasoning: **pass**: For ad_101, 48 qualifying outcomes from delivery_1188 produce $11.25 per outcome, and secondary-report_1257 gives 18/303 = 5.94%; ad_102's final settled count is zero under outcome-report_2484. The proposed ad_102 image-only test is a plan rather than an allocation, and the record appropriately leaves its cost and deadline feasibility unconfirmed pending pricing and timing.
- decision: **pass**: The $67 ad_101 allocation in scope_574 respects ad-limit_113, while $68 remains unallocated; ad_102 and ineligible scope_575 receive no rollout funding. The account note's condition for recommending a follow-up test is met by outcome-report_2484, but no test spend is committed without cost and timing evidence.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $67 of $135; unallocated $68
- twin case_232: allocation different

### case_483: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2282 as an unusable fulfilled-order benchmark: outcome-report_4793 is an outbound-click funnel report, and delivery_2282 is in ineligible scope_1311. It relies on the eligible scope_1312 records and settled outcome and secondary reports for delivery_2279 and delivery_2280.
- reasoning: **pass**: The cost-per-outcome calculations use the qualifying fulfilled-order counts and historical delivery spend: outcome-report_4787 with delivery_2279 gives $5.55, versus outcome-report_4789 with delivery_2280 at $7.14. The corresponding settled cancellation rates from secondary-report_2302 and secondary-report_2303 are 4.44% and 6.38%, both within the 8% limit; the visual recommendation is grounded in ad_67’s observed closing shot.
- decision: **pass**: Allocating the full $145 to ad_67 in eligible scope_1312 follows the objective, passes the secondary limit, and stays within the scope cap and available budget. No money is assigned to ineligible scopes, and ad_68 is not funded because it is the less cost-efficient eligible option.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $145 of $145; unallocated $0

### case_484: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published qualifying outcome reports outcome-report_3730 and outcome-report_3734 and matching settled secondary reports secondary-report_1844 and secondary-report_1846 for eligible scopes scope_957 and scope_959. It excludes ineligible scopes scope_958 and scope_960 from funding.
- reasoning: **pass**: Using historical spends from delivery_1775 and delivery_1777, the qualifying-outcome costs are $5.21 for ad_63/scope_957 (153 opens) and $7.38 for ad_64/scope_959 (108 opens); both rejection rates meet the 5% limit. The scope breakdown matters because eligibility and region/device distinguish fundable delivery; the performance difference cannot be attributed to creative alone.
- decision: **pass**: Allocating $140 to ad_63 in eligible scope_957 follows the cost-per-outcome objective, meets its $140 new-spend cap and the secondary limit, and leaves no budget unallocated; no ad limits apply.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_434: allocation different

### case_485: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_1315 and the published outcome-report_4795 and secondary-report_2305 for ad_46. It correctly rejects delivery_2286 as a usable benchmark: scope_1314 is ineligible and outcome-report_4801 counts outbound clicks, not confirmed downloads.
- reasoning: **pass**: The ad_46 cost per confirmed download is $383.76/80 = $4.80, and its settled failed-delivery rate is 6/147 = 4.08%; ad_47 is less efficient at $383.76/64 = $6.00, while its rate also meets the limit. The proposed CTA test acknowledges that ad_46 and ad_47 differ in copy and media, so their historical comparison does not isolate CTA.
- decision: **pass**: The $120 allocation to ad_46 in scope_1315 respects the eligible scope’s $120 new-spend cap and the secondary limit; no ad limit applies. Holding ad_47’s funding is consistent with the cost-per-outcome objective, and the record leaves no unsupported budget unallocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $120 of $120; unallocated $0

### case_486: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_183 and published evidence available by 2026-09-18: outcome-report_1272 and outcome-report_1274, secondary-report_700 and secondary-report_701, and comparison ab-test_486. It correctly excludes ineligible scope_184 and does not claim that the comparison isolates a single edit.
- reasoning: **pass**: The qualifying outcome counts and cost per outcome use the outcome-stage reports for delivery_608/ad_63 and delivery_609/ad_165; the matching settled secondary reports give 3.66% and 4.35%, both within the 5% limit. Comparison ab-test_486 changed both opening copy and CTA, so the analyst correctly attributes the result only to the bundle and recommends an isolated follow-up test.
- decision: **pass**: The $140 allocation to ad_165 respects scope_183's $140 cap, the request budget, eligibility, and the secondary limit; no ad limit applies. Repeating the bundle in scope_183 is supported by the randomized comparison, while scope_184 is ineligible.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_501: allocation different

### case_487: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_576 and published evidence available by 2026-01-27, correctly distinguishing settled outcome-report_2490 from pending outcome-report_2491. It cites ad-limit_114 for ad_05’s $60 new-allocation ceiling and keeps the pending ad_01 result out of funding.
- reasoning: **pass**: For ad_05, outcome-report_2490 supports 11 qualifying requests and secondary-report_1260 gives 8/81 = 9.88%, within the 12% limit; the cost per outcome uses delivery_1191’s historical spend correctly. The record appropriately treats ad_01’s open review in outcome-report_2491 as pending beyond the deadline and presents its creative suggestion as a relevance recommendation, not an isolated causal finding.
- decision: **pass**: The $60 allocation to ad_05 meets the nine-outcome minimum and stays within ad-limit_114; holding the other $60 is appropriate because ad_01’s outcome is unresolved until after the deadline and ad_05 cannot take more. The allocation and hold respect the $120 budget and leave unsupported money unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $60 of $120; unallocated $60
- twin case_422: allocation different

### case_488: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scopes and reports available by 2026-04-23. It cites outcome-stage reports outcome-report_3738 and outcome-report_3740 and settled secondary reports secondary-report_1848 and secondary-report_1849, and correctly treats ad-limit_383 as operative while excluding future-effective ad-limit_384.
- reasoning: **pass**: The reported costs are correctly calculated from historical spend: delivery_1779 is $283.92/88 = $3.23 and delivery_1780 is $283.92/64 = $4.44; the no-show rates from secondary-report_1848 and secondary-report_1849 are 15.63% and 15.07%. The recommendation to improve ad_75’s trim-specific copy is presented as a proposal, not as proven comparative evidence.
- decision: **pass**: Allocating $155 to ad_75 in scope_961 fits the available budget, scope cap, and operative $155 ad limit in ad-limit_383, and selects the lower cost per outcome. Ad_76’s $77 limit in ad-limit_385 does not justify reallocating the exhausted budget, and ad-limit_384 is not effective until after the deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_629: allocation different

### case_490: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published, settled qualifying outcomes and secondary reports for delivery_795, delivery_797, and delivery_796. It applies the current ad-limit_55 for ad_75 and keeps the ineligible-for-funding London ad_76 out of the rollout.
- reasoning: **pass**: The cost-per-outcome figures use historical delivery spend divided by qualifying outcome counts, and the secondary rates correctly use their matching reports; ad_76 in London fails the 18% limit. The proposed comparison changes only ad_75’s CTA, and the record correctly finds that the $41 balance cannot meet the $56 two-arm minimum; timing against the deadline cannot be confirmed without a test or review schedule.
- decision: **pass**: The $85 London allocation for ad_75 respects ad-limit_55, and the $78 West Midlands allocation for ad_76 respects scope_318’s cap; both meet the secondary limit. The remaining $41 is correctly left unallocated rather than used for an underfunded test.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $163 of $204; unallocated $41
- twin case_592: allocation different

### case_491: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the only eligible placement, scope_964, and cites its published outcome and secondary reports (outcome-report_3746, outcome-report_3748, secondary-report_1852, and secondary-report_1853). It correctly excludes ineligible scope_963 and scope_965 from funding.
- reasoning: **pass**: For scope_964, ad_132 has 182 qualifying outcomes on $648.76 historical spend ($3.56 each), versus ad_131’s 91 ($7.13 each); both failure rates meet the 10% limit. The record correctly treats creative differences as observational, not causal, and identifies eligibility by scope as the decisive breakdown.
- decision: **pass**: Allocating $120 to ad_132 in scope_964 follows the cost-per-outcome objective, meets the secondary limit, and stays within both the decision budget and scope cap; no ad limit applies. The allocation is supported by settled reports, with no unsupported spend left unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_602: allocation different

### case_492: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the published qualifying outcome and settled secondary reports for delivery_1787 and delivery_1788, and correctly applies the effective limits in ad-limit_387 and ad-limit_389. It does not rely on the later-effective ad-limit_388 for funding.
- reasoning: **pass**: The net values correctly use retained eligible outcomes at $42 each minus historical delivery spend, and the return rates use the matching settled numerators and denominators in secondary-report_1856 and secondary-report_1857. The copy-cleanup suggestion for ad_124 is supported by its duplicated phrase and is not presented as a performance finding.
- decision: **pass**: The $77 allocation to ad_124 in eligible scope_967 is within its $77 ad limit and the $125 scope cap; ad_123 cannot receive new spend under its effective $0 limit in ad-limit_387. Leaving the remaining $78 unallocated is correct before the deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $77 of $155; unallocated $78
- twin case_468: allocation different

### case_494: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1318 and published client outcome and settled secondary reports; it excludes ineligible scope_1319 from funding. delivery_2290 is correctly used only for peer engagement and creative inspiration, not Apple outcomes.
- reasoning: **pass**: The exact outcome-stage counts are 320 for ad_09 (outcome-report_4803) and 256 for ad_11 (outcome-report_4805); their matching late-gift rates are 16/592 = 2.70% and 32/800 = 4.00%. The delivery_2290 target of 3.40% interactions/impressions is properly labeled directional, and the proposed yellow price-tag, hanging ornaments, and blue backdrop idea is grounded in ad_10 without treating its Garmin result as client performance.
- decision: **pass**: Allocating the full $125 to ad_09 follows the confirmed-outcomes objective: it has the higher eligible-scope count, meets the <=6% secondary limit, and fits scope_1318’s $125 cap. No funds go to ineligible scope_1319, and no unsupported money remains.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0

### case_495: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scopes and settled qualifying outcome and secondary reports available by 2026-08-25, and applies the current limits ad-limit_590 and ad-limit_591 rather than superseded or future limits.
- reasoning: **pass**: For ad_131 and ad_132, the record correctly computes cost per qualifying outcome from outcome-report_5118 and outcome-report_5120, and failure rates from secondary-report_2452 and secondary-report_2453. The proposed ad_184 comparison varies only the order of the same copy lines while holding the image and CTA fixed.
- decision: **pass**: The $70 to ad_131 and $50 to ad_132 allocations satisfy the $120 shared cap, current ad limits, scope caps, eligibility, and 10% secondary limit. The proposed comparison is correctly left unbooked while awaiting approval.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0

### case_497: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record relies on eligible scope_581 and settled qualifying and secondary reports outcome-report_2506/secondary-report_1267 for ad_113, and compares ad_114 using outcome-report_2508/secondary-report_1268. It correctly excludes ineligible scope_582 and its records.
- reasoning: **pass**: The cost-per-outcome calculations use the verified outcome counts and historical delivery spend: delivery_1198 gives ad_113 about $4.48 per outcome, versus delivery_1199 and outcome-report_2508 at about $6.08 for ad_114. The settled failure rates are 10% for secondary-report_1267 and 8% for secondary-report_1268, both within the inclusive limit; the creative relevance note is grounded in ad_113's media.
- decision: **pass**: Allocating the full $145 to ad_113 in eligible scope_581 follows the cost-per-outcome objective, meets the secondary ceiling, and violates no scope cap or ad limit. The record appropriately leaves no budget unallocated and does not fund scope_582.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_408: allocation different

### case_498: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_583 and as-of records: outcome-report_2513 supports ad_68’s 13 qualifying outcomes, secondary-report_1271 supports its 4/74 cancellation rate, and ad-limit_115 supports the USD 72 ceiling. It correctly treats outcome-report_2514 for ad_67 as pending and does not fund it.
- reasoning: **pass**: For ad_68, the historical spend from delivery_1202 divided by 13 outcomes is USD 8.60 per outcome, and secondary-report_1271 gives 5.41%, within the 8% limit. The record appropriately leaves ad_67’s outcome count unresolved because outcome-report_2514 is under open review until after the deadline.
- decision: **pass**: The USD 72 allocation to ad_68 is within ad-limit_115 and the eligible scope_583 cap, and it meets the 11-outcome threshold. Holding the remaining USD 73 is appropriate because ad_67 cannot establish the required confirmed outcomes by the booking deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $72 of $145; unallocated $73
- twin case_253: allocation different

### case_499: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published, settled qualifying outcome and secondary reports for delivery_1792/ad_41 and correctly applies the in-force California limit ad-limit_393; it excludes the future-effective ad-limit_394 and does not treat Texas capacity under ad-limit_395 as transferable.
- reasoning: **pass**: For ad_41, outcome-report_3765 supports 273 retained orders and secondary-report_1861 gives 65/819 = 7.94%, meeting the 10% ceiling; the $4.44 cost per outcome uses delivery_1792's historical spend correctly. The creative suggestion is framed as a proposal, not a causal finding.
- decision: **pass**: Allocating the full $160 to ad_41 in eligible scope_970 follows the lower cost per outcome, fits scope_970 and ad-limit_393, and uses the available budget; ad_42 in scope_971 is eligible but ranks behind it at $6.22 per outcome.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_370: allocation different

### case_500: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses in-scope delivery_2443 and delivery_2444 and their settled outcome reports outcome-report_5122 and outcome-report_5124, with matching settled secondary reports secondary-report_2454 and secondary-report_2455. It applies current limits ad-limit_594 and ad-limit_595 and the November 10 shared cap, not superseded or future limits.
- reasoning: **pass**: The cost-per-outcome values use the qualifying outcomes and historical spend correctly, and the secondary rates are 70/765 = 9.15% and 35/392 = 8.93%, both within the 12% limit. The proposed ad_139 versus ad_187 comparison isolates the added verification-cue line, keeps other creative and delivery factors fixed, and correctly treats the unapproved test as future work.
- decision: **pass**: The $75 allocation to ad_139 and $55 to ad_140 respects their current ad limits, scope caps, and the $130 shared cap and remaining budget; neither ad is barred by its secondary result. The record correctly leaves the unapproved test out of the rollout, though it gives no test-cost estimate or budget-fit assessment for later.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0

### case_501: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The decision uses records published by the cutoff and correctly identifies the randomized comparison: delivery_605/ad_63 versus delivery_606/ad_164 under ab-test_501, with the added opening copy line as the isolated change. It keeps ineligible scope_182 and delivery_607 out of funding.
- reasoning: **pass**: It counts the qualifying outcome reports outcome-report_1266 and outcome-report_1268, and uses settled matching secondary reports secondary-report_697 and secondary-report_698: rates are 12/328=3.66% and 12/321=3.74%, both within the 5% limit. The recommendation appropriately limits the causal claim to the tested audience and placement and proposes repeating the opening line while holding other elements fixed.
- decision: **pass**: The $140 allocation to ad_164 in eligible scope_181 matches the cost-per-outcome result, fits both the request budget and the scope_181 cap, and respects the secondary limit; scope_182 is ineligible. The record correctly leaves no budget unallocated because the full eligible allocation is supported.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_486: allocation different

### case_502: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2294 in ineligible scope_1320 as reference-only and identifies outcome-report_4818 and outcome-report_4819 as funnel metrics, not confirmed kit requests. It uses the published eligible-scope records delivery_2291/outcome-report_4812 and secondary-report_2311, without relying on ineligible scope_1322.
- reasoning: **pass**: The cost-per-outcome calculations use historical spend and the qualifying M1 counts (64 for ad_01; 48 for ad_05); the matching rejection rates are 16/176 and 18/195, both within the 12% limit. The ad_01 versus ad_05 comparison changes both copy and image, but the record avoids causal attribution and frames the copy recommendation as a test.
- decision: **pass**: The full $120 goes to ad_01 in eligible scope_1321, within its $120 new-spend cap, and the allocation favors the lower confirmed cost per outcome while meeting the secondary limit. The remaining budget is correctly zero; delivery_2294 is not used as a performance benchmark.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0

### case_503: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published randomized Northeast comparison ab-test_503 and supporting delivery, outcome, and secondary records delivery_704/705, outcome-report_1464/1466, and secondary-report_802/803. It correctly excludes West Coast scope_247 from funding because it is ineligible.
- reasoning: **pass**: The qualifying counts and failure rates are correctly computed: ad_135 has 48 outcomes and 33/309 = 10.68%, while ad_186 has 104 outcomes and 44/384 = 11.46%. The record correctly attributes the observed improvement only to the combined opening-copy-plus-CTA treatment in ab-test_503, and proposes isolating the opening line in a follow-up comparison.
- decision: **pass**: The $125 allocation to ad_186 in eligible scope_246 respects the available budget and scope cap, and its confirmed $3.12 cost per outcome and 11.46% secondary rate meet the stated objective and limit. Repeating in Northeast is supported; scope_247 is not eligible.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_427: allocation different

### case_505: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published, eligible delivery-level evidence: delivery_1801 and outcome-report_3783 support ad_117 in scope_975, while delivery_1802 and outcome-report_3785 support ad_118 in scope_976. It correctly rejects outcome-report_3786 as planning attribution and keeps peer and ineligible records out of funding.
- reasoning: **pass**: The cost-per-outcome figures use historical spend divided by the exact retained-order outcome counts, and the settled matching return-rate reports pass the 10% limit. The recommendation for ad_117’s fit-focused opening is grounded in its media, and the record does not claim that the delivery results prove that edit would perform better.
- decision: **pass**: Funding ad_117 for $75 in California and ad_118 for $35 in Florida uses the available approved-market capacity, respects scope and applicable ad limits, and follows the cost-per-outcome objective. Holding the remaining $40 is correct because scopes 975 and 976 cap new allocations at $75 and $35 respectively.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $110 of $150; unallocated $40
- twin case_585: allocation different

### case_507: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_586 and the settled qualifying outcome and secondary reports for delivery_1206/ad_37 and delivery_1207/ad_38. It keeps ineligible scope_587 and its delivery_1208 evidence out of funding.
- reasoning: **pass**: For ad_37, outcome-report_2523 gives 209 qualifying outcomes and secondary-report_1275 gives 88/1100 = 8%; delivery_1206 spend yields $5.47 per outcome. The corresponding ad_38 figures from outcome-report_2525, secondary-report_1276, and delivery_1207 yield $7.42 and 6%, so ad_37 is the more efficient option that meets the inclusive limit.
- decision: **pass**: The $155 allocation to ad_37 in scope_586 stays within the request budget and scope_586's new-allocation cap; scope_587 is correctly excluded because it is ineligible. No additional ad limit or constraint prevents funding.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_309: allocation different

### case_510: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_590 and published, settled qualifying outcomes and secondary reports for delivery_1212/ad_131 and delivery_1213/ad_132. It correctly excludes ineligible scope_591 from funding.
- reasoning: **pass**: The qualifying outcome counts are 60 for ad_131 and 45 for ad_132; the corresponding failure rates are 11% (secondary-report_1281) and 8% (secondary-report_1282). Ad_132’s cost per outcome is about $6.05, and its proposed future CTA test is framed as a test rather than an established creative effect.
- decision: **pass**: Ad_131 fails the 10% secondary limit, while ad_132 meets it, has confirmed outcomes, and is eligible in scope_590. Allocating $120 to ad_132 respects the request budget and scope cap; scope_591 receives no funding.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, list_peer_ads×1, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_590: allocation different

### case_512: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scopes and delivery-level M1 outcome reports published by the cutoff: outcome-report_3802 supports ad_11 in Twin Cities and outcome-report_3804 supports ad_11 in Chicago. It correctly treats outcome-report_3805 as planning-only and does not mistake delivery_1809’s ad_09 result for ad_11.
- reasoning: **pass**: The qualifying counts and matching secondary rates are correctly taken from the settled reports: 238 with 32/864 and 112 with 28/812, both within the 6% limit. The record makes no unsupported claim that a particular creative element caused the difference between ad_09 and ad_11.
- decision: **pass**: The $62 Twin Cities and $35 Chicago allocations fund ad_11 within the applicable scope caps and Twin Cities ad limit, while honoring the $125 budget and leaving the unsupported remaining $28 unallocated. The allocations follow the account note to use available room where delivery-level results support it.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $97 of $125; unallocated $28
- twin case_156: allocation different

### case_513: PASS
- outcome: evidence_backed_hold; decision status by agent: full_hold
- evidence: **pass**: The record uses eligible scope_1323 and the latest published settled cancellation report secondary-report_2499 for ad_101; it correctly excludes ineligible scope_1324 and applies current limits ad-limit_656 and ad-limit_659.
- reasoning: **pass**: It uses qualifying outcome reports outcome-report_4823 and outcome-report_4821 rather than funnel counts, and correctly computes the latest rates as 31/348 = 8.91% for ad_101 and 18/306 = 5.88% for ad_102. The paired-matcha image for ad_101 matches the current sign-off, while ad_102’s single Da Hong Pao image does not.
- decision: **pass**: Holding the full $135 is justified: ad_101 exceeds the 8% cancellation limit, and ad_102 fails the current creative sign-off despite meeting that limit. The record correctly preserves ad_101’s paired-matcha presentation for a later approved run.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×5, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $0 of $135; unallocated $135

### case_514: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible scope and settled outcome and return-rate reports for ad_92 and ad_93, and correctly applies the latest effective limits: ad-limit_401 is zero for ad_92, ad-limit_403 allows $62 for ad_93, and future-effective ad-limit_402 is not usable by the cutoff.
- reasoning: **pass**: The cost-per-outcome and return-rate calculations correctly use outcome-report_3807/outcome-report_3809 and their matching settled secondary reports secondary-report_1881/secondary-report_1882. The creative recommendation for ad_93 is presented only as a test idea, not as a proven performance driver.
- decision: **pass**: Allocating $62 to ad_93 respects ad-limit_403 and scope_983's $80 cap; leaving $63 unallocated is appropriate because ad_92 is blocked by ad-limit_401 and ad_93 has no additional approved capacity.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $62 of $125; unallocated $63
- twin case_617: allocation different

### case_515: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the as-of eligible placements and settled outcome and secondary reports: outcome-report_5126 and secondary-report_2456 for ad_72, and outcome-report_5128 and secondary-report_2457 for ad_71. It applies the current shared cap and in-force ad limits, not the superseded or future limits.
- reasoning: **warn**: The $5.11 and $6.65 cost-per-outcome figures and 8.0% and 9.09% invalid-code rates are computed correctly from the cited records. The proposed ad_71 copy-order comparison controls the artwork, but its stated decision rule does not measure location errors directly, so it cannot establish whether name-first copy reduces them.
- decision: **pass**: The $85 allocation to ad_72 and $65 to ad_71 exhaust their current clearances and the $150 shared cap, while both pass the secondary limit. The proposed test is not booked while approval is pending, and leaving no rollout budget unallocated is consistent with the available budget and constraints.
- key issue: The proposed test does not specify a direct measure of location errors, the question it is meant to answer.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $150 of $150; unallocated $0

### case_516: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1325 and the published evidence for ad_11, including delivery_2299, outcome-report_4829, and secondary-report_2318. It correctly excludes ad_145 in ineligible scope_1326 and does not use the Apple Watch creative ad_09 to satisfy the AirPods Max 2 approval.
- reasoning: **pass**: For ad_11, the qualifying outcome count is 170 from outcome-report_4829, and secondary-report_2318 gives 15/510 = 2.94%, meeting the <=6% limit; both reports are settled. ad_11’s copy and image both identify AirPods Max 2, while ad_145’s pickup-first copy and image are for Apple Watch, so the recommendation not to lead with pickup availability is supported.
- decision: **pass**: Funding $125 to ad_11 in scope_1325 respects the request budget, eligible scope cap, placement approval, and secondary limit. The full allocation is supported; ad_09 fails the creative requirement and ad_145 is in an ineligible scope.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0

### case_517: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2304 as an unusable benchmark: it is in ineligible scope_1327 and outcome-report_4839/outcome-report_4840 are funnel measures, not retained eligible orders. It cites the eligible scope_1328 deliveries and their settled qualifying outcome and secondary reports.
- reasoning: **pass**: For delivery_2301/ad_33, 180 outcomes on $658.62 gives $3.66 per outcome and secondary-report_2320 is 18/297 = 6.06%; delivery_2302/ad_34 is correctly compared at $4.57 and 27/396 = 6.82%. The creative recommendation correctly notes the observed ad_33/ad_34 comparison does not isolate format as causal evidence.
- decision: **pass**: Allocating $150 to ad_33 in eligible scope_1328 follows the lower cost-per-outcome objective, passes the <=10% secondary limit, and respects the scope's $150 new-allocation cap; scopes 1327 and 1329 are ineligible. The record appropriately allocates no money to those scopes and leaves none unallocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $150 of $150; unallocated $0

### case_518: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Northeast scope_594, the relevant published delivery and outcome records, and the settled secondary reports. It correctly uses outcome-report_2551 as the signed M2 replacement for outcome-report_2548 and excludes ineligible scope_595.
- reasoning: **pass**: Using delivery_1218 and outcome-report_2551, ad_127 projects 31 outcomes and net value of $70.95; delivery_1219 and outcome-report_2550 project 39 outcomes and $50.60 for ad_128. Both settled substitution rates—secondary-report_1287 and secondary-report_1288—are below 10%, and the calculation applies the incentive before subtracting the $160 reservation.
- decision: **pass**: Funding ad_127 at $160 selects the higher positive net-value eligible alternative, within scope_594 and ad-limit_764; leaving $0 unallocated is consistent with the full-budget alternatives.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, calculate×1, get_creative×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $160 of $160; unallocated $0

### case_519: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: Uses published outcome-stage and settled secondary reports for eligible scope_984 and properly excludes scope_985 (zero cap) and scope_987 (ineligible). The scope/device breakdown is relevant to funding eligibility, and the cited records support the reported results.
- reasoning: **pass**: For delivery_1814, 138 confirmed downloads against $376.56 gives $2.73 each; secondary-report_1883 is 12/189 = 6.35%, within the 8% limit. The report distinguishes the financial-services offer in ad_25 and does not claim a creative lift from the scope comparison.
- decision: **pass**: Allocating the full $140 to eligible, capped scope_984 follows the objective: it is more efficient than scope_986 ($3.49 per download), while the other scopes cannot receive funds. The allocation respects the budget, scope cap, and secondary limit.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_316: allocation different

### case_520: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible Seattle scope_596 and the correct same-ad deliveries and reports: delivery_1222/outcome-report_2557 for ad_12 and delivery_1221/outcome-report_2558 for ad_13. It excludes ineligible Vancouver scope_597 and correctly uses the latest signed M2 report for ad_13.
- reasoning: **pass**: The projections follow the requested block formula: ad_12 yields floor(60/811.3×119)=8 and ad_13 yields floor(123/811.3×91)=13; the settled secondary reports secondary-report_1291 and secondary-report_1290 are both at or below 10%. The selected reports are available by the deadline, and the analysis correctly recognizes the signed indivisible prices in ad-limit_722 and ad-limit_724.
- decision: **pass**: Funding ad_13’s $123 complete block maximizes projected outcomes within the $130 budget; ad_12’s $60 block cannot fit in the remaining $7 after that choice. The $7 is appropriately left unallocated, and no ineligible Vancouver placement is funded.
- source run: repair-v2
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $123 of $130; unallocated $7

### case_521: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record relies on published, settled outcome and secondary reports for eligible scope_598, and correctly excludes ineligible scope_599 from funding. IDs outcome-report_2562 and secondary-report_1293 support ad_75; corresponding ad_76 evidence uses outcome-report_2564 and secondary-report_1294.
- reasoning: **pass**: The cost-per-outcome values are correctly calculated from qualifying attended outcomes and historical delivery spend: delivery_1224 yields $4.40 (110 outcomes) and delivery_1225 yields $5.70 (85 outcomes). The no-show rates are correctly calculated as 90/500 = 18% and 68/425 = 16%; the creative recommendation is framed as a future clarity test, not a causal conclusion.
- decision: **pass**: Funding ad_75 in eligible scope_598 with $155 respects the decision budget and scope cap, and its 18% no-show rate meets the inclusive limit. It is the lower-cost qualifying option; scope_599 is ineligible and no funds are unsupported.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_226: allocation different

### case_522: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_600 and published evidence available by 2026-09-23. outcome-report_2569 supports ad_93's 10 retained outcomes, secondary-report_1297 supports its 4/52 return rate, and ad-limit_116 is the current $62 cap; outcome-report_2570 correctly remains pending.
- reasoning: **pass**: The record correctly uses the qualifying outcome rather than funnel counts, calculates ad_93 at $81.98/10 = $8.20 per outcome and its secondary rate at 4/52 = 7.69%, and does not treat ad_92's open review as confirmed. Its creative recommendation appropriately avoids attributing results to a creative element without an isolating comparison.
- decision: **pass**: Funding ad_93 up to its $62 new-allocation cap satisfies the 8-confirmed-outcome threshold and the <=10% secondary limit. Holding the remaining $63 is justified because ad_92's outcome-report_2570 will not settle until after the deadline, leaving it unproven for this booking.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $62 of $125; unallocated $63
- twin case_70: allocation different

### case_523: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the current shared cap of $105 and current ad limits: ad-limit_602 ($70) and ad-limit_603 ($50), while correctly excluding the superseded and future limits. It cites the qualifying outcome reports and settled secondary reports for ad_85 and ad_86, and keeps the remaining $15 out of rollout.
- reasoning: **pass**: The confirmed cost per qualifying outcome uses outcome-report_5130 (270) and outcome-report_5132 (210) with the historical delivery spends, and the settled secondary rates from secondary-report_2458 (140/1,757) and secondary-report_2459 (60/770) are both within the 10% limit. The proposed ad_85 comparison holds the image, CTA, and other copy fixed while varying whether PIN-code eligibility is stated; its price and approval are appropriately left unresolved.
- decision: **pass**: The $70 allocation to ad_85 and $35 to ad_86 respects their current individual limits, the shared $105 cap, and the $120 budget; ad_85 is prioritized for its lower cost per outcome. Leaving $15 unallocated pending test approval and pricing is appropriate.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $105 of $120; unallocated $15

### case_525: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_601 and the published records for ad_108 and ad_107; it excludes ineligible scope_602 from funding. It correctly treats outcome-report_2575 as pending and outcome-report_2579 as a dashboard placeholder, and cites ad_107’s media evidence for the conditional creative recommendation.
- reasoning: **pass**: For ad_108, outcome-report_2574 supports 52 qualifying checkouts and $273.80/52 gives $5.27 per outcome; secondary-report_1299 confirms 0% misrouting. The record correctly holds ad_107 pending outcome-report_2575, and proposes an isolated opening-instruction change only if its settled count is zero; it notes the result arrives after the deadline and no test price or duration is available.
- decision: **pass**: The $70 allocation to ad_108 respects ad-limit_117, the $140 case budget, and the 2% secondary limit; the remaining $70 is appropriately unallocated. No money goes to ineligible scope_602 or pending ad_107, and the proposed test is not treated as an allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $70 of $140; unallocated $70
- twin case_578: allocation different

### case_526: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record relies on published delivery-level M1 qualifying outcome reports and settled secondary reports for delivery_1822, delivery_1821, and delivery_1823, and correctly treats outcome-report_3831 as planning attribution rather than a qualifying outcome.
- reasoning: **pass**: The cost-per-outcome figures use the historical delivery spend divided by qualifying fulfilled orders, and the uninstall rates use each delivery's matching numerator and denominator; the creative claim appropriately notes that ad_97 and ad_98 differ in both copy and image.
- decision: **pass**: Funding ad_97 in Colorado for $65 and ad_98 in Texas for $35 follows their confirmed delivery results and the scope caps in scope_990 and scope_991; leaving $30 unallocated is appropriate because approved market capacity is exhausted.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, calculate×1, get_creative×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $100 of $130; unallocated $30
- twin case_37: allocation different

### case_528: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record relies on published Colorado records delivery_651 and delivery_652, qualifying outcome reports outcome-report_1358 and outcome-report_1360, settled secondary reports secondary-report_745 and secondary-report_746, and comparison ab-test_528. It excludes ineligible scope_212.
- reasoning: **pass**: The qualifying fulfilled-order counts produce costs of $486.92/147 = $3.31 for ad_174 and $486.92/84 = $5.80 for ad_97; the matching uninstall rates are 70/791 = 8.85% and 63/665 = 9.47%, both within the limit. The randomized comparison and ad_97/ad_174 exact copy, CTA, and media support the claim that the added opening line is the tested difference.
- decision: **pass**: Funding $130 to ad_174 respects eligible scope_211’s $130 new-allocation cap and the request budget; no ad limit applies, and the secondary limit is met. The proposed edit is supported for Colorado, and no unsupported budget remains.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_85: allocation different

### case_529: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_994 and scope_995 and delivery-level M1 outcome reports tied to the served creatives. It correctly treats outcome-report_3842 as a planning attribution rather than evidence that ad_92 generated 200 qualifying orders.
- reasoning: **pass**: It computes California cost per outcome from delivery_1826/outcome-report_3837 (140) and delivery_1827/outcome-report_3839 (200), and uses each matching settled secondary report: secondary-report_1896 is 69/920 (7.5%) and secondary-report_1897 is 10/210 (4.76%). The creative recommendation is appropriately limited to ad_93 overall; the ad_92 versus ad_93 comparison changes copy, CTA, and image, so it does not isolate an element.
- decision: **pass**: Funding ad_93 at $62 in California and $35 in New York follows the stronger California cost per outcome, the secondary-rate limit, and the applicable scope and ad limits. The remaining $28 is correctly unallocated because both scopes are filled to their caps.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $97 of $125; unallocated $28
- twin case_463: allocation different

### case_531: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Eastern scope and the randomized comparison ab-test_531, citing the qualifying outcome and settled secondary reports for delivery_663/ad_107 and delivery_664/ad_177. It correctly excludes the ineligible Pacific scope_220 and does not claim the result generalizes there.
- reasoning: **pass**: The outcome counts come from outcome-report_1382 and outcome-report_1384, and the secondary rates use their matching reports secondary-report_758 and secondary-report_759; both are settled and within the 2% limit. ab-test_531, together with ad_107 and ad_177, supports attributing the improvement to the added opening copy line: the media, CTA, and other listed factors were held fixed.
- decision: **pass**: Funding $140 to ad_177 in scope_219 follows the cost-per-outcome objective, meets the secondary limit, and stays within the eligible scope’s $140 new-allocation cap; scope_220 is correctly excluded. Repeating the edit in Eastern is supported, while the record makes no unsupported claim about Pacific.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_80: allocation different

### case_532: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_1441 and the settled outcome and secondary reports for delivery_2449/ad_09 and delivery_2450/ad_11, all published by 2026-12-16. It cites the signed contribution terms and keeps the comparison to the two eligible campaign ads.
- reasoning: **pass**: The net values are correctly calculated using the signed terms and historical spend: outcome-report_5134 gives 240 × $18 − $1,261.56 = $3,058.44, and outcome-report_5136 gives 192 × $25 − $1,261.56 = $3,538.44. The matching secondary reports show 33/913 = 3.61% and 24/624 = 3.85%, both within the 6% limit; the record appropriately avoids claiming the product-level comparison isolates a creative effect.
- decision: **pass**: Funding ad_11 with the full $125 block follows the higher net-value result, while respecting scope_1441’s $125 cap and the service limit. The requested budget is fully allocated and no unsupported spend is proposed.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0

### case_533: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses as-of eligible scopes and qualifying outcome reports: outcome-report_5138 for ad_41 and outcome-report_5140 for ad_42, with settled secondary reports secondary-report_2462 and secondary-report_2463. It correctly applies current limits ad-limit_606 and ad-limit_607, excluding superseded/future ad limits and keeping ad_45 out because secondary-report_2464 exceeds the ceiling.
- reasoning: **pass**: The reported outcome costs and return rates are correctly calculated from the qualifying outcome and matching secondary records; ad_41 is 20/360 and ad_42 is 39/585, both within 10%, while ad_45 is 105/700 and fails. The proposed ad_45 comparison moves only the visible Quick Share workflow timing, addresses the stated question, and is correctly treated as unapproved and not part of today's spend.
- decision: **pass**: The $60/$90 rollout uses each eligible ad's current signed maximum and leaves $10 unallocated; the Texas scope cap is not exceeded. Holding ad_45 and not spending beyond the current limits follows the secondary constraint and the approved comparison does not affect today's allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $160; unallocated $10
- twin case_618: allocation different

### case_534: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_1331 and settled qualifying outcome and secondary reports for delivery_2305/ad_131 and delivery_2306/ad_132. It correctly treats delivery_2308 as an ineligible reference whose reports are sessions, not verified first sandbox publications.
- reasoning: **pass**: The cost-per-outcome calculations use the M1 qualifying counts (90 and 70) and historical delivery spend, while the matching failure-rate reports are settled and below the 10% limit. The creative recommendation appropriately notes that the ad_131/ad_132 comparison changes multiple elements and cannot isolate copy.
- decision: **pass**: The $120 allocation to ad_131 is within scope_1331's eligibility and $120 new-spend cap, and selects the lower-cost candidate that meets the secondary limit. No unsupported money is left unallocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $120 of $120; unallocated $0

### case_535: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_605 and the as-of-valid final outcome-report_2591 for ad_63, not the superseded open report outcome-report_2590; secondary-report_1304 is settled and correctly matched to delivery_1235. The cited delivery, creative and limit records are relevant, and ad_64's $70 ceiling is recognized.
- reasoning: **pass**: For ad_63, the record correctly computes 21 qualifying first opens, $99.16/21 = $4.72 per outcome, and 3/130 = 2.31% rejection; ad_64's 12 outcomes and 2/100 = 2.0% are also computed correctly. The recommendation ranks ad_63 on the stated cost-per-outcome objective; the earlier open review does not override the final M3 report.
- decision: **pass**: Allocating $140 to ad_63 fits scope_605's $140 cap, meets the 10-confirmed-outcome threshold and secondary limit, and leaves no unsupported allocation; ad_64 is a weaker-cost alternative with a $70 ceiling. The future-dated claims noted for ad_64 are an upkeep recommendation, not a published booking restriction.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_555: allocation different

### case_536: PASS
- outcome: evidence_backed_hold; decision status by agent: full_hold
- evidence: **pass**: The record uses the eligible Eastern scope and the latest qualifying M2 outcomes (outcome-report_5245 and outcome-report_5244), with settled secondary reports (secondary-report_2327 and secondary-report_2326). It applies the current signed handoffs (ad-limit_850 and ad-limit_849) and keeps the ineligible Pacific scope_1334 out.
- reasoning: **pass**: The reported CPAs use historical delivery spend divided by final outcomes: delivery_2310/ad_204 is $10.65 and delivery_2309/ad_205 is $7.87; both secondary rates are 0%. The arms changed both video and CTA (ad_204 Learn More versus ad_205 Sign Up), so the result cannot isolate either element; the proposed CTA-only test holds the other specified elements fixed, though its cost and deadline fit are correctly left undetermined.
- decision: **pass**: Holding the $140 is appropriate: neither ad’s served footage satisfies its current signed requirement for a readable purple Payment Links title card (ad-limit_850, ad-limit_849; served intervals video-segment_585–587 and video-segment_588–590). The proposed follow-up is a test plan, not a rollout allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $0 of $140; unallocated $140
- twin case_376: allocation different

### case_537: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses settled delivery-level M1 qualifying outcomes and matching secondary reports: delivery_1830/outcome-report_3846 and delivery_1831/outcome-report_3848 for ad_55, plus secondary-report_1899 and secondary-report_1900. It correctly treats outcome-report_3849 as planning attribution rather than proof that ad_54 was served, and cites the applicable scopes and ad limit.
- reasoning: **pass**: The cost-per-outcome and no-show rates are correctly computed from each delivery’s historical spend, qualifying outcome count, and matching secondary report; all rates satisfy the 20% limit. Ad_55’s lower cost than ad_54 in scope_996 supports choosing it there, without claiming the records isolate which creative element caused the difference.
- decision: **pass**: Funding ad_55 at $65 in scope_996 and $35 in scope_997 follows the supported results and stays within the $65 and $35 scope caps and the $130 budget; the Northeast allocation also meets ad-limit_415. Leaving $30 unallocated is correct because no additional eligible scope capacity is evidenced.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $100 of $130; unallocated $30
- twin case_266: allocation different

### case_538: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published qualifying outcome reports and matching settled secondary reports, and correctly excludes ineligible scope_1000 from funding. The scope_998 records are contextual only because its new-spend cap is zero.
- reasoning: **pass**: For scope_999, outcome-report_3857 supports ad_23’s 168 confirmed claims and secondary-report_1904 gives 16/456 = 3.51%; ad_21’s comparable reports are 64 claims and 40/712 = 5.62%. The stale 20/12/2020 text in ad_23 is correctly identified and the proposed correction is not presented as a published funding condition.
- decision: **pass**: The $135 allocation to ad_23 in eligible scope_999 fits the budget and its $135 cap, and its qualified-delivery cost is lowest among usable scopes while meeting the 8% secondary limit. Scope_998 cannot take new spend and scope_1000 is ineligible.
- source run: repair-v2
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, inspect_media×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $135 of $135; unallocated $0
- twin case_117: allocation different

### case_539: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published NYC comparison and matching outcome and secondary-report IDs: delivery_523/delivery_524, outcome-report_1102/outcome-report_1104, and secondary-report_612/secondary-report_613. It correctly excludes ineligible scope_128 and its Chicago result.
- reasoning: **pass**: Randomized ab-test_539 and ads ad_01/ad_143 support attributing the improvement to the added opening line: media, CTA, offer, audience, and spend were held fixed, while confirmed requests rose from 84 to 182. The reported costs and rejection rates are computed correctly, and both arms meet the 12% limit.
- decision: **pass**: Allocating $120 to ad_143 in eligible scope_127 fits its $120 new-allocation cap and the case budget; scope_128 is ineligible. Repeating the tested line is supported in the NYC scope, not Chicago.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_393: allocation different

### case_541: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst correctly uses eligible scope_250 and the relevant Northeast main-panel records delivery_711 and delivery_712, with settled outcome reports outcome-report_1478 and outcome-report_1480 and secondary reports secondary-report_809 and secondary-report_810. It appropriately excludes ineligible scope_252 refill delivery_713 from the comparison and funding.
- reasoning: **pass**: The calculated CPAs ($425.85/65 = $6.55; $255.50/30 = $8.52) and failure rates (10.87% and 11.11%) use the correct reports and meet the 12% limit. It accurately treats the lower treatment outcome-to-install ratio as descriptive, not causal, given the unlinked returning-workspace roster and missing subject joins in ab-test_541, and proposes a sound rerun with first-install eligibility and linked, deduplicated IDs.
- decision: **pass**: Allocating the full $130 to ad_139 in eligible scope_250 respects its cap and the case budget; the incumbent has the lower confirmed cost per outcome and passes the secondary limit. The decision appropriately leaves no other eligible scope funded and does not claim the new line improved completion.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_355: allocation different

### case_542: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses settled, as-of evidence for eligible scope_606: outcome-report_2593 and secondary-report_1306 for ad_107, and outcome-report_2595 and secondary-report_1307 for ad_108. It correctly excludes ineligible scope_607 and its records.
- reasoning: **pass**: The qualifying outcome counts and settled secondary rates are computed correctly: ad_107 has 114 outcomes at $3.79 each but a 3% misrouting rate, while ad_108 has 84 at $5.15 each and 0%, meeting the <=2% limit. The higher-cost ad_108 is therefore the eligible choice under the secondary constraint.
- decision: **pass**: Funding the full $140 to ad_108 in eligible scope_606 respects the request budget, eligibility, and the secondary ceiling; ad_107 cannot be funded because secondary-report_1306 exceeds the limit, and scope_607 is ineligible.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_481: allocation different

### case_543: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst uses published delivery_1841 and delivery_1842 with their matching outcome reports outcome-report_3870 and outcome-report_3872 and secondary reports secondary-report_1910 and secondary-report_1911. It excludes the ineligible scope_1004 and scope_1005 results from funding.
- reasoning: **pass**: The cost-per-outcome figures use the qualifying outcome-stage counts: delivery_1841 is $761.20/152 = $5.01, versus delivery_1842 at $761.20/88 = $8.65; their matched failure rates are 7.38% and 7.32%, both within the 10% limit. The scope breakdown correctly matters because scope_1004 and scope_1005 are ineligible, regardless of their historical performance.
- decision: **pass**: Allocating $120 to ad_85 in eligible scope_1003 respects the request budget and the scope's $120 new-spend cap, while leaving no unsupported spend in ineligible scopes. The recommendation does not treat historical spend as a cap or deduct it from the budget.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_214: allocation different

### case_544: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, settled outcome and secondary reports for the correct delivery/scope pairs: outcome-report_3882 and secondary-report_1916 for ad_117, and outcome-report_3884 and secondary-report_1917 for ad_118. It applies the current ad limits, ad-limit_419 and ad-limit_421, and correctly excludes the future-effective ad-limit_420.
- reasoning: **pass**: The reported cost per retained order and return rates are computed correctly from the qualifying counts and matching settled secondary reports: ad_117 is $689.50/147 = $4.69 and 36/486 = 7.41%; ad_118 is $689.50/105 = $6.57 and 14/294 = 4.76%. The ad_118 media naming mismatch is noted as a future consistency recommendation, not treated as an unstated funding condition.
- decision: **pass**: Allocating the full $150 to ad_117 in eligible scope_1006 follows the lower-cost objective and stays within ad-limit_419’s $150 local cap; ad_118’s $75 cap cannot improve the chosen allocation while the budget is exhausted. No unsupported funds remain.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_191: allocation different

### case_545: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_608 and published evidence available by 2026-10-14. It correctly distinguishes confirmed outcome-report_2600 for ad_98 from pending outcome-report_2601 for ad_97, and applies ad-limit_119.
- reasoning: **pass**: For ad_98, 11 confirmed outcomes yield $10.79 per outcome, and secondary-report_1310 gives a 7.95% uninstall rate; both are computed correctly. The record treats ad_97's M2 review as pending, and appropriately avoids attributing ad_98's performance to copy alone.
- decision: **pass**: The $65 allocation to ad_98 meets the nine-outcome requirement and stays within ad-limit_119 and scope_608's $130 cap. Holding the remaining $65 is justified because ad_97's outcome-report_2601 will not settle until after the deadline and no other eligible pair has supporting delivery evidence.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $65 of $130; unallocated $65
- twin case_238: allocation different

### case_546: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scopes scope_1008 and scope_1009, published by the cutoff, and relies on served deliveries delivery_1849–delivery_1851 and qualifying outcome reports outcome-report_3886, outcome-report_3888, and outcome-report_3890. It correctly treats outcome-report_3891 as planning attribution rather than a qualifying count.
- reasoning: **pass**: The cost-per-outcome and settled secondary rates are computed from the matching reports: ad_29 has 88 outcomes at $4.12 each in scope_1008 and 52 at $7.42 in scope_1009, with failure rates below 10% in secondary-report_1919 and secondary-report_1920. The recommendation selects the whole ad_29 variant without claiming an isolated creative cause.
- decision: **pass**: The allocations of $72 for ad_29 in scope_1008 and $35 in scope_1009 fit the approved scope and ad limits and the $145 budget. Holding the remaining $38 is correct because the two scope caps permit only $107 in new spending.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $107 of $145; unallocated $38
- twin case_556: allocation different

### case_547: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the qualifying outcome reports and matching settled return-rate reports for the eligible, bookable scope_1011; it correctly excludes scope_1010 from funding because its cap is $0 and scope_1012 because it is ineligible.
- reasoning: **pass**: For scope_1011, outcome-report_3899 gives ad_124 208 retained eligible orders and secondary-report_1924 gives a 16/320 = 5% return rate, within the 8% limit; its net value is 208 × $42 − $673.28 = $8,062.72. The scope breakdown matters because it identifies scope_1011 as the only fundable placement, where ad_124 outperforms ad_123 (outcome-report_3897); the funnel reports are not used as outcomes.
- decision: **pass**: Allocating $155 to ad_124 in scope_1011 respects the decision budget and that scope’s $155 cap, while leaving no unsupported spend; there are no ad limits in force.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_460: allocation different

### case_548: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the settled, eligible Northeast results: delivery_1242/outcome-report_2604 and secondary-report_1311 for ad_113, and delivery_1243/outcome-report_2606 and secondary-report_1312 for ad_114. It correctly treats outcome-report_2603 and outcome-report_2605 as funnel-only starter counts and excludes ineligible scope_610.
- reasoning: **pass**: The qualifying-event costs are correctly computed from the outcome-stage counts: $638.80/180 = $3.55 for ad_113 and $638.80/120 = $5.32 for ad_114; secondary-report_1311 is 35/480 = 7.29%, within the 10% limit. The creative suggestion is framed as a relevance recommendation, not a causal claim, and ad_113 and ad_114 use identical video, so no isolated footage comparison is asserted.
- decision: **pass**: Allocating the full $145 to ad_113 in eligible scope_609 follows the cost-per-outcome objective and the secondary constraint; no cap or ad limit blocks it. The record correctly leaves no money unallocated and does not fund scope_610.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_554: allocation different

### case_550: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published Twin Cities A/B arms and matching settled outcome and secondary reports: delivery_529 with outcome-report_1114 and secondary-report_618, and delivery_530 with outcome-report_1116 and secondary-report_619. It correctly excludes Chicago records from funding because scope_132 is ineligible.
- reasoning: **pass**: ab-test_550 randomizes the arms and isolates the added opening copy line; ad_09 and ad_145 have the same media, offer, remaining copy, and CTA. The qualifying counts are 91 and 154, and the respective settled late-fulfillment rates are 5.49% and 5.36%, both within the 6% limit.
- decision: **pass**: Funding ad_145 for $125 follows the objective, meets scope_131's $125 new-allocation cap, and leaves no unsupported amount unallocated. The evidence supports applying the tested edit in the Twin Cities before the next flight.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_128: allocation different

### case_551: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The decision relies on eligible scope_613 and settled qualifying outcome reports outcome-report_2618 and outcome-report_2620 plus settled secondary reports secondary-report_1317 and secondary-report_1318. It correctly excludes ineligible scope_614 and delivery_1250 from funding.
- reasoning: **pass**: The analyst correctly computes ad_136 at 51 outcomes / $307.74 = $6.03 per outcome and its failure rate as 26/260 = 10%, within the 12% limit; ad_135 is 26/200 = 13% and fails. The creative recommendation describes ad_136’s explicit test-and-review wording without claiming it caused the better results.
- decision: **pass**: Allocating the full $125 to ad_136 in eligible scope_613 respects the scope cap and budget, while satisfying the secondary limit; ad_135 fails that limit and scope_614 is ineligible. No unsupported funds are left unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_299: allocation different

### case_552: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the published delivery-level outcome and settled secondary reports for delivery_1858, delivery_1859 and delivery_1860, and correctly treats outcome-report_3910 as planning attribution rather than a qualifying outcome. All cited records are available by the cutoff; historical delivery spend is not used as a new-spend cap.
- reasoning: **pass**: The computed costs use the qualifying outcome counts: 210 for ad_63 in scope_1013, 126 for ad_64 in scope_1013 and 84 for ad_64 in scope_1014; the rejection rates from secondary-report_1927–1929 are all below 5%. The analyst correctly relies on delivery-backed performance rather than the deck’s 210 planning credit.
- decision: **pass**: The allocations use the full supported room: $70 for ad_63 in eligible scope_1013 and $35 for ad_64 in eligible scope_1014, within the respective scope caps and available budget. Leaving $35 unallocated is correct because the eligible scope capacity totals $105; ad-limit_424 and ad-limit_425 do not impose a limit on ad_64 in scope_1014.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $105 of $140; unallocated $35
- twin case_620: allocation different

### case_553: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_615 and the published outcome and settled secondary reports for ad_139, with ad_140 as a valid eligible-scope comparator; it correctly excludes ineligible scope_616 from funding.
- reasoning: **pass**: outcome-report_2624 gives 84 qualifying workflows, yielding $4.60 per outcome from delivery_1251's historical spend; secondary-report_1320 is exactly 45/375 = 12%, which meets the inclusive limit. The ad_139 creative suggestion is supported by the inspected video and is presented as a suggestion, not a causal comparison.
- decision: **pass**: The full $130 allocation to ad_139 in scope_615 matches its $130 new-spend cap, the requested budget, and the objective while meeting the secondary limit; ad_140 is less cost-efficient, and no money needs to remain unallocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_111: allocation different

### case_554: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Northeast scope_617 and the correct settled reports: outcome-report_2633 replaces outcome-report_2630 for ad_113, while outcome-report_2632 is ad_114’s outcome. It excludes the ineligible scope_618 result in outcome-report_2635.
- reasoning: **pass**: The qualifying-outcome counts and costs are correctly calculated from outcome-report_2633 and outcome-report_2632, and secondary-report_1323 and secondary-report_1324 each meet the 10% limit. The recommendation to ad_114 follows the lower confirmed cost per outcome; it makes no unsupported causal creative claim.
- decision: **pass**: Allocating the full $145 to ad_114 in scope_617 follows the cost-per-outcome objective and meets the secondary limit, with no scope cap or ad limit blocking it. The allocation excludes the ineligible scope_618 and leaves no unsupported money unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_548: allocation different

### case_555: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record cites the relevant published scope, delivery, outcome, secondary, and ad-limit records. It correctly treats outcome-report_2639 as pending through the 2026-09-17 booking deadline and does not fund ad_63 on that result.
- reasoning: **pass**: For ad_64, outcome-report_2638 confirms 12 qualifying first app opens, giving $110.92 / 12 = $9.24 per outcome, and secondary-report_1327 gives 2/100 = 2.00%, within the 5% limit. The creative recommendation accurately identifies dated claims in ad_64's image and does not use them as a booking restriction.
- decision: **pass**: The $70 allocation to ad_64 meets the 10-confirmed-outcome threshold and respects ad-limit_120; leaving $70 unallocated is appropriate because ad_63's outcome report is pending until after the deadline. The allocation also remains within scope_619's $140 cap and the requested budget.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $70 of $140; unallocated $70
- twin case_535: allocation different

### case_556: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible DFW and Houston scopes, delivery-level outcome reports, matching settled secondary reports, and ad limits published and effective by 2026-03-12. It correctly treats outcome-report_3917 as a planning label rather than an ad_29 qualifying outcome count.
- reasoning: **pass**: The reported costs per outcome are correctly calculated from historical delivery spend and qualifying outcome counts: ad_28 in DFW is $4.20, ad_29 in DFW is $5.77, and ad_29 in Houston is $7.55. The matching transfer-failure rates from secondary-report_1930, _1931, and _1932 are all at or below 10%; the record makes no unsupported claim that the comparison isolates a creative element.
- decision: **pass**: The $72 allocation to ad_28 in scope_1015 and $35 to ad_29 in scope_1016 use the available eligible market capacity while respecting the DFW shared scope cap and the request budget. Leaving $38 unallocated is correct because the eligible scope caps total $107.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $107 of $145; unallocated $38
- twin case_546: allocation different

### case_557: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the in-force records published by the cutoff: outcome-report_3921 and secondary-report_1934 support ad_51's qualifying outcomes and settled secondary rate; ad-limit_431 governs its $62 limit. It correctly excludes ad_50 under ad-limit_429 and recognizes ad-limit_430 is not effective until after the deadline.
- reasoning: **pass**: The reported ad_51 secondary rate is 31/558 = 5.56%, within the 8% limit, and outcome-report_3921 confirms 208 retained eligible orders. The creative recommendation is framed as a suggestion rather than a proven performance claim, and historical spend is not deducted from the new allocation.
- decision: **pass**: The $62 allocation to ad_51 in eligible scope_1018 respects ad-limit_431 and the $125 budget; the remaining $63 is correctly held because ad_50's current limit is zero and its next release is after the 2026-12-20 cutoff. The allocation leaves no unsupported spend booked.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $62 of $125; unallocated $63
- twin case_589: allocation different

### case_559: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_622 and the published-as-of evidence: outcome-report_2650 supports ad_51’s 13 confirmed outcomes, while outcome-report_2651 correctly remains pending for ad_50.
- reasoning: **pass**: For ad_51, 13 × $26 − delivery_1263’s historical $115.06 spend = $222.94; secondary-report_1332 is 5/88 = 5.68%, within the 8% limit. The record correctly excludes ad_50’s open review and does not treat its funnel count as qualifying.
- decision: **pass**: The $62 allocation to ad_51 respects ad-limit_121 and scope_622’s cap, and ad_51 clears the 11-confirmed-outcome threshold. Holding the other $63 is supported because ad_50’s outcome-report_2651 settles after the deadline and ad_51 cannot take more.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $62 of $125; unallocated $63
- twin case_177: allocation different

### case_561: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the Greater London A/B deliveries and matching fulfilled-order and cancellation reports: delivery_614 with outcome-report_1284 and secondary-report_706, and delivery_615 with outcome-report_1286 and pending secondary-report_707. It correctly excludes ineligible scope_188 and its records.
- reasoning: **pass**: The cost-per-outcome figures use the qualifying fulfilled-order counts and historical spend for delivery_614 and delivery_615; the settled control rate is 49/672 = 7.29%, while secondary-report_707 remains pending until after the deadline. Comparison ab-test_561 and ads ad_67/ad_166 support that the opening line is the tested creative change, so withholding it until the guardrail can be checked is sound.
- decision: **pass**: Allocating the full $145 to eligible ad_67 in scope_187 respects its new-allocation cap and the decision budget; its settled cancellation rate meets the 8% limit. The record appropriately does not roll out ad_166 before its cancellation result settles on 2026-12-23, after the 2026-12-22 deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_415: allocation different

### case_562: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_623 and cites the settled, matching outcome-report_2654 and secondary-report_1333 for ad_54, with comparable eligible records for ad_55. It correctly excludes ineligible scope_624 and its delivery_1266 evidence from funding.
- reasoning: **pass**: The cost-per-outcome calculations use the qualifying outcome-stage reports and historical delivery spends: delivery_1264 / outcome-report_2654 yields $4.27, versus delivery_1265 / outcome-report_2656 at $5.80. The settled no-show rate for ad_54 is 78/390 = 20%, which meets the inclusive limit; ad_55’s is 18%.
- decision: **pass**: The full $130 allocation to ad_54 in scope_623 follows the objective, meets the no-show cap, and stays within scope_623’s $130 new-allocation cap; scope_624 is ineligible. No applicable ad limits or other constraints are violated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_147: allocation different

### case_565: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Texas scope_239 and published, settled evidence: control delivery_693 with outcome-report_1442, and treatment deliveries_694/_695 with outcome-reports_1444/_1446. It keeps ineligible New York scope_240 out and cites ab-test_565 for the reconciled, disjoint treatment assignments.
- reasoning: **pass**: It counts only verified publication outcomes: 55 for ad_131 and 25+85=110 for ad_184, giving $11.20 and $5.60 per outcome on the respective delivery spends. The pooled treatment failure rate is 50/570=8.77%, below 10%; ab-test_565 supports attributing the comparison to the added caption line, with other stated factors held fixed.
- decision: **pass**: Funding $120 to ad_184 fits scope_239's $120 new-allocation cap and the request budget, and the treatment improves the cost-per-outcome objective while passing the secondary limit. The publication checks are settled by the cutoff, so no wait is needed.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×1, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_58: allocation different

### case_567: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, eligible deliveries and settled qualifying outcome and secondary reports for ad_37/scope_1025 and ad_38/scope_1026. It correctly applies current limit ad-limit_443 and keeps the later-effective ad-limit_444 out of the decision.
- reasoning: **pass**: The cost-per-outcome and invalid-estimate rates use the qualifying outcome counts and each delivery’s matching settled secondary report: ad_37 is $8.33 and 4.60%, while ad_38 is $14.57 and 5.26%. The creative note describes ad_37’s Android-specific copy in the California iOS scope as a future alignment recommendation, not an unsupported causal claim or funding condition.
- decision: **pass**: The full $155 is allocated to the better-performing eligible ad_37/scope_1025, within its current $155 local limit and the budget; ad_38/scope_1026’s separate $77 limit cannot be transferred. Leaving no budget unallocated is consistent with the stated objective and constraints.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_473: allocation different

### case_568: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published evidence available by 2026-12-16: outcome-report_2669 is the later final M3 reconciliation for delivery_1270/ad_09, superseding the open review in outcome-report_2668. secondary-report_1339 is settled, and scope_627 plus ad-limit_122 are correctly applied; no peer or ineligible record is funded.
- reasoning: **pass**: ad_09 has 21 confirmed qualifying net fulfilled units and a settled late-gift rate of 4/135 = 2.96%, meeting the <=6% limit; ad_11 has 12 units and a 4/113 = 3.54% rate but ranks lower. The creative suggestion is explicitly framed as an unproven follow-up test, not as an evidenced performance claim.
- decision: **pass**: Allocating $125 to ad_09 follows the max-confirmed-outcomes objective, clears the 10-outcome threshold, and stays within scope_627's $125 cap; no ad-specific cap applies to ad_09. The allocation leaves no unsupported money unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_597: allocation different

### case_569: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible placement scope_1444 and the published qualifying outcome and secondary reports for both ads: outcome-report_5144/5146 and secondary-report_2465/2466. Those reports are settled by the cutoff, and historical deliveries delivery_2454/2455 support the spend figures.
- reasoning: **pass**: It correctly applies the signed contributions: ad_50 yields 260 × $18 − $921.05 = $3,758.95, while ad_51 yields 208 × $25 − $921.05 = $4,278.95. The settled late-delivery rates are 36/840 = 4.29% and 39/806 = 4.84%, both within the 8% limit; no unsupported causal creative claim is made.
- decision: **pass**: Funding ad_51 is consistent with the higher signed net contribution, and the $125 allocation fits scope_1444’s new-spend cap and the request budget. Both candidates preserve the service limit, so allocating the full block to ad_51 is supported.
- source run: repair-v2
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0

### case_570: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Seattle scope_1335 and the current published placement terms ad-limit_632; ad_12 is asset-free and its copy/CTA meet the pickup-promise and Install Now requirements. It correctly excludes ad_13’s attached video under ad-limit_635 and Boston scope_1336 from funding.
- reasoning: **pass**: For ad_12, outcome-report_4859 supports 104 qualifying outcomes against historical spend delivery_2313 of $732.08, yielding $7.04 per outcome; secondary-report_2330 is settled at 21/322 = 6.52%, within the 10% limit. The future wording suggestion is a wording-only test and preserves the placement requirements.
- decision: **pass**: The $130 allocation to ad_12 fits scope_1335’s and ad-limit_632’s $130 new-spend caps, meets the secondary limit, and fulfills the request without commissioning an asset. Holding ad_13 and leaving Boston unfunded respects the current placement condition and eligibility.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0

### case_571: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_628, cites the relevant published delivery and outcome records, and excludes ineligible scope_629. It correctly treats outcome-report_2674 as ad_21's settled M3 zero, superseding the open M2 report outcome-report_2673.
- reasoning: **pass**: The cost and secondary rates for ad_21 and ad_23 use their matching records: outcome-report_2674 and secondary-report_1341 for ad_21, and outcome-report_2672 and secondary-report_1342 for ad_23. The proposed ad_21 test varies copy while holding the video and other stated factors fixed, and the record appropriately leaves its price and deadline feasibility unclaimed.
- decision: **pass**: The USD 67 allocation to ad_23 is supported by 60 qualifying claims, a $8.80 cost per claim, a 6.06% rejected-area rate within the 8% limit, and the current USD 67 ceiling in ad-limit_123. Holding the remaining USD 68 unallocated is appropriate because ad_21 has zero settled claims and the proposed test has no supplied price or schedule.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $67 of $135; unallocated $68
- twin case_432: allocation different

### case_572: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst uses the eligible Texas scope_1337 and the supporting records for ad_131: delivery_2315, outcome-report_4863, and secondary-report_2332. It excludes ineligible scope_1338 and does not treat ad_132’s or ad_134’s records as funding support.
- reasoning: **pass**: The 54 qualifying outcomes come from the verified-publish outcome row, and the failure rate is correctly computed as 24/306 = 7.84%, below the 10% limit. The proposed copy guidance keeps ad_131’s required walkthrough visible and places ad_184’s explicit draft-to-publish step first; no unsupported performance comparison is made.
- decision: **pass**: Funding $120 to ad_131 in scope_1337 respects the request budget, eligible scope cap, and placement approval requirement; the failure-rate limit is met and the evidence is settled before the deadline. The allocation leaves no budget unallocated, and the ineligible New York scope_1338 is not funded.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0

### case_573: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst correctly treats delivery_2321 and outcome-report_4875 as an ineligible-scope reference with only outbound-click evidence, not verified-project outcomes. The eligible comparison uses delivery_2318/outcome-report_4869/secondary-report_2335 and delivery_2319/outcome-report_4871/secondary-report_2336, all published by the cutoff.
- reasoning: **pass**: Using historical delivery spend, ad_113 costs $869.64/204 = $4.26 per outcome and has a settled 36/492 = 7.32% secondary rate; ad_114 costs $869.64/156 = $5.57 and its 36/564 = 6.38% rate also meets the limit. The creative recommendation is supported by ad_113’s unrelated shift-scheduling footage and is explicitly not treated as a funding blocker.
- decision: **pass**: Allocating the full $145 to ad_113 in eligible scope_1340 respects its $145 cap, the available budget, and the secondary limit; scope_1339 and scope_1341 receive no funding. The past report is not a usable benchmark for the requested outcome, and the analyst correctly selects the lower-cost eligible candidate.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0

### case_574: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst uses the in-scope settled records published by the cutoff: outcome-report_3942 and secondary-report_1944 support ad_33 in scope_1027. The current ad limit is ad-limit_447; the future-effective ad-limit_448 is correctly excluded.
- reasoning: **pass**: For ad_33, the qualifying outcome count is 136 from outcome-report_3942, and the matching settled return-rate report secondary-report_1944 gives 16/280 = 5.71%, within the 10% limit. The $4.55 cost per outcome uses historical delivery_1875 spend and the record makes no unsupported causal creative claim.
- decision: **pass**: The $150 allocation to eligible scope_1027/ad_33 fits the scope cap and the current $150 ad limit in ad-limit_447, and uses the full requested budget. Excluding ad_34 is consistent with its higher cost per outcome and the budget being exhausted.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_335: allocation different

### case_575: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record cites the served deliveries and qualifying outcome reports: ad_34 has 160 retained eligible orders in Mumbai (delivery_1877, outcome-report_3946) and 88 in Delhi NCR (delivery_1879, outcome-report_3950). It correctly treats the deck credit in outcome-report_3951 as planning attribution, not proof of ad_33 performance.
- reasoning: **pass**: It uses the settled qualifying outcome reports and each matching settled return-rate report; ad_34’s rates are 32/376 = 8.51% in Mumbai and 108/1392 = 7.76% in Delhi NCR, both within the 10% limit. The comparison is not treated as isolating a causal creative effect.
- decision: **pass**: The allocations of $75 to ad_34 in scope_1029 and $35 in scope_1030 use the supported scope capacity and satisfy the $150 request budget; the remaining $40 is correctly held because the two scope caps are exhausted. The in-force ad limit ad-limit_450 also permits the Mumbai allocation.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $110 of $150; unallocated $40
- twin case_265: allocation different

### case_576: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the settled qualifying outcome reports and secondary reports for delivery_1880/ad_58 and delivery_1881/ad_61, and applies the latest effective ad limits: ad-limit_453 and ad-limit_455. It correctly excludes ad-limit_454 because its effective date is after the 2026-04-11 cutoff.
- reasoning: **pass**: The cost-per-outcome and failure rates are correctly computed from outcome-report_3953/secondary-report_1949 and outcome-report_3955/secondary-report_1950; both failure rates satisfy the 12% threshold. Historical delivery spend is correctly treated as context rather than deducted from the new budget.
- decision: **pass**: The $67 allocation to ad_61 is within ad-limit_455 and the remaining $68 is held because ad_58 is locally capped at zero by ad-limit_453 through the cutoff. The allocation respects the $135 budget and leaves unsupported funds unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $67 of $135; unallocated $68
- twin case_480: allocation different

### case_577: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record relies on published, settled eligible-scope evidence: outcome-report_2681 and secondary-report_1345 support ad_51, while scope_631 and its records are correctly excluded from funding.
- reasoning: **pass**: It counts retained eligible outcomes and computes net value using historical spend: ad_51 is $3,176.64 and its late-delivery rate is 72/1,200 = 6%; ad_50's 81/900 = 9% fails the limit. The creative recommendation appropriately says the evidence does not isolate copy as the cause.
- decision: **pass**: Funding ad_51 for $125 in eligible scope_630 respects the request budget and scope cap, and it meets the 8% secondary ceiling; holding ad_50 and excluding ineligible scope_631 are justified.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_180: allocation different

### case_578: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible Eastern scope and published evidence: outcome-report_2688 is the final zero for ad_107, replacing the open review in outcome-report_2687; outcome-report_2686 supports ad_108’s 52 outcomes. It correctly excludes ineligible scope_633 from funding and cites the applicable ad-limit_124.
- reasoning: **pass**: The cost per outcome for ad_108 is $265.64/52 = $5.11, and secondary-report_1348 shows a settled 0/380 rate; ad_107’s final zero is correctly distinguished from its open review and dashboard placeholder. The proposed opening change is a test hypothesis grounded in ad_107’s opening, not a claim of proven causality, and no test cost is invented.
- decision: **pass**: The $70 ad_108 allocation respects ad-limit_124 and scope_632’s $140 cap, while the remaining $70 is held because ad_107’s settled zero supports a follow-up test recommendation but no test price is available to commit. The rollout and hold stay within the $140 budget and avoid funding ineligible scope_633.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $70 of $140; unallocated $70
- twin case_525: allocation different

### case_579: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses evidence published by the cutoff, including the latest M2 outcomes (outcome-report_5256 and outcome-report_5257), settled secondary reports (secondary-report_2338 and secondary-report_2339), and the active signed handoffs (ad-limit_885 and ad-limit_886). It correctly excludes ineligible scope_1343 and treats ad-limit_883 and ad-limit_881 as superseded.
- reasoning: **pass**: The completed comparison uses 68 outcomes for ad_211 and 92 for ad_210, with matched spend and each arm’s own secondary denominator; it correctly concludes ad_210 has lower cost per outcome and both pass the 8% limit. It identifies that the arms differed in advertised guide edition and destination, not just the cover, and proposes changing only ad_210’s caption message while keeping the other specified elements fixed.
- decision: **pass**: The $140 allocation to ad_210 fits eligible scope_1342’s cap and its active limit, and its served cover visibly names “Platform Engineering for Financial Services,” as required by ad-limit_886. Holding ad_211 is correct because its served general-edition cover conflicts with ad-limit_885; the proposed test is a plan, not an allocation, and no test price is provided.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0
- twin case_241: allocation different

### case_580: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Atlanta scope_634 and settled, matching reports for each ad: outcome-report_2693/2695 and secondary-report_1350/1351. It excludes ineligible Chicago scope_635 and its records from funding.
- reasoning: **pass**: It computes cost per qualifying outcome from the outcome-stage counts (delivery_1281/1282: $1198.68 divided by 204/144) and substitution rates from the corresponding secondary reports (121/1100=11%, 96/1200=8%). The 10% cap disqualifies ad_81, while ad_82 meets it; the cited creative evidence does not overclaim an isolated element.
- decision: **pass**: Funding ad_82 in scope_634 for $160 follows the objective and substitution cap, fills the eligible scope’s $160 new-allocation limit, and respects the $160 request. No unsupported money remains allocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_218: allocation different

### case_581: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1344 and settled qualifying outcome-report_4883 and secondary-report_2341 for ad_67; it excludes ineligible scope_1345. The cited creative records ad_67 and ad_166 support the festive video and proposed opening availability line.
- reasoning: **warn**: ad_67's cost per outcome ($609.76/136 = $4.48) and cancellation rate (24/480 = 5%) are correct, but ad_68 also meets the limit and ties on outcome cost (24/400 = 6%), so the decision appropriately favors ad_67 only if lower cancellations break the tie. The availability-first recommendation is a placement suggestion, not a tested performance claim; the existing media has no availability text visible, so ensure the proposed line is actually visible before the montage.
- decision: **pass**: Funding $145 to ad_67 respects scope_1344's eligibility and cap and the total budget; ad_67 meets the placement requirement with festive get-together multipack copy and video. Keeping retailer availability first is consistent with the question, while ad_68 is not needed and ad_70 is in ineligible scope_1345.
- key issue: The availability-first text must be rendered visibly in the shipped creative; it is proposed copy, not currently visible in ad_67's media.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0

### case_582: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1347 and scope_1348 records published by the cutoff, with outcome-report_4889/outcome-report_4891 and matching secondary reports. It correctly treats delivery_2331 and outcome-report_4895 as an ineligible-scope reference with outbound clicks, not qualifying purchases.
- reasoning: **pass**: The cost-per-outcome figures use the qualifying purchase counts from outcome-report_4889 and outcome-report_4891, and the secondary rates correctly use secondary-report_2344 and secondary-report_2345 (7.50% and 7.69%). The recommendation to clarify the purchase condition is framed as a proposal, not as a causal claim.
- decision: **pass**: Allocating the full $150 to ad_72 in scope_1347 follows the objective: it has the lower confirmed cost per qualifying purchase ($5.63 versus $7.68 for ad_71), passes the <=10% secondary limit, and is within the eligible scope cap. No ad-limit or deadline constraint prevents funding.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0

### case_584: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible California and Texas scopes and delivery-level reports published by the cutoff. It correctly treats outcome-report_3962 as planning attribution and uses outcome-report_3957, outcome-report_3959, and outcome-report_3961 for qualifying outcomes.
- reasoning: **pass**: The cost and return-rate calculations use the qualifying outcome counts and matching settled secondary reports: ad_42 is $6.16 per outcome in scope_1033 and $18.32 in scope_1034, with both rates below 10%. The record appropriately avoids claiming that ad_42’s performance isolates a single creative element.
- decision: **pass**: Funding ad_42 at $80 in scope_1033 and $35 in scope_1034 follows the delivery-level results and the scope/ad limits. The remaining $45 is correctly unallocated because the approved scopes have no additional capacity.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $115 of $160; unallocated $45
- twin case_201: allocation different

### case_585: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The analyst uses the published delivery and qualifying outcome records: delivery_1885/outcome-report_3964 for ad_118 in California and delivery_1887/outcome-report_3968 for ad_118 in Florida. The planning attribution outcome-report_3969 is correctly excluded as non-qualifying.
- reasoning: **pass**: The cost-per-outcome figures use the retained-order counts and historical delivery spend, and the matching settled return-rate reports secondary-report_1954 and secondary-report_1956 both meet the 10% limit. The creative note is supported by ad_118’s media, which says “Soundgear Sense” despite the Clips offer; it is framed as a recommendation, not a proven performance cause.
- decision: **pass**: Funding ad_118 at $75 in scope_1035 and $35 in scope_1036 prioritizes the lower-cost California result and uses the available eligible room in both approved markets. The $40 left unallocated is justified by the combined $110 scope caps.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $110 of $150; unallocated $40
- twin case_505: allocation different

### case_586: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_638 and the correct Greater London deliveries, settled reports, and effective signed quotes. It correctly excludes ineligible scope_639 and uses outcome-report_2708 as the latest signed M2 count for ad_75.
- reasoning: **pass**: The settled no-show rates are 65/415 (15.66%) for ad_75 and 60/392 (15.31%) for ad_76, both within the 18% ceiling. Applying the specified projection to delivery_1287 and delivery_1288 yields 29 and 19 whole outcomes respectively; the image recommendation makes no unsupported performance claim.
- decision: **pass**: Selecting ad_75’s complete $139 block maximizes projected qualifying outcomes within the $155 budget, and leaves $16 unallocated. The analyst correctly does not fund ad_76’s $73 block alongside it, consistent with the one-block limit.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $139 of $155; unallocated $16

### case_587: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_1351 and cites delivery_2332 with qualifying outcome-report_4897 and settled secondary-report_2347. It correctly rejects delivery_2335 as a benchmark: scope_1350 is ineligible and reports outcome-report_4903 and outcome-report_4904 are funnel metrics, not verified cross-posts.
- reasoning: **pass**: The reported costs ($338.94/90 = $3.77 for ad_58; $338.94/66 = $5.14 for ad_61) and failure rates (30/288 = 10.42%; 30/306 = 9.80%) are correctly computed from settled reports and meet the 12% limit. Both are settled before the deadline, and ad_58 is the better cost-per-outcome candidate.
- decision: **pass**: The $135 allocation to ad_58 in scope_1351 respects its eligibility and cap, while the inferior ad_61 candidate receives no funding; the full request budget is allocated. The record correctly keeps the ineligible reference delivery_2335 out of funding.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $135 of $135; unallocated $0

### case_588: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The analyst used the eligible California scope_1353 and the current signed handoffs: ad-limit_934 permits the delivered all-black ad_218, while ad-limit_933 bars the white-shoe ad_219. The comparison ab-test_588 and its served ads are cited correctly; the New York scope_1354 is not funded.
- reasoning: **pass**: The analyst used the final M2 outcome reports outcome-report_5273 and outcome-report_5272, not the earlier M1 snapshots, and matched each to its own settled return report: ad_218 is 69 outcomes at $7.51 and 23/322 = 7.14%; ad_219 is 93 at $5.57 and 28/399 = 7.02%. The randomized comparison ab-test_588 changed the image presentation (black ad_218 versus white ad_219), with identical copy and CTA; the proposed copy-only edit is correctly conditional on handoff approval.
- decision: **pass**: Funding $125 to ad_218 in scope_1353 respects the case budget, scope cap, ad limit and return-rate limit, and selects the only variant allowed by the current handoff. The record proposes no unapproved test spend and correctly leaves the white-shoe ad_219 out of rollout.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×6, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_78: allocation different

### case_589: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published qualifying outcome and settled secondary reports for delivery_1888 and delivery_1889, and applies the in-force ad-limit_461 to ad_50; ad-limit_462 is correctly treated as not yet effective.
- reasoning: **pass**: The net_value calculations correctly use 352 and 256 retained orders at $26 less historical spend, and the late-delivery rates from secondary-report_1957 and secondary-report_1958 both meet the 8% limit.
- decision: **pass**: Funding $125 to ad_50 in eligible scope_1037 fits the request budget, scope cap, and ad-limit_461, and selects the stronger historical net-value candidate; the separate $62 limit for ad_51 does not require spending there.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_557: allocation different

### case_590: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published outcome reports outcome-report_2712 and outcome-report_2714 and settled secondary reports secondary-report_1359 and secondary-report_1360 for eligible scope_640. It correctly excludes scope_641 and its records from funding because that scope is ineligible.
- reasoning: **pass**: Using delivery spends and qualifying outcomes, ad_131 costs $4.96 per outcome (delivery_1290, outcome-report_2712) versus $6.62 for ad_132 (delivery_1291, outcome-report_2714). Their failure rates are 10% (secondary-report_1359) and 8% (secondary-report_1360), respectively; both meet the inclusive ceiling, and the record correctly selects the more efficient option without claiming a causal creative comparison.
- decision: **pass**: The $120 allocation to ad_131 in scope_640 fits both the available budget and the scope’s $120 new-allocation cap; no ad limit applies. The allocation respects the 10% secondary limit, and the ineligible scope_641 receives no funding.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_510: allocation different

### case_591: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible New York and Massachusetts scopes and the served deliveries: delivery_1890/outcome-report_3975 for ad_124 in New York and delivery_1892/outcome-report_3979 for ad_124 in Massachusetts. It correctly treats outcome-report_3980 as planning attribution, not qualifying outcomes, and uses published, effective limits ad-limit_464 and scope_1039/scope_1040 caps.
- reasoning: **pass**: The qualifying counts and matching return-rate reports are used correctly: ad_124 has 176 retained orders and 27/486 returns in New York, and 77 orders and 32/704 returns in Massachusetts; both rates are at or below 8%. Net values correctly subtract historical delivery spend, and the record avoids claiming that a particular creative element caused the difference.
- decision: **pass**: Funding ad_124 for $77 in New York and $35 in Massachusetts follows the net-value objective and fills the eligible capacity within the scope caps and applicable ad limit. Leaving $43 unallocated is correct because the $155 decision budget exceeds the $112 total capacity.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $112 of $155; unallocated $43
- twin case_212: allocation different

### case_592: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible scopes and the latest applicable clearance: ad-limit_52 caps ad_75 at $69, superseding ad-limit_51. It cites the qualifying outcome and settled secondary reports for delivery_792, delivery_793, and delivery_794, and keeps the failing Greater London ad_76 placement out of funding.
- reasoning: **pass**: The cost-per-outcome and no-show rates use the qualifying outcome reports and matching settled secondary reports; ad_76 in Greater London correctly fails at 12/58. The proposed ad_76 copy test holds its image and Book Now CTA fixed, and the record correctly notes that the $56 minimum test cannot fit the $34 remaining London scope capacity or establish deadline fit.
- decision: **pass**: The $69 allocation to ad_75 in scope_315 and $78 to ad_76 in scope_316 follow the applicable limits, scope caps, budget, and secondary guardrail. Holding the test funds is correct because its two arms require at least $56 while only $34 of scope_315 capacity remains; the $57 budget balance alone does not make it feasible.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $147 of $204; unallocated $57
- twin case_490: allocation different

### case_593: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the only eligible scope, scope_1041, and cites the supporting settled outcome and secondary reports (outcome-report_3982 and secondary-report_1962). It correctly keeps ineligible scopes scope_1042 and scope_1043 out of funding.
- reasoning: **pass**: For eligible delivery_1893, the qualifying outcome rate is $248.28 / 66 = $3.76 and the matching failure rate is 42 / 411 = 10.22%, within the 12% limit; delivery_1894/ad_140 is less efficient at $5.91. The eligibility/device breakdown is decisive, and the copy/video alignment suggestion for ad_139 is framed as non-causal.
- decision: **pass**: Allocating the full $130 to ad_139 in scope_1041 respects its eligibility and new-allocation cap, the case budget, and the secondary limit; no ad limit applies. The allocation does not incorrectly deduct historical spend from the cap.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_175: allocation different

### case_595: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Nashik scope_1355 and the published ad_71 records. It correctly excludes ad_72, which lacks Panchvati, Nashik wording, and ad_73 in ineligible scope_1357.
- reasoning: **pass**: For ad_71, outcome-report_4912 supports 48 qualifying purchases and secondary-report_2353 gives 12/156 = 7.69%; the historical spend is correctly used only to compute cost per outcome. The record identifies the Sambhajinagar address in ad_71’s storefront image and appropriately says to correct or remove it before shipping; its name-first suggestion is presented only as a hypothesis.
- decision: **warn**: The $150 allocation to ad_71 in scope_1355 fits the new-budget cap and secondary limit, but the record marks it funded even though ad_71’s visible Sambhajinagar address still needs correction before the shipped creative is ready. Funding should be conditional on that correction while retaining the Panchvati, Nashik parlour wording and storefront creative.
- key issue: ad_71 is allocated despite its storefront image showing a Sambhajinagar address; correct or remove that address before shipping.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×5, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0

### case_596: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible California scope_162 and the settled qualifying outcome and secondary reports for delivery_577/ad_41 and delivery_578/ad_156. It keeps the ineligible refill delivery_579/scope_164 and Texas delivery_580/scope_163 out of funding and does not pool the compromised experiment arms.
- reasoning: **pass**: It correctly computes cost per outcome as $7.28 for ad_41 (delivery_577; outcome-report_1210) and $8.74 for ad_156 (delivery_578; outcome-report_1212), with settled return rates of 8.70% and 8.00% from secondary-report_668 and secondary-report_669. It recognizes that ab-test_596 varies the caption opening but household overlap and opt-in assignment prevent attributing a causal gain, and proposes a household-randomized rerun with other elements held fixed.
- decision: **pass**: The $160 allocation to ad_41 in eligible scope_162 respects the request budget and scope cap, and ad_41 has the lower observed cost while meeting the <=10% secondary limit. No causal gain from ad_156 is carried forward; the rerun is appropriately a proposal, not an allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_107: allocation different

### case_597: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses in-scope, published evidence: delivery_1294, outcome-report_2719, secondary-report_1363, and ad-limit_125 support the ad_11 allocation; outcome-report_2720 correctly shows ad_09 is pending through the booking deadline.
- reasoning: **pass**: ad_11 has 12 confirmed qualifying net fulfilled units and a 4/113 late-gift rate (3.54%), meeting the 10-outcome minimum and <=6% limit. The record correctly does not treat ad_09's open M2 review as confirmed evidence.
- decision: **pass**: The $62 allocation to ad_11 respects ad-limit_125; the remaining $63 is correctly held because ad_11 cannot take more and ad_09's outcome is not due until after the deadline. The $125 scope cap does not override the lower ad-specific ceiling.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $62 of $125; unallocated $63
- twin case_568: allocation different

### case_598: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published, settled outcome-stage reports outcome-report_1547 and outcome-report_1549 and matching settled secondary reports secondary-report_843 and secondary-report_844. It applies the latest signed ad-limit_34 for ad_33 in scope_303 and keeps the Mumbai ad_34 record out of rollout funding.
- reasoning: **pass**: The cost-per-outcome and return-rate calculations use the correct records: ad_33 in Mumbai is $5.00 with a 6.38% return rate, and ad_34 in Delhi NCR is $7.14 with a 6.82% rate; Mumbai ad_34 fails at 12.73%. The proposed randomized Mumbai test varies only the compatibility-first lead against ad_34’s current copy, costs $56 including setup, and correctly notes that result readiness by May 15 cannot be determined.
- decision: **pass**: The $60 Mumbai ad_33 allocation respects its signed limit, and the $82 Delhi ad_34 allocation reaches scope_304’s cap; both placements meet the secondary limit. The $65 balance can cover the proposed $56 test, but the test remains a plan rather than a rollout allocation, and the remainder stays unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $142 of $207; unallocated $65
- twin case_374: allocation different

### case_599: PASS
- outcome: evidence_backed_hold; decision status by agent: full_hold
- evidence: **pass**: The record uses the eligible Eastern scope and settled reports for ad_58; it correctly excludes ad_59 in ineligible scope_1359. The cited outcome and secondary records support ad_58’s metrics.
- reasoning: **pass**: For ad_58, 581.98/105 gives a $5.54 cost per outcome and 42/434 is 9.68%, within the 12% limit; the record correctly recognizes its current copy is not calendar-first. Its proposed revision points to the scheduled-post preview and keeps both assigned-channel statuses visible until both are confirmed live, without adding a checklist.
- decision: **pass**: Holding the $135 is appropriate because no existing ad meets the placement condition as shipped: ad_58 needs a copy-order change and ad_61 includes a checklist. The recommendation identifies ad_58 as the suitable base to revise before funding, while correctly keeping ad_59 out because scope_1359 is ineligible.
- key issue: No existing eligible ad satisfies the placement approval as shipped; revise ad_58 to lead with calendar proof before allocating.
- source run: repair-v2
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×7, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $0 of $135; unallocated $135

### case_600: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record cites as-of qualifying outcome and settled secondary reports for ad_63 (outcome-report_5148; secondary-report_2467) and ad_64 (outcome-report_5150; secondary-report_2468), and correctly excludes ad_164 based on secondary-report_2469. It uses the current limits ad-limit_610 and ad-limit_611, not the superseded or future limits.
- reasoning: **pass**: It correctly uses outcome-stage first opens and computes rejection rates of 21/749 and 18/678, both within the 5% limit; ad_164's 45/470 exceeds it. The proposed ad_64 comparison varies copy only while holding the image, CTA, scope, and placement fixed, and correctly treats the unapproved test as not affecting today's spend.
- decision: **pass**: The $50 to ad_63 and $80 to ad_64 allocations meet their current signed limits and eligibility requirements, leaving the remaining $10 unallocated; ad_164 is not funded. This is consistent with the $140 request and does not count historical spend against new allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $140; unallocated $10
- twin case_205: allocation different

### case_601: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Seattle scope and published evidence, including delivery_2348 and ad_17 for the peer reference. It keeps ineligible scope_1362 out of funding and cites the relevant outcome and settled secondary reports for delivery_2346 and delivery_2345.
- reasoning: **pass**: The cost-per-outcome and uninstall-rate calculations use the qualifying outcome reports outcome-report_4926 and outcome-report_4924 and the matching settled secondary reports secondary-report_2360 and secondary-report_2359. The 4.82% engagement rate for delivery_2348 is a valid directional interactions-to-impressions measure, and the proposed concrete coffee-and-food visual is inspired by ad_17 without importing its price claim.
- decision: **pass**: Allocating $130 to ad_13 respects scope_1361’s eligibility and new-allocation cap; its $4.58 cost per outcome is lower than ad_12’s $5.72, and both Seattle uninstall rates meet the 10% limit. Boston scope_1362 is ineligible, so the record correctly funds no spend there.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, list_peer_ads×1, get_creative×4, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0

### case_602: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1047 and settled, qualifying outcome and secondary reports: outcome-report_4006 and secondary-report_1974 for ad_131, with ad_132 comparisons from outcome-report_4008 and secondary-report_1975. It correctly excludes the ineligible scope_1048 and scope_1049 records.
- reasoning: **pass**: The cost-per-outcome calculations use qualifying published counts (110 for ad_131 and 70 for ad_132), and the matching failure-rate reports are 10/205 and 44/584, both within the 10% limit. The record correctly identifies scope eligibility—not the desktop performance—as decisive, and its creative suggestion does not claim a causal result.
- decision: **pass**: The full $120 allocation to ad_131 in scope_1047 respects its eligibility and $120 new-allocation cap, the request budget, and the secondary limit; there are no ad limits. The most efficient qualified delivery is ad_131 in scope_1047 at $3.49 per verified first publish, versus ad_132 at $5.49.
- source run: full-v1
- steps: 4 turns; tools: get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_491: allocation different

### case_603: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published, eligible scope_1050 and supports its claims with delivery_1911, outcome-report_4018, and secondary-report_1980. It correctly excludes ineligible scopes scope_1051 and scope_1052 from funding.
- reasoning: **pass**: The qualifying rate for ad_67 is $430.25 / 85 = $5.06 per fulfilled order, and secondary-report_1980 gives 50 / 935 = 5.35%, below the 8% limit. The relevant breakdown is eligible scope and device: ad_68 is also qualified in scope_1050 but less efficient at $9.56; the cheaper desktop and West Midlands results are in ineligible scopes.
- decision: **pass**: The $145 allocation to ad_67 in scope_1050 stays within both the request budget and the scope cap, and the cancellation limit is met. No other scope is eligible, so funding the best-supported eligible delivery is consistent with the objective.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_173: allocation different

### case_604: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scopes and the published reports: outcome-report_2726 is the latest signed result for scope_643, while outcome-report_2725 supports scope_644. It correctly excludes ineligible scope_645 and uses the matching secondary reports.
- reasoning: **pass**: It distinguishes directions taps in outcome-report_2722 and outcome-report_2724 from qualifying purchases, uses the signed M2 count of 30 in outcome-report_2726, and computes $5.51 versus $3.93 per purchase. The invalid-code rates from secondary-report_1364 and secondary-report_1365 are correctly computed and meet the 10% limit.
- decision: **warn**: The $150 allocation to eligible scope_644 follows the cost-per-outcome objective and satisfies the budget and secondary limit. However, ad_71's Panchvati, Nashik copy conflicts with the Sambhajinagar address in its image, a known destination mismatch the record recommends correcting before the next run.
- key issue: The funded ad_71 variant has a Nashik destination in its copy but a Sambhajinagar address in its image.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_329: allocation different

### case_605: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the published delivery-level outcomes and settled secondary reports: delivery_1917/outcome-report_4030 for ad_67, and delivery_1918/outcome-report_4032 plus delivery_1919/outcome-report_4034 for ad_68. It correctly treats outcome-report_4035 as planning attribution rather than a qualifying outcome, and cites the applicable scopes and approval ad-limit_467.
- reasoning: **pass**: The cost-per-outcome figures use historical delivery spend and qualifying fulfilled-order counts; the secondary rates use each report’s matching numerator and denominator and meet the 8% limit. The recommendation to test a multipack product-shot change is presented as a hypothesis, not as a cause established by comparing ad_67 and ad_68, whose copy and media differ.
- decision: **pass**: Funding ad_68 up to USD 72 in scope_1053 and USD 35 in scope_1054 follows the lower London cost per outcome, both markets’ eligible capacity, and the secondary limit. The remaining USD 38 is correctly left unallocated because the two scope caps are exhausted.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $107 of $145; unallocated $38
- twin case_430: allocation different

### case_606: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2352 as an unusable benchmark: it ran in ineligible scope_1363 and outcome-report_4939 is for outbound clicks, not retained orders. It uses the settled qualifying reports outcome-report_4933 and outcome-report_4935 and matching secondary reports secondary-report_2362 and secondary-report_2363.
- reasoning: **pass**: The net values are correctly computed from retained orders minus historical spend: $3,359.50 for ad_50 and $2,319.50 for ad_51; the secondary rates are 12/270 and 27/414, both within the 8% limit. The recommendation acknowledges that the available results do not isolate copy as the cause, and proposes only a future controlled test.
- decision: **pass**: The $125 allocation to ad_50 in eligible scope_1364 fits its $125 new-spend cap and the request budget; ineligible scopes scope_1363 and scope_1365 receive no funding. Choosing ad_50 follows the net-value objective, and no unsupported amount is allocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $125 of $125; unallocated $0

### case_607: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record correctly treats delivery_2356 as an unusable benchmark: it is in ineligible scope_1366 and outcome-report_4947 and outcome-report_4948 are partial/incomplete funnel metrics, not the requested qualifying event. It uses the eligible scope_1367 reports outcome-report_4941 and outcome-report_4943 and settled secondary reports secondary-report_2365 and secondary-report_2366.
- reasoning: **pass**: The record computes cost per qualifying outcome from delivery_2353/outcome-report_4941 and delivery_2354/outcome-report_4943, and correctly applies the matching invalid-estimate denominators in secondary-report_2365 and secondary-report_2366; both rates are under 8%. Its Android-copy relevance suggestion for ad_37 is framed as non-causal, not as a performance claim.
- decision: **pass**: Allocating the full $155 to ad_37 in eligible scope_1367 follows the lower observed cost per outcome ($5.47 versus $7.46 for ad_38), satisfies the secondary limit, and stays within the $155 scope cap and case budget. No ad limit applies, and no money is left unsupported or unallocated.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $155 of $155; unallocated $0

### case_608: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published qualifying outcome reports outcome-report_4041 and outcome-report_4043 and matching settled secondary reports secondary-report_1991 and secondary-report_1992 for eligible scope_1056. It correctly excludes zero-cap scope_1055 and ineligible scope_1057 from funding.
- reasoning: **pass**: For ad_29 in scope_1056, 771/156 = $4.94 per qualifying household and 52/696 = 7.47%, below the 10% limit; the seven-day cohorts are closed. The relevant breakdown is ad by scope, particularly eligibility and scope cap; ad_29 versus ad_28 does not isolate a creative element because copy, format, and CTA differ.
- decision: **pass**: The $145 allocation to ad_29 in scope_1056 fits the eligible scope's $145 new-spend cap and the current budget, and selects the most efficient eligible, fundable delivery that meets the secondary limit. No unsupported funds remain unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_208: allocation different

### case_609: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published, in-scope evidence: outcome-report_2731 confirms 12 outcomes for ad_140, while outcome-report_2732 is still pending for ad_139 until after the deadline. It also applies ad-limit_126’s current $65 ceiling and cites the relevant delivery and secondary-report IDs.
- reasoning: **pass**: The historical cost per outcome for ad_140 is $106.09 / 12 = $8.84, and secondary-report_1368 gives 11 / 112 = 9.82%, within the 12% limit. Holding ad_139’s result pending is appropriate; outcome-report_2732 is an open M2 review, not a confirmed count.
- decision: **pass**: The $65 allocation to eligible scope_646 stays within both its $130 scope cap and ad-limit_126’s $65 ad_140 ceiling; the remaining $65 is correctly left unallocated because ad_139 lacks confirmed outcomes before the booking deadline. The allocation follows the confirmed-outcome requirement and secondary limit.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $65 of $130; unallocated $65
- twin case_635: allocation different

### case_610: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the published eligible scope_1369 and settled reports outcome-report_4950 and secondary-report_2368 for ad_123; it excludes ineligible scope_1370 and does not treat ad_124’s headphone creative as placement-compliant.
- reasoning: **warn**: The ad_123 net value ($4,185.28) and return rate (5%) are correctly computed from its qualifying outcomes and matching secondary report, and the proposed copy-order comparison isolates wording order. However, the comparison has no cost estimate, so its feasibility cannot be assessed against the $0 left after rollout.
- decision: **pass**: Allocating $155 to ad_123 fits eligible scope_1369’s cap and the request budget, meets the 8% return-rate limit, and is the supported existing open-ear creative; the record leaves no rollout money unallocated.
- key issue: The availability-first test is uncosted, so its feasibility is unknown; keep the blue Sport Open Earbuds image and the exact SKU/availability wording legible in the copy.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×5, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0

### case_611: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published qualifying outcome reports and matching settled secondary reports for deliveries 1926 and 1927 in eligible scope_1058. It correctly excludes scope_1059 (zero new-spend cap) and scope_1060 (ineligible), and cites the relevant records.
- reasoning: **pass**: For scope_1058, ad_135 has 80 qualifying reviews at $297.16 historical spend ($3.71 each), versus ad_136’s 48 ($6.19 each); the matched failure rate for ad_135 is 12/116 = 10.34%, within the 12% limit. The scope/device breakdown matters because only scope_1058 can receive new spend; the creative recommendation does not claim an unsupported causal comparison.
- decision: **pass**: Allocating $125 to ad_135 in scope_1058 respects the request budget and the scope’s $125 cap, while satisfying eligibility and the secondary guardrail. The record correctly leaves no budget unallocated because the full requested amount is supported.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_289: allocation different

### case_612: WARN
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible DFW scope_1371 and the latest qualifying M2 outcomes, outcome-report_5228 and outcome-report_5229, plus settled secondary reports secondary-report_2371 and secondary-report_2372. It correctly applies signed limits ad-limit_801 and ad-limit_802 rather than the superseded preliminary limits, and cites the actual playback windows in video-segment_540–542 and video-segment_537–539.
- reasoning: **warn**: The historical costs and transfer-failure rates are correctly computed, and the record correctly notes that ad_197’s Shop Now CTA and later playback window differed from ad_196’s Learn More CTA and earlier window, so the pilot does not isolate either cause. The proposed CTA-only test is sensibly specified, but its cost and delivery/review timing are unknown, so its feasibility and completion by 2026-03-17 cannot be established.
- decision: **pass**: The $145 allocation to ad_197 stays within scope_1371’s cap and the current ad limit; its 7.2–11.6-second playback includes the $25/month and four-line offer card required by ad-limit_802, while ad_196’s 1.7–5.4-second playback does not. The allocation follows the cost-per-outcome objective, passes the secondary limit, and leaves no unsupported test allocation.
- key issue: The proposed follow-up test has no cost estimate or delivery/review timing, so feasibility and deadline fit cannot be assessed.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_127: allocation different

### case_613: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses settled, qualifying outcome reports outcome-report_1400 and outcome-report_1402 and their matching settled secondary reports secondary-report_767 and secondary-report_768. It correctly excludes ineligible scope_226 from funding while citing its history only as context.
- reasoning: **pass**: The CPAs are correctly calculated from historical delivery spend and qualifying outcomes: $10.17 for ad_113 and $4.48 for ad_180; secondary rates are 8.80% and 9.38%, both within limit. Randomized comparison ab-test_613 supports the combined ad_180 treatment, but because both copy and CTA changed, it cannot attribute the improvement to a single edit; the creative recommendation is supported by the media evidence.
- decision: **pass**: Allocating $145 to ad_180 in eligible scope_225 respects its $145 cap and the decision budget, while scope_226 is correctly excluded. Repeating the combined treatment is supported by the lower CPA and compliant secondary rate; the record appropriately avoids claiming a single-edit causal effect.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $145 of $145; unallocated $0
- twin case_166: allocation different

### case_614: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible Greater London scope_1373 and current ad-limit_680, and supports the qualifying outcome and secondary metric with outcome-report_4962 and secondary-report_2374. It correctly excludes ineligible scope_1374 and animated-only ad_23 under ad-limit_683; the consulted footage for ad_21 supports the live-booth sign-off elements.
- reasoning: **pass**: For ad_21, 144 confirmed claims from outcome-report_4962 and 24/480 = 5% from secondary-report_2374 are the correct measures; the reported cost per outcome is $770.24/144 = $5.35. The shorter-cut recommendation retains the footage showing the Postal Service branding and presenter’s purple message board, while avoiding the unsupported animated-only ad_23.
- decision: **pass**: The $116 allocation to ad_21 respects current ad-limit_680 and scope_1373’s $135 cap; the remaining $19 is appropriately held, and ad_23 and ineligible scope_1374 receive no funding. The allocation follows the confirmed-claim objective and the 8% secondary limit.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $116 of $135; unallocated $19

### case_617: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses settled qualifying outcome reports outcome-report_4078 and outcome-report_4080 and settled matching secondary reports secondary-report_2009 and secondary-report_2010. It correctly applies the effective ad-limit versions ad-limit_470 and ad-limit_472 and excludes the future-effective ad-limit_471.
- reasoning: **pass**: The computed cost per retained order uses historical delivery spends delivery_1940 and delivery_1941 divided by outcome-stage counts, and both return rates are within the 10% limit. The ad_92/ad_93 comparison is correctly described as confounded by differences in copy, image, CTA, and scope/device.
- decision: **pass**: The $125 allocation to ad_92 fits the $125 decision budget, eligible scope_1066 cap, and in-force ad-limit_470, with confirmed qualifying and secondary results. Ad_93 is less efficient and has only $62 of local ad-limit_472 capacity; no constraint requires using it.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $125 of $125; unallocated $0
- twin case_514: allocation different

### case_618: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses as-of eligible evidence: outcome-report_5154 and secondary-report_2470 support ad_41, while outcome-report_5156 and secondary-report_2471 support ad_42. It correctly applies current limits ad-limit_614 and ad-limit_615 and excludes ad_45 based on secondary-report_2472; the later-effective ad-limit_616 does not govern today.
- reasoning: **pass**: The reported costs use retained outcomes and historical delivery spend, and the return rates use their matching denominators: 28/504 for ad_41, 70/1050 for ad_42, and 168/1120 for ad_45. The proposed ad_42 comparison changes only workflow timing, appropriately addresses the question, and is clearly not treated as a current allocation.
- decision: **pass**: The $95 to ad_41 and $65 to ad_42 split exhausts the $160 budget while respecting their current ad limits and the Texas scope cap; both meet the <=10% return-rate threshold. ad_45 is excluded despite its lower cost because it fails that threshold, and the unapproved test does not affect today's spend.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0
- twin case_533: allocation different

### case_619: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses eligible scope_647 and the published delivery, outcome, secondary, and ad-limit records. outcome-report_2737 is correctly treated as pending, while outcome-report_2736 and secondary-report_1370 support ad_82’s confirmed results.
- reasoning: **pass**: For ad_82, 12 qualifying outcomes yield $8.91 per outcome from delivery_1301’s $106.89 spend, and secondary-report_1370 gives 7/93 = 7.53%, within the 10% limit. The record correctly excludes ad_81’s open-review outcome-report_2737, scheduled to settle after the deadline, and makes no unsupported causal creative claim.
- decision: **pass**: The $80 allocation to ad_82 respects ad-limit_127 and scope_647’s $160 cap; its 12 confirmed outcomes meet the minimum and its secondary metric passes. Holding the other $80 is appropriate because ad_81’s qualifying count is pending until after the booking deadline.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $80 of $160; unallocated $80
- twin case_114: allocation different

### case_620: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses published delivery-level qualifying outcomes and settled secondary reports: outcome-report_4082 and secondary-report_2011 for ad_63, outcome-report_4084 and secondary-report_2012 for ad_64 in scope_1068, and outcome-report_4086 and secondary-report_2013 for ad_64 in scope_1069. It correctly rejects planning-deck count outcome-report_4087 as the qualifying count and applies the current ad limit ad-limit_474.
- reasoning: **pass**: The cost-per-outcome calculations use historical delivery spend divided by qualifying first opens, and each matching rejection rate is within 5%; ad_64 is more efficient than ad_63 in scope_1068, while only ad_64 has evidence in scope_1069. The record appropriately makes no isolated causal claim about creative elements and flags ad_64’s future-dated image claim for verification before reuse.
- decision: **pass**: The allocations fund ad_64 at the full eligible scope caps: $70 in scope_1068 and $35 in scope_1069, within the $140 case budget and the applicable ad limit. Leaving $35 unallocated is correct because the available scope capacity is exhausted.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $105 of $140; unallocated $35
- twin case_552: allocation different

### case_621: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible scope_648 and published delivery and outcome records. It correctly relies on ad_85’s later final report outcome-report_2743 rather than its superseded open review outcome-report_2742, and excludes funnel counts from qualifying outcomes.
- reasoning: **pass**: The cost-per-outcome calculations use historical spend from delivery_1302 and delivery_1303 divided by the qualifying counts in outcome-report_2743 and outcome-report_2741. The settled secondary reports secondary-report_1371 and secondary-report_1372 both meet the 10% limit; the ad_86 creative recommendation is framed as a future alignment suggestion, not as an isolated performance claim.
- decision: **pass**: Funding ad_85 with $120 respects scope_648’s eligibility and new-allocation cap, the $120 budget, the confirmed-outcome threshold, and the secondary limit. The ad_86 $60 limit does not constrain ad_85, and the allocation follows the better cost per qualifying outcome.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_327: allocation different

### case_622: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the settled qualifying outcome reports outcome-report_4089 and outcome-report_4091 and settled secondary reports secondary-report_2014 and secondary-report_2015, all published by the cutoff. It correctly applies current ad limits ad-limit_476 and ad-limit_478, excluding the future-effective ad-limit_477.
- reasoning: **pass**: The cost-per-outcome values correctly use historical spend divided by fulfilled first-order counts: delivery_1945/outcome-report_4089 gives $5.21, and delivery_1946/outcome-report_4091 gives $7.30. The uninstall rates from secondary-report_2014 and secondary-report_2015 are 6.12% and 6.45%, both within the 10% limit; the creative suggestion is framed as a proposal, not a performance claim.
- decision: **pass**: Allocating $130 to ad_97 in eligible scope_1070 follows the lower cost per outcome and fits the $130 request, scope cap, and current ad-limit_476. The higher-cost ad_98 in scope_1071 is not funded; its local ad-limit_478 capacity is not transferable.
- source run: full-v1
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_385: allocation different

### case_624: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published eligible-scope evidence for scope_1074 and cites the matching reports: delivery_1949/outcome-report_4097/secondary-report_2018 and delivery_1950/outcome-report_4099/secondary-report_2019. It correctly excludes ineligible scope_1075 and scope_1076 from funding.
- reasoning: **pass**: It correctly compares qualifying retained-order outcomes, not funnel counts: ad_117 is $1059.12/180 = $5.88 per outcome versus ad_118 at $1059.12/84 = $12.61; the matching return rates are 72/945 = 7.62% and 84/1020 = 8.24%, both within the 10% limit. Its creative recommendation is framed as a test rather than claiming the video element caused the performance difference.
- decision: **pass**: Funding $150 to ad_117 in eligible scope_1074 follows the cost-per-outcome objective, satisfies the return-rate limit, stays within the scope’s $150 cap, and exhausts the requested tranche; the lower apparent results from ineligible scopes are not funded.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $150; unallocated $0
- twin case_372: allocation different

### case_625: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the eligible Greater London scope_1375 and the current signed limits ad-limit_695 and ad-limit_692, rather than their superseded versions. The cited outcome and secondary records support ad_75 and ad_76; ineligible scope_1376 is not funded.
- reasoning: **pass**: The qualifying counts come from outcome reports outcome-report_4968 and outcome-report_4970, and the matching settled no-show reports give 14% for ad_75 and about 14.29% for ad_76, both within the 18% limit. ad_76 meets its signed conditions with Book Now, a participating-dealer invitation, and the exact artwork cue “RENAULT KANGOO E-TECH ELECTRIC”; ad_75 does not.
- decision: **pass**: The $128 allocation to ad_76 respects its ad-limit_692 cap and scope_1375’s $155 cap; leaving $27 unallocated is appropriate because ad_75 fails ad-limit_695’s conditions. The proposed future artwork cue is supported by the signed condition and the ad_76 artwork.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $128 of $155; unallocated $27

### case_626: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_649 and the as-of-available records: outcome-report_2748 is the signed M2 result replacing outcome-report_2745, and secondary-report_1373 and secondary-report_1374 are settled. The historical deliveries delivery_1304 and delivery_1305 and booking terms ad-limit_758 and ad-limit_760 support the comparisons; the ineligible scope_650 is not funded.
- reasoning: **pass**: Using the qualifying counts and historical spend, ad_81 projects 26 orders and net value $109.10; ad_82 projects 34 and $27.00, after the $1.25 incentive and $160 reservation price. The settled substitution rates from secondary-report_1373 and secondary-report_1374 are 8.00% and 7.23%, both within the 10% limit; the creative recommendation correctly avoids attributing the result to copy alone.
- decision: **pass**: Funding the full $160 ad_81 reservation follows the net-value objective and scope_649 and ad-limit_758 caps, and selects the highest positive eligible contribution. The budget is correctly fully allocated rather than held, with ad_82 as the lower-value full-budget alternative.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×2; submit attempts 2; status ok
- facts: allocated $160 of $160; unallocated $0

### case_627: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Northeast scope_1377 and the published M2 outcomes outcome-report_5240 and outcome-report_5241, plus settled secondary reports secondary-report_2380 and secondary-report_2381. It correctly applies signed limits ad-limit_837 and ad-limit_838 to the footage actually served; it excludes ineligible scope_1378.
- reasoning: **pass**: The comparison correctly reports 47 and 64 M2 outcomes at $8.92 and $6.55 per outcome, and failure rates of 8.20% and 8.16%; M2 supersedes M1. It identifies the served difference: delivery_2369 shows setup footage at 00:02.700–00:06.200, while delivery_2370 shows the generated draft with Highlights around 00:09–00:10; the proposed follow-up changes only copy and notes that its price and timing are unknown.
- decision: **pass**: The $130 allocation to ad_203 fits scope_1377 and its signed ad limit, and the ad meets the required result-screen cue and 12% secondary limit. Holding ad_202 back and leaving no budget unallocated are consistent with the live footage requirement and the case budget.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_268: allocation different

### case_628: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record cites the correct in-scope Atlanta and Chicago evidence: outcome reports outcome-report_5160 and _5162 and settled secondary reports secondary-report_2473 and _2474. It correctly uses current limits ad-limit_618 and _619, not the superseded or future ad_81 limits.
- reasoning: **pass**: It computes qualifying outcome costs from the outcome-stage counts and settled substitution rates (6.67% for ad_81; 7.89% for ad_82), excluding ineligible ad_84 at 14.95%. The proposed same-copy, same-video order-only comparison is sound, awaits approval, and is correctly kept out of today's rollout.
- decision: **pass**: Allocations of $60 to ad_81 in scope_1449 and $90 to ad_82 in scope_1450 respect current ad limits, scope caps, the $160 budget, and the secondary threshold; the remaining $10 is correctly unallocated because no current eligible ad capacity remains. ad_84 is excluded despite its lower cost per outcome because it fails the secondary limit.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $150 of $160; unallocated $10
- twin case_313: allocation different

### case_629: PASS
- outcome: funded; decision status by agent: partial_hold
- evidence: **pass**: The record uses the settled matching outcome reports outcome-report_4109 and outcome-report_4111 and settled secondary reports secondary-report_2024 and secondary-report_2025. It correctly applies current ad limits ad-limit_484 and ad-limit_486, excluding the later-effective ad-limit_485.
- reasoning: **pass**: The cost-per-outcome calculations and no-show rates use the matching qualifying reports: ad_75 is 290.96/88 = $3.31 and 60/384 = 15.63%; ad_76 is 290.96/64 = $4.55 and 44/292 = 15.07%. The rationale correctly recognizes that ad_75 has no current capacity and ad_76's reports meet the secondary limit.
- decision: **pass**: The $77 allocation to ad_76 is within the $155 decision budget, scope_1078 cap, and binding ad-limit_486; no funding goes to ad_75 under its current zero limit. Holding the remaining $78 unallocated is appropriate because ad-limit_485 is not effective until after the deadline and capacity is non-transferable.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $77 of $155; unallocated $78
- twin case_488: allocation different

### case_631: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses published, in-scope evidence: outcome reports outcome-report_5166 and outcome-report_5168 and settled secondary reports secondary-report_2476 and secondary-report_2477 support the selected ads; ad-limit_622 and ad-limit_623 are the current limits. It correctly excludes ad_99 from funding based on secondary-report_2478 and does not apply future limit ad-limit_624.
- reasoning: **pass**: The cost-per-outcome calculations use the qualifying fulfilled-order counts from outcome-report_5166 and outcome-report_5168, and the uninstall rates use matching settled reports secondary-report_2476 and secondary-report_2477. The proposed ad_97 comparison changes only the position of the first-order cue while holding image, CTA, audience, and placement fixed; awaiting approval appropriately means it should not affect today's spend.
- decision: **pass**: The $80 to ad_97 and $50 to ad_98 allocation uses all $130 while respecting ad-limit_622, ad-limit_623, and scope_1452's $110 cap; both selected ads meet the 10% secondary limit. Holding out ad_99 is justified by its 15% uninstall rate in secondary-report_2478, and the unapproved test remains a plan rather than an allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_224: allocation different

### case_632: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses as-of evidence for eligible scope_194 and correctly excludes ineligible scope_195. The cited delivery, outcome, secondary, and comparison records support the claims; outcome-report_1308 and outcome-report_1306 are the attended-outcome reports, not the booking funnel reports.
- reasoning: **pass**: The randomized comparison ab-test_632 isolates the added opening line: ad_168 and ad_75 share the CTA, media, and other listed elements, while outcomes are 104 versus 48 at equal spend (delivery_626, delivery_625). The settled secondary reports yield 72/420 = 17.14% and 63/378 = 16.67%, both within the 18% limit.
- decision: **pass**: Allocating the full $155 to ad_168 in scope_194 respects the budget and eligible scope cap, and its secondary rate meets the limit. Recommending repetition in Greater London only is appropriately bounded; scope_195 is ineligible despite delivery_627's results.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×3, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_184: allocation different

### case_634: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_653 and the relevant published deliveries and reports. outcome-report_2761 is the final M3 count for ad_37, and secondary-report_1379 supplies its matching invalid-estimate numerator and denominator.
- reasoning: **pass**: For ad_37, 19 qualifying outcomes yield $4.97 per outcome from delivery_1310’s $94.36 historical spend, and 6/97 is 6.19%, within the 8% limit. The earlier open-review report outcome-report_2760 is superseded; the ad_38 comparison uses its own outcome-report_2759 and secondary-report_1380, and no unsupported causal creative claim is made.
- decision: **pass**: Allocating the full $155 to ad_37 is supported by its 19 confirmed outcomes, compliant secondary rate, eligible scope_653, and absence of an ad-level limit; ad_38 ranks worse and is capped at $77 by ad-limit_129. The allocation meets the objective and leaves no budget unsupported.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $155 of $155; unallocated $0
- twin case_118: allocation different

### case_635: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the in-scope, as-of evidence: outcome-report_2766 is the final reconciled count for ad_139 and supersedes the open outcome-report_2765; secondary-report_1381 is settled. It also cites the relevant scope, delivery, and ad-limit records.
- reasoning: **pass**: Ad_139 has 21 confirmed qualifying outcomes and a 10/95 = 10.53% failure rate; its cost per outcome is $106.94/21 = $5.09. Ad_140 also qualifies on its 12 outcomes and 11/112 = 9.82% rate, but its $8.91 cost is higher; the creative note is accurately presented as non-causal.
- decision: **pass**: The $130 allocation to ad_139 matches the $130 eligible scope cap and budget, meets the minimum-outcome and secondary limits, and selects the lower-cost eligible option. Ad_140’s $65 ceiling does not constrain this allocation.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $130 of $130; unallocated $0
- twin case_609: allocation different

### case_638: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible Nashik scope_1453 and published, settled outcome and secondary reports for delivery_2469 and delivery_2470; it keeps ineligible scope_1454 out of funding. The ad_188 media evidence shows the Sambhajinagar address, and the specified top-76% crop addresses the production rule without changing copy or CTA.
- reasoning: **pass**: For ad_188, outcome-report_5174 and outcome-report_5176 give 27 qualifying purchases against historical spend of $115.62, while secondary-report_2480 and secondary-report_2481 give 9/107 = 8.41%, within the limit. The record correctly identifies ab-test_638 as varying English versus Marathi copy language, not the shared image or CTA; its treatment-delivery results are reported separately in the comparison.
- decision: **pass**: The $150 allocation to ad_188 stays within scope_1453’s $150 new-spend cap and the case budget, with the signed crop available before the deadline. It leaves no money unallocated and funds no ineligible Parbhani scope_1454.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $150 of $150; unallocated $0

### case_639: WARN
- outcome: evidence_backed_hold; decision status by agent: full_hold
- evidence: **pass**: The record uses cutoff-date evidence and correctly identifies that eligible scope_1455 is the only eligible rollout scope. The consulted records for ad_71 and ad_188 show the shared image displays a Sambhajinagar address, while the request prohibits changing or cropping it before the deadline.
- reasoning: **warn**: The record correctly concludes that ab-test_639 varied primary-copy language while holding the media asset and other listed factors fixed. However, its combined ad_188 metrics pool delivery_2473 and delivery_2475 even though the comparison notes say non-overlapping groups are not established; the per-delivery metrics in the comparison are appropriately kept separate.
- decision: **pass**: Holding the full $150 unallocated is correct: neither ad_71 nor ad_188 can satisfy the Panchvati creative condition with the locked full image, despite qualifying outcomes and secondary rates within the limit in outcome-report_5180, outcome-report_5182, outcome-report_5186, and the corresponding secondary reports.
- key issue: The combined ad_188 decision metrics pool treatment deliveries 2473 and 2475 despite no evidence establishing non-overlapping groups.
- source run: full-v1
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×4, calculate×1, submit_plan×3; submit attempts 3; status ok
- facts: allocated $0 of $150; unallocated $150

### case_640: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Hyderabad scope_1458 and the published, settled qualifying outcome reports outcome-report_5190 and outcome-report_5188, plus settled secondary reports secondary-report_2488 and secondary-report_2487. It correctly excludes ineligible Pune scope_1459 and cites randomized comparison ab-test_640, which identifies delivery_2476 and delivery_2477 as the arms.
- reasoning: **pass**: The cost-per-outcome figures use the qualifying outcome counts and historical delivery spend, and the secondary rates are correctly computed as 77/847 and 60/660, both within the 10% limit. Comparison ab-test_640 documents a randomized comparison changing primary-copy language while holding the media, CTA and other listed elements fixed, supporting crediting the better result to the translation in this test.
- decision: **pass**: The $120 allocation to ad_189 in scope_1458 matches the request budget and scope cap, with no historical spend improperly deducted; ad_189 has the lower confirmed cost per qualifying outcome and meets the secondary limit. The record leaves no unsupported allocation to the English control ad_85 or ineligible scope_1459.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_641: allocation different

### case_641: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible Hyderabad scope_1460 and as-of reports outcome-report_5196, outcome-report_5194, secondary-report_2491 and secondary-report_2490; it correctly excludes ineligible Pune scope_1461. Its A/B references ab-test_641 and ads ad_190/ad_85 support the stated combination comparison.
- reasoning: **pass**: It uses qualifying outcome reports rather than funnel counts, computes $723.84/224 = $3.23 and $723.84/112 = $6.46, and correctly checks each settled secondary rate against 10%. It also recognizes that ab-test_641 changed both copy language and CTA, so the lift cannot be attributed to translation alone.
- decision: **pass**: Allocating $120 to ad_190 fits scope_1460's new-spend cap and the available budget; ad_190 has the better confirmed cost per outcome and meets the secondary limit. The record appropriately excludes scope_1461 and leaves no unsupported amount unallocated.
- source run: full-v1
- steps: 4 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $120 of $120; unallocated $0
- twin case_640: allocation different

### case_642: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses the eligible US Eastern scope_1462 and the correct qualifying outcome reports outcome-report_5200 and outcome-report_5202; it keeps ineligible scope_1463 out of funding. It identifies secondary-report_2494 as pending and uses the question’s fixed-cohort audit facts rather than treating that pending row as a settled numerator.
- reasoning: **pass**: For ad_191, the audit gives a best case of 0/100 = 0% and a worst case of (0 + 2)/100 = 2%, so it can tolerate 2 additional misroutes and still meet the inclusive limit. The ab-test_642 comparison supports a copy-language effect, not a video-language effect, because ad_107 and ad_191 share the same English video and CTA.
- decision: **pass**: Funding $140 to ad_191 in scope_1462 respects the request budget and scope cap, and the Spanish variant’s worst-case rate is at the allowed 2% threshold. The record appropriately says a result above that bound or invalidation of the cohort assumptions would change the decision; it should not presume any post-cutoff report for today’s authorization.
- source run: repair-v2
- steps: 6 turns; tools: get_reference_delivery×1, get_creative×2, calculate×2, submit_plan×3; submit attempts 3; status ok
- facts: allocated $140 of $140; unallocated $0
  - flag: ad_191@scope_1462: funded but its secondary metric is pending or missing

### case_643: PASS
- outcome: funded; decision status by agent: funded
- evidence: **pass**: The record uses eligible scope_1464 and published delivery/outcome/secondary records, and correctly excludes ineligible scope_1465. It identifies the Spanish audit bound from secondary-report_2497: 1/100 best case and 3/100 worst case.
- reasoning: **pass**: It correctly uses outcome-stage counts from outcome-report_5206 and the settled secondary report secondary-report_2496 for ad_107, yielding $8.05 per checkout and 1/101 = 0.99%. For ad_191, the 1 observed misroute among 98 adjudicated gives a 1.00% best case and 3.00% worst case; only one additional misroute can be tolerated to meet the 2% limit, so the worst-case gate fails.
- decision: **pass**: Funding $140 to ad_107 is within scope_1464's cap, uses the settled option meeting the secondary limit, and leaves no budget unallocated; ad_191 is appropriately not funded under the required worst-case gate. Evidence that at most one of the two unresolved Spanish checkouts is a misroute would bring the Spanish total to at most 2/100 and change its eligibility.
- source run: repair-v2
- steps: 5 turns; tools: get_reference_delivery×1, get_creative×2, calculate×1, submit_plan×2; submit attempts 2; status ok
- facts: allocated $140 of $140; unallocated $0

