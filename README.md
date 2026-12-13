# Campaign Budget Allocation Agent

An LLM agent that decides how a marketing agency should spend each client's remaining campaign budget: which ads to fund, in which placements, how much, and what to test next. It uses only the evidence published by each request's decision date. Built for HackerRank Orchestrate, December 2026 ("Are the Campaigns Working?"), on the challenge-provided dataset.

**Stack:** Python, OpenAI Responses API (gpt-6-luna), Gemini (creative descriptions and a second judge), SQLite, ffmpeg.

## What it does

For each of 500 client requests, the agent reads:
- the brief
- placement eligibility and spend caps
- delivery and outcome reports
- ad-specific limits
- completed A/B tests
- the ads' copy, images and video

It then writes one allocation record with metrics, creative recommendations, test proposals, cited evidence and a rationale.

The model makes every decision. Code only fetches records, does arithmetic on request, checks the output and reviews the result.

## Results

| Measure | Result | Caveat |
|---|---|---|
| Valid records | 500 / 500 | |
| Published sample answers | 37 / 37 allocations, 270 / 270 metric rows | I tuned the prompt on these samples, so this is not a blind test |
| Reasoning effort | Low matched 29/37 samples, medium 37/37 | Medium was chosen on this measurement |
| Own evaluator on the 500 | 474 pass, 26 warn, 0 fail | No answers are published for the 500. The judge uses the same model as the agent, and a Gemini cross-check of 55 cases was never stricter. |
| Cost | $2.76 for the full run, evaluation and repair (about $0.0055 per request); the agent alone is $0.0038 per request | $4.51 in total including tuning runs, under a hard $5 cap |

## How it works

```
request + evidence visible on as_of
        │
        ▼
agent (gpt-6-luna, medium reasoning)
  tools: reference deliveries · peer ads · creative descriptions · inspect_media (video frames) · calculator · submit_plan
  1. list every constraint, with dated versions and the one in force on as_of
  2. assess every (ad, placement) pair: cost per outcome, secondary limit, spend limit
  3. rank and allocate with the calculator; add tests, creative changes, citations
  4. submit → validator returns exact errors → the agent fixes them itself
        │
        ▼
output.csv row + full trace + token/cost log
```

Key decisions:
- **Records published after the decision date are hidden in code**, before the model sees anything. The validator also rejects any citation of them.
- **No rule engine makes decisions.** A simple greedy rule does reproduce the 37 samples, but the scored set adds things it can't handle:
  - twin requests with the same text but different evidence (171 pairs)
  - constraints written in plain sentences
  - spend-limit notes that require looking at the video
  - 166 different measurement-definition texts

  Plain code is used only to check answers.
- **Video and image claims are checked on real frames.** `inspect_media` extracts frames from the exact window that played, and a vision model answers a precise question.
- **The validator never edits an answer.** It returns errors, and the model re-decides.

## Evaluator

1. **Contract checks:** the same rules as the submit step.
2. **Fact recomputation** in plain code: every metric, cap, eligibility rule and limit is recomputed.
3. **LLM judge:** scores evidence, reasoning and decision, using the records the agent consulted.
4. **Twin-pair comparison.**
5. **Published-sample comparison**, plus a standalone recomputation that imports nothing from the agent.
6. **Gemini second judge** on every repaired, warned and flagged case, plus 15 random passes.

**Auditing the judge.** The first judge failed 14 cases. I checked each one against the published answers, the problem statement, the report dates and the video frames:
- 9 were the judge's own errors. I corrected the judge, and each correction is recorded with its source.
- 5 were real agent errors.

The corrected judge failed 13 cases in total. Those were rerun with an improved prompt, and each repaired answer was kept only if it passed.

## Limitations

- There are no answers for the 500 scored cases, so "474 pass" is my evaluator's verdict, not a score.
- The submitted output mixes two prompt versions: 487 first-pass rows and 13 repaired rows. The latest prompt was verified on the samples and the repaired cases, but budget did not allow a full rerun.
- A manual review of the 26 warnings found at least one likely wrong funding decision. The fix would be to rerun warnings that touch the decision, not only failures.

## Repository

- [`code/`](code/): the agent, evaluator, prompts and prompt history. [`code/README.md`](code/README.md) has setup and the exact commands to reproduce `output.csv`.
- [`code/evaluation/evaluation.md`](code/evaluation/evaluation.md): one verdict per scored case.
- [`code/evaluation/usage_report.md`](code/evaluation/usage_report.md): model calls, tokens and cost.
- [`code/evaluation/judge_corrections.md`](code/evaluation/judge_corrections.md): every judge correction and its source.
- [`CHALLENGE.md`](CHALLENGE.md) and [`problem_statement.md`](problem_statement.md): the original challenge brief. The challenge and `dataset/` are provided by HackerRank.
