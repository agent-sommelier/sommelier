---
id: plugin-claude-hud
type: plugin
title: claude-hud (jarrodwatts) - statusline HUD plugin
summary: "Plugin statusline showing context usage, active tools, running subagents and todo progress live in Claude Code."
keywords: [status line, statusline, context usage, hud, claude-hud, live context usage, active subagents, todo progress, context meter, context remaining, show running tools, terminal hud]
tags:
  activity: [meta]
  object: [claude-code, usage-cost]
  technique: [context-management]
status: watch
alternatives: [tool-ccstatusline, tool-ccusage, skill-anthropic-explain-usage]
superseded_by: none
source_url: https://github.com/jarrodwatts/claude-hud
install: "/plugin marketplace add jarrodwatts/claude-hud then /plugin install claude-hud and run /hud"
signals: {stars: 29371, last_commit: 2026-12-08, official: no}
last_verified: 2026-12-13
---
## What
Multi-line status line: context window %, tools in flight, subagents running, todo progress, git info. `/hud` wires
your statusLine setting after asking. Needs Node.js >= 22.18.

## When to use / not
- Use when you run subagent-heavy sessions and want to see context pressure and activity at a glance.
- Not needed if you only want cost/usage numbers (ccusage is enough).

## Pros / Cons
- + Plugin install, live agent/tool visibility.
- - Third-party plugin auto-update off by default; replaces any existing statusLine.

## vs alternatives
- tool-ccstatusline: highly configurable widget-based statusline (npx); prefer for custom layouts/powerline.
- tool-ccusage: historical usage/cost reports; complementary, not a HUD.

## Notes
- `watch`: no independent source found (December 2026).
- Publisher: third party (jarrodwatts) | Access: reads session data, transcript and git metadata; replaces the statusLine setting | Main risk: runs on every refresh; the README says it runs in a restricted Node process.

## Sources
- https://github.com/jarrodwatts/claude-hud
