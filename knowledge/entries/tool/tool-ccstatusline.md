---
id: tool-ccstatusline
type: tool
title: ccstatusline - customizable Claude Code statusline
summary: "Interactive TUI to build a Claude Code statusline from widgets: model, git, tokens, context %, session cost, block timer, powerline."
keywords: [status line, statusline, customize statusline, powerline, status bar, ccstatusline, statusline widgets, session cost display, show token usage, custom status widgets, bottom bar]
tags:
  activity: [meta]
  object: [claude-code, usage-cost]
  technique: [context-management]
status: active
alternatives: [tool-ccusage]
superseded_by: none
source_url: https://github.com/sirmalloc/ccstatusline
install: "npx ccstatusline@latest"
signals: {stars: 13768, last_commit: 2026-12-07, official: no}
last_verified: 2026-12-13
---
## What
Runs a config TUI, writes `statusLine` into settings.json; widgets for model, git branch/changes, token counts,
context length/percent, cost, session clock, custom commands; multiple lines and themes.

## When to use / not
- Use when you want a tailored, always-visible status line.
- The `statusline-setup` agent built into Claude Code can also write a simple custom one.

## Pros / Cons
- + Very configurable, active, Windows-friendly (Node).
- - Runs on every statusline refresh (small CPU); overwrites existing statusLine.

## vs alternatives
- plugin-claude-hud: shows running tools/subagents/todos; prefer for agent-heavy sessions.
- tool-ccusage: reports, not display; complementary.

## Sources
- https://github.com/sirmalloc/ccstatusline
- https://code.claude.com/docs/en/statusline (Anthropic Claude Code docs, read 2026-12-13; names it among community projects with pre-built themed configurations, next to the built-in custom status line)
