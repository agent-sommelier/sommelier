---
id: model-claude-sonnet-5-5
type: model
title: Claude Sonnet 5.5
summary: "Best speed/intelligence balance (Sep 28 2026): everyday coding, agents, data analysis; $2/$10 per MTok, 1M context, fast latency."
keywords: [sonnet, everyday coding, fast model, cost effective, subagent model, sonnet 5.5, balanced model, cost effective model, mid-tier model, opus or sonnet, cheaper than opus, daily driver model, quick responses]
tags:
  activity: [coding, data-analysis, writing, ai-engineering]
  object: [claude-api, claude-code]
  technique: [model-selection]
status: active
alternatives: []
superseded_by: none
source_url: https://platform.claude.com/docs/en/models/sonnet-5-5/overview
models: [claude-sonnet-5-5]
signals: {official: yes, released: 2026-09-28}
stage: ga
last_verified: 2026-12-11
---
## What
- API id `claude-sonnet-5-5`; Claude Code alias `sonnet` (v2.1.284+); default on Microsoft Foundry.
- 1M context, 128K output, cutoff Jun 2026. Adaptive thinking on by default; lowest setting `between_tools`
  (no up-front thinking, at high effort or below). API default effort `high`.
- $2 in / $10 out per MTok; cache read $0.10; 5m write $2.50, 1h write $4; batch -50%.
- temperature/top_p/top_k return 400.

## When to use / not
- Use: code generation, routine features/bugfixes, data analysis, content, agentic tool use where latency matters;
  good subagent model for exploration/review; `opusplan` pairs it with Opus planning.
- Not: hardest long-horizon problems (Opus 5.5/Fable 5.2); ultra-high-volume classification (Haiku 5.5).

## Notes
- Recommended replacement for retired Sonnet 4.5/4 and 3.x Sonnets. Retirement not sooner than 2027-09-28.

## vs alternatives
- model-claude-opus-5-5: deeper, 2x price. model-claude-haiku-5-5: far cheaper, fastest.

## Sources
- https://platform.claude.com/docs/en/models/sonnet-5-5/overview
- https://platform.claude.com/docs/en/about-claude/model-deprecations
