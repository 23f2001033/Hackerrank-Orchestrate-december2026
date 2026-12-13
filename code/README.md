# Campaign allocation agent

An LLM agent that answers each client request in `dataset/marketing_requests.csv`: which ads to fund,
in which placements, how much, what to test next, and why, using only the evidence that existed on the
request's `as_of` date. Every decision is made by the model; code only fetches records, does arithmetic
on request, checks the output format and reviews the result.

## Setup

Extract `code.zip` into a folder named `code/` at the root of the challenge checkout, next to the
supplied `dataset/` folder (the run commands below are relative to that root).

```bash
python -m pip install -r code/requirements.txt
cp code/.env.example code/.env      # then fill in OPENAI_API_KEY (and GEMINI_API_KEY to rebuild the catalogue)
```

Keys are read from `code/.env`, the repo-root `.env` or the folder above the repo, and are never logged.
Python 3.11 and `ffmpeg`/`ffprobe` on PATH (frames for `inspect_media`; the catalogue rebuild).

## Reproduce output.csv

```bash
python code/main.py --run-id full-v1                                   # pass 1: 500 scored requests -> output.csv
python code/evaluation/main.py --run-id full-v1                        # evaluator over pass 1 (verdicts.json)
# every case the evaluator fails goes to the repair pass, rerun with the current agent:
python -c "import json;v=json.load(open('code/runs/full-v1/verdicts.json'))['verdicts'];open('code/runs/full-v1/repair_cases.txt','w').write('\n'.join(c for c,d in v.items() if d.get('overall')=='fail'))"
python code/main.py --cases @code/runs/full-v1/repair_cases.txt --run-id repair-v2
python code/evaluation/main.py --run-id repair-v2                      # a repaired answer is kept only if it no longer fails
python code/main.py --assemble full-v1,repair-v2 --run-id final-v2     # merged run -> output.csv
python code/evaluation/main.py --run-id final-v2 --gate-run samples-med3,samples-v4,samples-v5   # evaluation.md
python code/evaluation/usage.py --run-id final-v2 --verify-runs samples-med3,samples-v4,samples-v5,check5-v5   # usage_report.md
```

The submitted `output.csv` came from exactly these steps: pass 1 (`full-v1`, prompt `6b30aac3a3`) supplied 487
cases and the repair pass (`repair-v2`, prompt `42c6d44cb5`, which adds `inspect_media` and three general rules)
supplied the 13 cases the evaluator failed. All 13 repaired answers passed the evaluator, so all were kept.
`code/runs/final-v2/run.json` records the source run of every case, and every row is written by the solution's
CSV writer; nothing is edited by hand.

`python code/main.py --cases samples --run-id dev` runs the 37 worked samples and
`python code/evaluation/gold.py code/runs/dev/output_samples.csv` compares them with the published answers.
Runs resume after a crash: finished cases are stored in `code/runs/<run id>/cases/`.

### Prompt versions

The exact prompts behind every run are kept in `agent/prompts/history/` (file name = the first 10 hex digits
of the prompt's SHA-256, as recorded in each run's `run.json`): `agent_6b30aac3a3.md` produced the 487
first-pass rows, `agent_42c6d44cb5.md` the 13 repaired rows. To reproduce a run exactly, copy its version over
`agent/prompts/agent.md` before running. The live `agent/prompts/agent.md` is `8d16172dee`: the repair prompt (`42c6d44cb5`) plus two narrow rules — allocations come from caps/limits/remaining budget and fill the better-ranked pair first (never sized by past spend), and words in the question that name what to choose do not by themselves exclude creatives. It was verified after output.csv was produced: sample gate `samples-v5` 37/37 allocations and 37/37 metrics against the published answers (the repair prompt scored 35/37 in `samples-v4`), and `check5-v5` re-ran the five previously repaired scored cases (171, 192, 520, 569, 642) with 0 fails. It did not produce any output.csv row; budget did not allow a full 500-case rerun, so output.csv is the assembled first-pass + repair run (`final-v2`).

## How it works

```
request + brief + evidence visible on as_of
        │
        ▼
agent (gpt-6-luna, reasoning "medium", OpenAI Responses API)
  tools: get_reference_delivery · list_peer_ads · get_creative · inspect_media · calculate · submit_plan
  1. list every constraint, with each dated version and the one in force on as_of
  2. build a candidate table for every (ad, scope) pair: metric, secondary check, limit in force, fundable?
  3. rank with the calculator, allocate, add comparisons, creative changes, citations, rationale
  4. submit_plan → contract and consistency checks → the agent fixes any error itself → ACCEPTED
        │
        ▼
output.csv row + trace (code/traces/<run id>/<case>.json) + token/cost log
```

| Part | File | Role |
|---|---|---|
| Evidence view | `agent/data.py` | Loads the SQLite tables and shows one case its scopes, deliveries, outcome and secondary reports, ad limits, A/B arms, video segments and ads. Rows published after `as_of` are hidden; rows published earlier but effective or settling later are shown with their dates for the agent to interpret. |
| Tools | `agent/tools.py` | Reference deliveries named in the question, peer-brand ads, creative descriptions, a safe calculator, and `inspect_media`: frames of the exact video window that played (or the image) are extracted with ffmpeg and shown to a vision model with the agent's precise question; the answer names the frame times, so creative claims cite visible proof. |
| Creative catalogue | `creative/build_catalogue.py` → `creative/creative_catalogue.json` | A vision model (Gemini) watched every image and video once and wrote a second-by-second description: what is on screen, exact on-screen text, audio, language, people, brand elements. Timestamps run from the start of the original file, so excerpt deliveries can be read off the same timeline. |
| Agent loop | `agent/loop.py`, `agent/prompts/agent.md` | Tool loop with a hard turn limit; the prompt holds the analysis rules (qualifying event only, latest snapshot by `as_of`, measurement-definition traps, eligibility, limit versions, pooling, confounded tests, test cost and timing). No case IDs or answers appear in any prompt. |
| Checks | `agent/validate.py` | Fields, known IDs, citations visible by `as_of`, budget = allocations + unallocated, scope caps, eligibility, operator consistency. Errors go back to the agent; code never edits an answer. |
| Writer | `agent/writer.py` | Exact header, 500 rows, compact single-line JSON, UTF-8, LF; verified after writing. |
| LLM layer | `agent/llm.py` | One interface for OpenAI (Responses API), Gemini and Groq; response cache, pacing, retries, per-call cost and a hard spend cap (`LLM_SPEND_CAP_USD`, default 4.50). |

### How comparison results are used

Completed A/B comparisons appear in the evidence with their arms, the element that changed, what was held
fixed and the assignment notes. The agent reports each relevant one as `analyzed` with both arms' primary
and secondary results, checks which ad each arm's delivery actually served, pools an arm's deliveries only
when the assignment notes show non-overlapping groups, and refuses to credit a single element when more
than one changed. Proposed tests vary one element, hold the rest fixed, state a switch rule on the primary
metric and the secondary limit, and, when prices or a readout deadline are given, include the cost of all
arms and fees, the money left after rollout, and whether the result can settle in time (start day is day
zero, then delivery days, then review days).

### How the evaluator reviews decisions (`evaluation/`)

1. **Contract checks**: the same rules as `submit_plan`, rerun on the final records.
2. **Fact checks** (`facts.py`): every reported metric is recomputed from the visible records; every
   allocation is checked against eligibility, the scope cap, the ad limit in force on `as_of`, confirmed
   outcomes and the secondary limit. Differences are flags for review, not overrides.
3. **LLM judge** (`prompts/judge.md`, gpt-6-luna, low reasoning): scores evidence, reasoning and decision
   with the fact-check findings in view, plus the creative descriptions and reference deliveries behind the
   record's claims, and separates evidence-backed holds (a correct "don't spend yet") from agent failures.
   It is given the table conventions verified on the published answers (past spend is not a cap;
   `settles_on` is filled only while a report is pending), because without them it failed correct records.
4. **Twin pairs**: 171 pairs of requests share every request field but differ in evidence; the report
   counts how often the agent's allocations differ between twins.
5. **Published samples** (`gold.py`): allocation and metric agreement on the 37 worked samples, the
   development gate used before the full run.

6. **Repair loop**: every case the evaluator fails is rerun with the current agent; a repaired answer replaces
   the first one only if the evaluator no longer fails it.

7. **Independent sample recomputation** (`independent_gate.py`): a standalone script that imports neither the
   agent nor the evaluator recomputes the 37 published answers from the SQLite tables with plain rules:
   37/37 allocations and 270/270 metric rows. This checks the data conventions taught to the agent.
8. **Cross-model judge** (`cross_judge.py` → `evaluation/cross_judge.md`): the agent and the main judge are
   both gpt-6-luna, so a Gemini judge re-checks every repaired case, every WARN, every fact-check flag and 15
   random PASS cases. Result: 55 judged; 29/29 PASS confirmed, all 26 WARN judged PASS, 0 cases where Gemini
   is stricter (no PASS→FAIL blind spot found).

Results for the submitted run: 500/500 valid records; judge 474 pass, 26 warn, 0 fail (pass 1 alone: 462 pass,
25 warn, 13 fail under the same judge); fact checks flag 3 cases, all measurement-definition traps handled
correctly; sample gates 37/37 (pass-1 prompt) and 35/37 (repair prompt).

`evaluation/evaluation.md` holds one verdict per scored case with its reason and the agent's steps;
`evaluation/usage_report.md` holds calls, tokens and cost for the run that produced `output.csv`.

## Data quirks the agent is told to handle

| Quirk in the data | Handling |
|---|---|
| Reports published after `as_of` (late signed reviews, late secondary reports, later limit versions) | Hidden by the evidence view; citations of them are rejected by the checks. |
| Twin requests with identical text and different evidence | The agent answers from records; the evaluator compares twins. |
| Several snapshots per delivery; signed reviews replacing counts | Latest snapshot published by `as_of`; snapshots are never added. |
| Funnel rows, placeholders, planning labels, exports with repeats, partial windows, other outcome definitions | Only the request's qualifying event with a confirming definition counts; others get `partial_window`, `projected` or are excluded. |
| Pending counts and rates (null with `settles_on`) | Status `pending`, no spend on them, settle date compared with the decision deadline. |
| Ineligible scopes (including attractive archived ones) and peer brands | Context only; never funded. |
| Ad-limit versions (preliminary, superseded, effective later) and reason text (creative conditions, blocks, prices, value terms) | Version in force on `as_of`; reason text read as constraints; creative conditions verified on the catalogue. |
| Secondary metric with `>=` or `<=`, several metrics per delivery | Report selected by the requested metric name; equality meets the limit. |
| Video excerpts that start mid-video | Timestamps from the original file's start. |
| Past spend | History only; caps apply to new money. |

## Cost and nondeterminism

The agent uses `gpt-6-luna` (OpenAI's lowest-priced current model: $0.10 input, $0.01 cached input,
$0.50 output per 1M tokens) with medium reasoning effort; the full run's measured cost is in
`evaluation/usage_report.md`. Medium was chosen on measurement: on the 37 published samples, low reasoning
matched 29/37 allocations and medium 37/37 (run `samples-med3`, the pass-1 prompt), at about $0.004 per case.
The repair prompt scored 35/37 on the same samples (`samples-v4`): one allocation split slip (case_02) and
one case that also varied between earlier medium runs (case_04). That is why the repair pass only replaces
answers the evaluator failed, and keeps a repaired answer only when the evaluator passes it. Reasoning models do not take a temperature setting, so reruns can differ
slightly. Every response is cached by request hash in `code/.cache/llm/`, so a resumed or repeated run with
the same prompt and model replays the same answers at no cost. The creative catalogue is built once
(Gemini free tier) and stored in the repo.
