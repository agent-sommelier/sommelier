---
id: model-claude-sonnet-5-6
type: model
title: Claude Sonnet 5.6
summary: "Best speed/intelligence balance (Dec 21 2026): well-scoped coding, agents, data analysis; $2/$10 per MTok, default effort medium."
keywords: [sonnet, everyday coding, fast model, cost effective, subagent model, sonnet 5.6, balanced model, cost effective model, mid-tier model, opus or sonnet, cheaper than opus, daily driver model, quick responses, sonnet successor]
tags:
  activity: [coding, data-analysis, writing, ai-engineering]
  object: [claude-api, claude-code]
  technique: [model-selection]
status: active
alternatives: [model-claude-haiku-5-5]
superseded_by: none
source_url: https://platform.claude.com/docs/en/models/sonnet-5-6/overview
models: [claude-sonnet-5-6]
signals: {official: yes, released: 2026-12-21}
stage: ga
last_verified: 2027-01-02
---
## What
- API id `claude-sonnet-5-6` (Bedrock `global.anthropic.claude-sonnet-5-6`); Claude Code alias `sonnet` resolves to it;
  default on Microsoft Foundry and for `claude setup-token` tokens without a saved login (CI); default on the Free plan
  in the Claude apps.
- 1M context, 128K output, reliable knowledge cutoff Oct 2026. Adaptive thinking always on (cannot be disabled);
  API default effort `medium` (Sonnet 5.5: `high`).
- $2 in / $10 out per MTok; cache read $0.10; 5m write $2.50, 1h write $4; batch -50%.
- Launch evals (vendor, highest effort): FrontierCode 2.0 52.1% (Sonnet 5.5 42.2%), Terminal-Bench 4.1 67.9% (68.8%,
  slightly lower), AutomationBench 1.5 50.0% (35.0%). Low effort still beats Sonnet 5.5 at lower cost (announcement).

## When to use / not
- Use: bug fixes, targeted code generation, data analysis, content, visual understanding, agentic tool use where
  latency matters; subagent model for exploration and review; `opusplan` runs it for execution.
- Not: hardest long-horizon work (Opus 5.6, Fable 5.2); ultra-high-volume classification or routing (Haiku 5.5).
- Code that ran Sonnet 5.5 with thinking off (`between_tools`) gets a 400: move to adaptive thinking at `low` effort,
  and expect responses that start with thinking blocks that count toward `max_tokens`.

## Notes
- In Claude Code it pulls more tools into context and costs about 10% more at default settings (announcement).
- Breaking vs 5.5: editing earlier turns with thinking blocks returns 400; `schema_enforcement_failed` stop reason;
  nonstandard schema keywords 400; computer use needs `computer_toolset_20260801`; advisor tool rejects Sonnet 5.5 as
  advisor; MCP server names with a colon fail; no 300K batch output. Its thinking blocks carry over only to Opus 5.6.
- New `cryptanalysis` refusal category; default fallback for bio and cryptanalysis refusals goes to Sonnet 5.5.
  Retirement not sooner than 2027-12-21.

## vs alternatives
- model-claude-opus-5-6: deeper, 2x price. model-claude-haiku-5-5: far cheaper, fastest.

## Sources
- https://platform.claude.com/docs/en/models/sonnet-5-6/overview (ids, prices, cutoff, retirement)
- https://platform.claude.com/docs/en/models/sonnet-5-6/whats-new-sonnet-5-6 (breaking and behaviour changes)
- https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6 (benchmarks, Claude Code cost note, Free default)
- https://code.claude.com/docs/en/model-config.md (aliases, defaults per provider)
