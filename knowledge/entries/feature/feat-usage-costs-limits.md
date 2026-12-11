---
id: feat-usage-costs-limits
type: feature
title: "Plan usage limits, /usage, usage credits and cost reporting (official)"
summary: "Paid plans: 5-hour + weekly limits shared by claude.ai, Claude Code, Desktop; /usage shows bars, attribution, fixes; credits go past limits."
keywords: [usage, usage limit, rate limit, weekly limit, cost, pricing plan, extra usage, usage credits, hit the limit, 5-hour limit, plan limits, limit reset, remaining usage, ran out]
tags:
  activity: [meta]
  object: [usage-cost, claude-code, claude-app]
  technique: [context-management]
status: active
alternatives: [tool-ccusage, skill-anthropic-explain-usage]
related: [strat-cost-reduction-checklist, strat-prompt-cache-friendly-sessions]
superseded_by: none
source_url: https://code.claude.com/docs/en/costs
signals: {official: yes}
stage: ga
last_verified: 2026-12-11
---
## What
- Limits (Help Center): paid plans have a 5-hour session window from the first message and weekly limits across
  models (some plans also a separate Fable weekly limit); one pool for claude.ai, Claude Code and Desktop. Check in
  Settings > Usage. Usage grows with conversation length, features, model and effort.
- `/usage` in Claude Code: plan bars; attribution of recent usage to skills, subagents, plugins, MCP servers; rows
  for heavy `/loop` tasks; recommendations (>=10% share) and `f` to apply the ones it can (v2.1.305+); `d`/`w` toggles
  24h/7d. Session block = API-price estimate (not your bill on subscriptions); prompt-cache hit line.
- Usage credits: `/usage-credits` (Pro/Max/Ultra -> claude.ai Settings > Usage; Team/Enterprise -> admin or request)
  keeps work going past a limit, with a monthly spend cap.
- `/insights`: HTML report on how you work (friction, suggestions) from up to 200 recent local sessions.
- Orgs: Teams/Enterprise spend report + analytics dashboard; Console cost page and workspace limits; OpenTelemetry
  export (`monitoring-usage`) for per-user tokens/cost on any provider.
- "Session/weekly limit" messages are plan-wide (switching model does not help); "Opus/Sonnet limit" is per family.

## When to use / not
- Use: "why am I hitting limits", "where did usage go", "how do I keep working past the limit".
- Then apply strat-cost-reduction-checklist.

## vs alternatives
- tool-ccusage: multi-day local log reports; skill-anthropic-explain-usage: one-session plain-language chart.

## Sources
- https://code.claude.com/docs/en/costs ; https://code.claude.com/docs/en/monitoring-usage ; https://code.claude.com/docs/en/analytics
- https://support.claude.com/en/articles/11647753-understanding-usage-and-length-limits
