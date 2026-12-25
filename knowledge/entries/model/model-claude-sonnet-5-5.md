---
id: model-claude-sonnet-5-5
type: model
title: Claude Sonnet 5.5
summary: "Legacy since Dec 21 2026 (Sonnet 5.6 replaces it); keep for thinking-off (between_tools) code or 300K batch output; $2/$10."
keywords: [sonnet, everyday coding, fast model, cost effective, subagent model, sonnet 5.5, balanced model, cost effective model, mid-tier model, opus or sonnet, cheaper than opus, daily driver model, quick responses]
tags:
  activity: [coding, data-analysis, writing, ai-engineering]
  object: [claude-api, claude-code]
  technique: [model-selection]
status: superseded
alternatives: []
superseded_by: [model-claude-sonnet-5-6]
source_url: https://platform.claude.com/docs/en/models/sonnet-5-5/overview
models: [claude-sonnet-5-5]
signals: {official: yes, released: 2026-09-28}
stage: ga
last_verified: 2026-12-26
---
## What
- API id `claude-sonnet-5-5`. Legacy since 2026-12-21 (docs: consider migrating to Sonnet 5.6); since Claude Code
  v2.1.354 `sonnet` means Sonnet 5.6, also as Foundry default.
- 1M context, 128K output, cutoff Jun 2026. Adaptive thinking on by default; lowest setting `between_tools`
  (no up-front thinking, at high effort or below). API default effort `high`.
- $2 in / $10 out per MTok; cache read $0.10; 5m write $2.50, 1h write $4; batch -50%.
- temperature/top_p/top_k return 400.

## When to use / not
- Keep only where Sonnet 5.6 does not fit yet: requests with thinking off (`between_tools`), batch output >128K,
  Sonnet 5.5 as advisor, or an evaluated pipeline (pin `claude-sonnet-5-5`). Default fallback for Sonnet 5.6
  bio/cryptanalysis refusals.
- Before 2026-12-21 the pick for: code generation, routine features/bugfixes, data analysis, content, agentic tool use where latency matters;
  good subagent model for exploration/review; `opusplan` pairs it with Opus planning.
- Not: hardest long-horizon problems (Opus 5.5/Fable 5.2); ultra-high-volume classification (Haiku 5.5).

## Notes
- Recommended replacement for retired Sonnet 4.5/4 and 3.x Sonnets. Retirement not sooner than 2027-09-28.

## vs alternatives
- model-claude-sonnet-5-6: same price, FrontierCode 2.0 52.1% vs 42.2%, default effort medium (cheaper per task).
- model-claude-opus-5-5: deeper, 2x price. model-claude-haiku-5-5: far cheaper, fastest.

## Sources
- https://platform.claude.com/docs/en/models/sonnet-5-5/overview (legacy notice, specs)
- https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6 (successor's evals vs 5.5)
- https://platform.claude.com/docs/en/about-claude/model-deprecations
