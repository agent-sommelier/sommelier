---
id: strat-writer-reviewer-simplify-pass
type: strategy
title: Writer and reviewer split - run simplify and review before your own review
summary: "After Claude writes code, a fresh-context reviewer (/code-review, /simplify, reviewer subagent) finds and fixes issues before a human looks."
keywords: [writer reviewer, self review, simplify, code review, separate review, simplify code, fresh context review, reviewer pass, clean up code, second look, review before me, catch mistakes]
tags:
  activity: [code-review, coding]
  object: [codebase, github]
  technique: [subagent, skill, verification]
status: active
alternatives: []
superseded_by: none
source_url: https://marmelab.com/blog/2026/04/24/claude-code-tips-i-wish-id-had-from-day-one.html
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
1. Session A (writer) implements.
2. Before you review: `/simplify` (strip speculative abstractions, dead error handling) then `/code-review` (or a
   reviewer subagent / second session with no writer context) -> let Claude fix its own findings.
3. You review the cleaned diff; ask "why did you add this line?" for anything odd (ykdojo tip 40).
- Boris Cherny's team: slash commands spawn sub-agents for simplify and verify before every PR.
- Every: several specialised reviewer agents in parallel (security, perf, tests) merged into one prioritised list.

## When to use / not
- Use: every non-trivial PR; especially AI-generated code (tends to over-engineer).
- Not: tiny diffs; when a cross-model or human expert review is required anyway.

## Pros / Cons
- Pros: human review time drops; removes the bulk of over-engineering automatically.
- Cons: same-model blind spots remain; reviewer can introduce churn - keep scope to the diff.
- Loop risk: agent author + agent reviewer can run dozens of fix rounds with intent drift (Anthropic saw up to 50);
  cap rounds, re-review only the changed lines, and use one coordinated reviewer rather than many bots.

## vs alternatives
- strat-cross-model-review-codex: different model; stronger against shared blind spots.
- strat-agent-teams-adversarial-review: reviewers debate each other; costlier.

## Sources
- https://marmelab.com/blog/2026/04/24/claude-code-tips-i-wish-id-had-from-day-one.html
- https://www.infoq.com/news/2026/01/claude-code-creator-workflow
- https://every.to/guides/compound-engineering
- https://www.youtube.com/watch?v=ghg9q7ptPtg (Claude, Code Review explained 2026-12-10; loops [03:33]-[04:09])
