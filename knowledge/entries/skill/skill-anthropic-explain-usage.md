---
id: skill-anthropic-explain-usage
type: skill
title: explain-usage (Anthropic skill - where this session's tokens went)
summary: "Installed official skill: explains where the current session's tokens went with one simple chart in plain language."
keywords: [usage, tokens, token usage, usage breakdown, cost, limits, explain usage, where tokens went, token breakdown, session tokens, explain my usage, spent too much, usage chart, what used tokens]
tags:
  activity: [meta]
  object: [usage-cost, claude-code]
  technique: [context-management]
status: active
alternatives: [tool-ccusage]
related: [strat-cost-reduction-checklist]
superseded_by: none
source_url: https://claude.ai
signals: {official: yes}
last_verified: 2026-12-11
---
## What
`anthropic-skills:explain-usage`: triggered by "explain my usage", "where did my tokens go"; produces a usage
breakdown of this session with one chart in plain language.

## When to use / not
- Use: a quick, readable answer about the current session.
- Not: plan-limit status or attribution across sessions - run `/usage` (feat-usage-costs-limits); multi-day history -
  tool-ccusage.

## vs alternatives
- tool-ccusage: local JSONL logs, daily/monthly/5h-block reports across sessions.
- plugin-claude-hud: live statusline view while working.
- Built-in `/usage`: plan bars, attribution to skills/subagents/MCP, recommendations with `f` to fix.

## Sources
- Session skill listing (Claude desktop, 2026-12-11): description of `anthropic-skills:explain-usage`.
