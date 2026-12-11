---
id: strat-fair-model-comparison
type: strategy
title: Compare two models fairly - same setup, repeated runs, paired scoring
summary: "Which model is better for my task: same prompt/tools/hardware, several runs per item, paired scores with error bars, disclose human help"
keywords: [compare models, comparison experiment, which model, same conditions, fair comparison, benchmark, model showdown, model benchmark, compare fairly, two models, which is better, side by side, repeated runs, ab test models, error bars]
tags:
  activity: [testing, ai-engineering]
  object: [claude-api]
  technique: [model-selection, verification]
status: active
alternatives: []
related: [strat-llm-app-evals]
superseded_by: none
source_url: https://www.anthropic.com/research/statistical-approach-to-model-evals
signals: {evidence: high, official: yes}
last_verified: 2026-12-11
---
## What
Protocol for "is model A or B better at my task" (Claude vs GPT/Gemini, Opus vs Fable, a robot arm, a game build):
1. Hold everything but the model fixed: same prompt, tools, harness, effort tier, hardware or scene.
2. Several items (tasks/prompts), several runs per item; average per item before comparing (sampling is noisy).
3. Score both models on the same items and compare the paired differences (removes item-difficulty noise); report
   mean difference with a 95% interval, not one winner clip.
4. Fix the grading rule before the runs (test suite, measured metric, blind human pick); grade blind when taste
   decides.
5. Log and disclose human interventions (refilled paint, restarted run) and cost/time per run.

## When to use / not
- Use: choosing a model for a recurring job, publishing a comparison, checking a vendor claim.
- Not: a one-off task where the default model already works (just use it); comparing skills/plugins on one model
  (strat-ab-test-skill-before-adoption, same idea).

## Pros / Cons
- Pros: separates real differences from luck; small item sets show only large gaps, which tells you when to stop.
- Cons: costs N x runs per model; physical setups make repeats slow.

## Notes
- Video 5xOdW1uoqLg #46 (same robot arm, same prompt, interventions disclosed) did steps 1 and 5 but showed a single
  run per model, so its verdict is one sample.

## Sources
- https://www.anthropic.com/research/statistical-approach-to-model-evals (repeated sampling, paired differences,
  error bars, power analysis; opened 2026-12-11)
- https://youtu.be/5xOdW1uoqLg (#46 [02:02-02:23])
