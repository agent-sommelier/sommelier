---
id: tool-ccusage
type: tool
title: ccusage - Claude Code usage and cost reports
summary: "CLI that parses local Claude Code JSONL logs into daily, monthly, session and 5-hour block token/cost reports; also a statusline."
keywords: [usage, token usage, cost, billing, usage report, ccusage, daily cost, monthly cost, token cost report, how much spent, spending report, token history]
tags:
  activity: [meta]
  object: [claude-code, usage-cost]
  technique: [context-management]
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/ccusage/ccusage
install: "npx ccusage@latest daily"
signals: {stars: 19819, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-13
---
## What
Reads `~/.claude/projects/**/*.jsonl` locally; commands `daily`, `monthly`, `session`, `blocks --live` (5h window),
`statusline`; JSON output; model breakdown; also Codex logs (`@ccusage/codex`).

## When to use / not
- Use to see where tokens/costs go, compare models, or track subscription window burn.
- For a quick in-session view, built-in `/usage` / `/cost` or the anthropic-skills explain-usage skill may suffice.

## Pros / Cons
- + Fully local, no account access, de-facto standard.
- - Cost figures are API-price estimates (subscription users pay flat); depends on log format staying stable; sees only local logs, not other devices or claude.ai.

## vs alternatives
- plugin-claude-hud: live context/agent HUD; complementary.
- tool-ccstatusline: statusline widgets (can show ccusage-like cost); prefer for always-on display.
- Claude-Code-Usage-Monitor (Maciek-roboblog, 8.8k): real-time terminal dashboard with burn-rate predictions; last push 2026-07.

## Sources
- https://github.com/ccusage/ccusage
- https://dev.to/stevengonsalvez/ccusage-finally-know-how-much-claude-code-is-actually-costing-you-1873 (Steven Gonsalvez, April/July, year not shown; uses it for historical per-project cost, reads only local logs; no measured figures)
- https://code.claude.com/docs/en/costs (Anthropic Claude Code docs, read 2026-12-13; session cost is computed locally at list price and is not relevant for billing on Pro and Max)
