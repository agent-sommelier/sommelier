---
id: strat-review-system-eval-metrics
type: strategy
title: "Tune an AI code reviewer with three numbers: incident-bug recall, action rate, rounds-to-pass"
summary: "Measure AI review by recall on past incident bugs, share of findings acted on, review rounds until pass; change one thing at a time."
keywords: [review evaluation, review quality, review bot, tune review bot, false positives, incident, review rounds, code review, ai reviewer, tune reviewer, incident recall, reviewer good, evaluate reviewer, review bot noisy, too many comments]
tags:
  activity: [code-review, testing, ai-engineering]
  object: [codebase, github]
  technique: [verification, subagent]
status: active
alternatives: []
related: [strat-writer-reviewer-simplify-pass]
superseded_by: none
source_url: https://www.youtube.com/watch?v=ghg9q7ptPtg
signals: {evidence: high, official: yes}
last_verified: 2026-12-11
---
## What
Method the Claude Code Review team used to tune its reviewer (applies to any AI review setup: `/code-review`, review
subagents, custom bots).
1. Recall on what matters: build an eval from your own past PRs whose bug caused an incident; count how many the
   reviewer catches. Incidents change team behaviour, not "every issue under the sun".
2. Action rate: log what engineers do with each finding (fixed / said wrong / didn't matter). Guards against
   "flag everything" gaming recall. Anthropic reports <1% of findings marked incorrect (Mar 2026).
3. Rounds-to-pass: count review rounds until a PR passes; with agent authors fixing whatever is flagged, loops run
   away. Diff-focused re-review + fanning out one bug to the same pattern across the PR lifted one-round passes 65% -> 78%.
- Tune one change at a time; keep only what improves the three numbers. Put org-specific rules in `REVIEW.md`
  instead of the base reviewer (avoids overfitting to your evals).

## When to use / not
- Use: adopting or customizing an AI reviewer; deciding whether review bots earn their noise.
- Not: tiny teams without incident history - start with action rate only.

## Pros / Cons
- Pros: ties review quality to outcomes; catches runaway review-fix loops early.
- Cons: needs labeled incident PRs and finding outcomes; vendor-reported numbers.

## Notes
- Anti-patterns seen inside Anthropic: half a dozen to ten uncoordinated bots on one PR, disagreeing; agent author +
  agent reviewer running dozens (up to 50) rounds with severe intent drift. Use one coordinated reviewer and cap rounds.
- Context: Anthropic's monorepo went from ~2,500 to 30,000+ merged changes/day (May -> Sep 2026), so human "LGTM"
  skims of large PRs no longer work as the gate.

## Sources
- https://www.youtube.com/watch?v=ghg9q7ptPtg (Claude, "Claude Code Review, explained" 2026-12-10; metrics [02:24]-[03:48], loops [03:33]-[04:09], numbers [04:20]-[05:15], lessons [05:58]-[06:16])
- https://claude.com/product/code-review
