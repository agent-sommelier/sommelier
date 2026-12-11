---
id: feat-output-styles-statusline
type: feature
title: Output styles and custom status line
summary: "Output styles swap response style (Explanatory, Learning, Concise, custom .md); statusLine runs a script showing model, context %, cost."
keywords: [output style, status line, response style, learning mode, context display, status bar, explanatory, concise style, custom status line, bottom of terminal, context percent, learn while coding, explain as it codes, reply tone, shorter answers]
tags:
  activity: [meta]
  object: [claude-code]
  technique: [prompting, context-management]
status: active
alternatives: []
superseded_by: none
source_url: https://code.claude.com/docs/en/output-styles.md
signals: {official: yes}
last_verified: 2026-12-11
---
## Output styles
- Built-in: Default, Proactive, Concise, Explanatory, Learning. Select `/output-style <style>`, `/config`, or `outputStyle`.
- Custom: Markdown in `~/.claude/output-styles/` or `.claude/output-styles/`; frontmatter `name`, `description`,
  `keep-coding-instructions` (default false), `force-for-plugin`. Restart terminal after editing.
- Styles are instructions, not guarantees.

## Status line
- `statusLine: {"type": "command", "command": "..."}` in settings; `/statusline <description>` generates a script,
  `/statusline delete` removes it. Script reads session JSON on stdin and prints lines (ANSI, OSC 8 links).
- Useful fields: `model.display_name`, `context_window.used_percentage`, `cost.total_cost_usd`,
  `rate_limits.five_hour.used_percentage` / `seven_day` (Pro/Max/Ultra), `effort.level`, `pr.number`.

## When to use / not
- Output style: learning a codebase (Explanatory/Learning), terse replies (Concise), non-coding personas.
- Status line: always-visible context % and rate-limit gauges to know when to /compact or /clear.
- Not: UI panes or interactive widgets (use mods).

## Notes
- Windows: use forward slashes in the command path. Script must exit 0. `disableAllHooks` also disables custom status line.

## vs alternatives
- feat-mods: can draw full panes/bands and redraw built-in UI.

## Sources
- https://code.claude.com/docs/en/output-styles.md
- https://code.claude.com/docs/en/statusline.md
