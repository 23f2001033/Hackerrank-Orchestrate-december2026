# Cross-model judge: run `final-v2`

Main judge: `openai:gpt-6-luna` (same model as the agent). Second judge: Gemini (gemini-3.5-flash, gemini-3.8-flash, gemini-3.1-flash-lite, gemini-3.5-flash-lite, first model with quota left), same judge prompt and inputs. Subset: every repaired case, every WARN or FAIL, every fact-check flag, and 15 randomly chosen PASS cases (seed 20261213) as a control.

- cases judged: 55 of 55; same overall verdict: 29; second judge stricter: 0; second judge more lenient: 26
- by group: repaired 12/13 agree; fact-flag 2/2 agree; warn 0/25 agree; control-pass 15/15 agree

A disagreement is a prompt to read the case, not an automatic verdict: both judges can be wrong. Cases where the second judge is stricter are listed with its key issue.

| case | group | gpt-6-luna | Gemini | Gemini model | Gemini key issue (when they differ) |
|---|---|---|---|---|---|
| case_58 | repaired | pass | pass | gemini-3.5-flash |  |
| case_61 | repaired | pass | pass | gemini-3.5-flash |  |
| case_113 | repaired | pass | pass | gemini-3.5-flash |  |
| case_171 | repaired | pass | pass | gemini-3.5-flash |  |
| case_192 | repaired | pass | pass | gemini-3.5-flash |  |
| case_435 | repaired | warn | pass | gemini-3.5-flash |  |
| case_457 | repaired | pass | pass | gemini-3.5-flash |  |
| case_520 | repaired | pass | pass | gemini-3.5-flash |  |
| case_538 | repaired | pass | pass | gemini-3.5-flash |  |
| case_569 | repaired | pass | pass | gemini-3.5-flash |  |
| case_599 | repaired | pass | pass | gemini-3.5-flash |  |
| case_642 | repaired | pass | pass | gemini-3.5-flash |  |
| case_643 | repaired | pass | pass | gemini-3.5-flash |  |
| case_164 | fact-flag | pass | pass | gemini-3.5-flash |  |
| case_323 | fact-flag | pass | pass | gemini-3.5-flash |  |
| case_68 | warn | warn | pass | gemini-3.5-flash |  |
| case_93 | warn | warn | pass | gemini-3.5-flash |  |
| case_141 | warn | warn | pass | gemini-3.8-flash |  |
| case_182 | warn | warn | pass | gemini-3.8-flash |  |
| case_216 | warn | warn | pass | gemini-3.8-flash |  |
| case_217 | warn | warn | pass | gemini-3.8-flash |  |
| case_233 | warn | warn | pass | gemini-3.8-flash |  |
| case_245 | warn | warn | pass | gemini-3.8-flash |  |
| case_267 | warn | warn | pass | gemini-3.8-flash |  |
| case_274 | warn | warn | pass | gemini-3.8-flash |  |
| case_291 | warn | warn | pass | gemini-3.8-flash |  |
| case_307 | warn | warn | pass | gemini-3.8-flash |  |
| case_333 | warn | warn | pass | gemini-3.8-flash |  |
| case_352 | warn | warn | pass | gemini-3.8-flash |  |
| case_362 | warn | warn | pass | gemini-3.8-flash |  |
| case_379 | warn | warn | pass | gemini-3.8-flash |  |
| case_425 | warn | warn | pass | gemini-3.8-flash |  |
| case_470 | warn | warn | pass | gemini-3.8-flash |  |
| case_515 | warn | warn | pass | gemini-3.8-flash |  |
| case_581 | warn | warn | pass | gemini-3.8-flash |  |
| case_595 | warn | warn | pass | gemini-3.8-flash |  |
| case_604 | warn | warn | pass | gemini-3.8-flash |  |
| case_610 | warn | warn | pass | gemini-3.8-flash |  |
| case_612 | warn | warn | pass | gemini-3.1-flash-lite |  |
| case_639 | warn | warn | pass | gemini-3.1-flash-lite |  |
| case_50 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
| case_123 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
| case_237 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
| case_238 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
| case_288 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
| case_360 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
| case_365 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
| case_398 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
| case_441 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
| case_561 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
| case_613 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
| case_622 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
| case_626 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
| case_627 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
| case_628 | control-pass | pass | pass | gemini-3.1-flash-lite |  |
