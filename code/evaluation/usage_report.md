# Token usage and cost: run `final-v2`

`output.csv` (500 requests) was produced by a full first pass and an evaluator-driven repair pass, merged case by case (`code/main.py --assemble`). Every model call made for these runs is counted below, including first-pass answers that the repair pass later replaced and every evaluator run. Costs use the official per-1M-token rates in `code/agent/llm.py` (input, cached input, output); free-tier Gemini calls cost $0.

Prices used: `openai:gpt-6-luna` $0.1/$0.01/$0.5; `openai:gpt-5.4-nano` $0.2/$0.02/$1.25; `openai:gpt-6.1-terra` $1.0/$0.05/$5.0.

| run | prompt | cases run | cases in output.csv |
|---|---|---:|---:|
| `full-v1` | `6b30aac3a3` | 500 | 487 |
| `repair-v2` | `42c6d44cb5` | 13 | 13 |

### Agent pass `full-v1` (agent loop; role `vision` = inspect_media calls)

| role | provider | model | calls | replayed from cache | input tokens | of which cached | output tokens | of which reasoning | cost USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| agent | openai | gpt-6-luna | 2257 | 0 | 19,238,691 | 14,334,989 | 2,540,795 | 763,823 | 1.9041 |
| **total** | | | 2257 | | 19,238,691 | | 2,540,795 | | **1.9041** |

Per request (n=500): 4.51 calls, 38,477 input tokens, 5,082 output tokens, $0.00381.

### Evaluator runs on `full-v1` (LLM judge; every judging pass, including the scan that selected the repair cases)

| role | provider | model | calls | replayed from cache | input tokens | of which cached | output tokens | of which reasoning | cost USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| judge | openai | gpt-6-luna | 1000 | 0 | 6,207,474 | 571,738 | 418,575 | 147,242 | 0.7786 |
| **total** | | | 1000 | | 6,207,474 | | 418,575 | | **0.7786** |

### Agent pass `repair-v2` (agent loop; role `vision` = inspect_media calls)

| role | provider | model | calls | replayed from cache | input tokens | of which cached | output tokens | of which reasoning | cost USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| agent | openai | gpt-6-luna | 66 | 0 | 698,555 | 545,003 | 83,551 | 25,016 | 0.0626 |
| vision | openai | gpt-6-luna | 12 | 0 | 14,292 | 0 | 2,040 | 748 | 0.0024 |
| **total** | | | 78 | | 712,847 | | 85,591 | | **0.0650** |

Per request (n=13): 6.00 calls, 54,834 input tokens, 6,584 output tokens, $0.00500.

### Evaluator runs on `repair-v2` (LLM judge; every judging pass, including the scan that selected the repair cases)

| role | provider | model | calls | replayed from cache | input tokens | of which cached | output tokens | of which reasoning | cost USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| judge | openai | gpt-6-luna | 13 | 0 | 95,068 | 15,262 | 6,177 | 2,523 | 0.0112 |
| **total** | | | 13 | | 95,068 | | 6,177 | | **0.0112** |

### Evaluator on the merged run `final-v2` (unchanged records replay from cache at no cost)

| role | provider | model | calls | replayed from cache | input tokens | of which cached | output tokens | of which reasoning | cost USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| judge | gemini | gemini-3.1-flash-lite | 17 | 0 | 129,480 | 0 | 4,211 | 0 | 0.0000 |
| judge | gemini | gemini-3.5-flash | 17 | 1 | 133,392 | 0 | 4,372 | 0 | 0.0000 |
| judge | gemini | gemini-3.8-flash | 21 | 0 | 147,620 | 0 | 5,346 | 0 | 0.0000 |
| judge | openai | gpt-6-luna | 2500 | 2500 | 15,998,815 | 2,864,560 | 1,039,310 | 365,955 | 0.0000 |
| **total** | | | 2555 | | 16,409,307 | | 1,053,239 | | **0.0000** |

Per request (n=500): 5.11 calls, 32,819 input tokens, 2,106 output tokens, $0.00000.

### Creative catalogue (built once before the run; Gemini free tier)

| role | provider | model | calls | replayed from cache | input tokens | of which cached | output tokens | of which reasoning | cost USD |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| creative_catalogue | gemini | gemini-3.1-flash-lite | 71 | 0 | 116,763 | 0 | 31,616 | 0 | 0.0000 |
| creative_catalogue | gemini | gemini-3.5-flash | 16 | 0 | 25,042 | 0 | 21,451 | 13,418 | 0.0000 |
| creative_catalogue | gemini | gemini-3.5-flash-lite | 1 | 0 | 1,375 | 0 | 1,866 | 0 | 0.0000 |
| **total** | | | 88 | | 143,180 | | 54,933 | | **0.0000** |

### Overall (agent + evaluator, all passes)

- model calls: 5,903; input tokens: 42,663,387; output tokens: 4,104,377; total tokens: 46,767,764
- estimated total cost: $2.7589
- per request (n=500): 11.81 calls, 93,536 tokens, $0.00552

Calls marked as replayed from cache were answered from the local response cache; their tokens are listed from the original call and were billed once.

### Verification runs (not part of output.csv)

Sample gates against the published answers and bounded re-checks of the live prompt. They produced no output.csv row and are totalled separately.

| run | prompt | cases | calls | input tokens | output tokens | cost |
|---|---|---|---:|---:|---:|---:|
| `samples-med3` | `6b30aac3a3` | samples | 187 | 2,691,615 | 299,801 | $0.2197 |
| `samples-v4` | `42c6d44cb5` | samples | 196 | 2,937,593 | 313,077 | $0.2777 |
| `samples-v5` | `8d16172dee` | samples | 197 | 2,829,127 | 321,632 | $0.2484 |
| `check5-v5` | `8d16172dee` | case_171,case_192,case_642,case_569,case_520 | 31 | 270,767 | 28,863 | $0.0228 |
| **total** | | | 611 | 8,729,102 | 963,373 | $0.7686 |

- all spend, output.csv runs plus verification runs: $3.5275
- every paid call of the challenge, including earlier tuning and pilot runs not listed above (local spend ledger, guarded by a hard cap): $4.5109
