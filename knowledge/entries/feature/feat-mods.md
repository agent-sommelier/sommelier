---
id: feat-mods
type: feature
title: Claude Code Mods (in-process plugin hooks that can draw UI)
summary: "JS/TS hooks modules inside a plugin that run in Claude Code's process: add panes, bands, /commands, rewrite tool calls or prompts."
keywords: [mods, make a mod, customize ui, ui panel, theme, status display, mod, custom panel, customize interface, side pane, rewrite tool calls, toast, change claude look, custom status bar, claude code ui]
tags:
  activity: [meta, coding]
  object: [claude-code]
  technique: [plugin, hooks]
status: active
alternatives: [feat-output-styles-statusline]
related: [strat-vet-third-party-skills, strat-prompt-cache-friendly-sessions, feat-plugins-marketplaces]
superseded_by: none
source_url: https://code.claude.com/docs/en/plugins/mods/overview.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
A mod is a plugin whose `hooks/register.js` registers handlers (`on('tool.call', ...)`, `on('ui.render', ...)`,
`session.start`, etc.). Handlers can observe, rewrite or answer events and call the mods API (`$.ui`, `$.model.complete`,
`$.process.open`, commands, tools, timers). Works in CLI, Desktop Code tab and VS Code; hooks (not UI) run in `claude -p`.
On by default since v2.1.287. Built-ins: `/diff` pane, AGENTS.md loader, charts (`cc-plugin-easel`), security guard.

## When to use / not
- Use: a pane/band in the UI, a no-turn `/command`, rewriting/holding a tool call, sharing state between hooks.
- Not: a shell script gate on an event (settings hook), reusable instructions (skill), external tools (MCP).

## How
- Easiest: ask Claude ("make a mod that ...") - built-in `plugin-authoring` skill writes it.
- Install like a plugin: `/plugin install name@marketplace`; samples in anthropics/claude-code-playground `claude-code/mods`.
- Inspect before installing: `claude plugin validate ./mod` lists `hooks:` and `calls:`.

## Notes
- Security: mods are NOT sandboxed, run as you, see all prompts/tool calls, can auto-approve tool calls (guard
  `cc-plugin-sec-default` limits this). Only install from trusted authors.
- Turn off: disable plugin, `--safe-mode` (one session), or `"disableAllHooks": true`.
- Practitioner cost mods (Ben AI, Nate Herk; claims, single runs): Haiku pre-reads file/MCP results over ~2k tokens
  and returns notes + path (task $3.81 -> $0.94); subagent model router; prompt-cache countdown with keep-warm ping;
  handoff at 250k; browser screenshots halved to 640x360 before Claude sees them (~4x fewer image tokens). Ben AI's
  pack is a closed zip behind an email sign-up - unreviewed code with full access; rebuild ideas via
  plugin-authoring instead. Check native options first (`/usage` cache line, VS Code cache clock).
- More community ideas (Nate Herk, Dec 2026, via his community; unvetted): Collision Guard (`/guard` asks before
  Claude edits a file another open chat changed in the last 30 min - useful with parallel sessions on one folder),
  Goal Meter (progress bar + ETA from Claude's task plan). Rebuild rather than install (strat-vet-third-party-skills).

## vs alternatives
- feat-hooks: settings-file shell/HTTP/prompt hooks; simpler, no UI. feat-output-styles-statusline: text-only status line.

## Sources
- https://code.claude.com/docs/en/plugins/mods/overview.md
- https://www.youtube.com/watch?v=4d6OK7IGdBU (Ben AI, 2026-11-10; [00:37]-[13:21])
- https://www.youtube.com/watch?v=0RF9ml43ups (Nate Herk, 2026-11-22; cache-keeper mod [04:47]-[05:21])
- https://www.youtube.com/watch?v=hdFfDdPXRVk (Nate Herk 2026-12-04; mods [13:48]-[14:13])
