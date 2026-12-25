---
id: feat-hooks
type: feature
title: Hooks (settings-file lifecycle hooks)
summary: "Deterministic shell/HTTP/prompt/agent/MCP-tool handlers on lifecycle events (PreToolUse, Stop, SessionStart) enforce rules Claude can't skip"
keywords: [hook, run automatically, enforce rules, auto format, notification, session start hook, block commands, pretooluse, posttooluse, every time, after every edit, prettier, deterministic, always run, auto lint]
tags:
  activity: [automation, meta, security]
  object: [claude-code]
  technique: [hooks, verification]
status: active
alternatives: [feat-mods, feat-memory-claude-md]
related: [feat-loop-goal, feat-permission-modes, feat-settings-what-claude-can-change]
implements: [strat-hooks-format-guard-notify, strat-stop-hook-quality-gate]
superseded_by: none
source_url: https://code.claude.com/docs/en/hooks-guide.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
`hooks` block in settings (`~/.claude/settings.json`, `.claude/settings.json`, `.claude/settings.local.json`, managed,
plugin `hooks/hooks.json`, skill/agent frontmatter). Handler types: `command`, `http`, `prompt`, `agent`, `mcp_tool`.
Events include: SessionStart, Setup, UserPromptSubmit, UserPromptExpansion, PreToolUse, PermissionRequest,
PermissionDenied, PostToolUse, PostToolUseFailure, PostToolBatch, Notification, Stop, StopFailure, SubagentStart,
SubagentStop, PreCompact, PostCompact, SessionEnd, InstructionsLoaded, ConfigChange, CwdChanged, FileChanged,
WorktreeCreate, WorktreeRemove, Elicitation, PreModelSwitch, PostModelSwitch, Interrupt (v2.1.335), TaskCreated,
TaskCompleted, TeammateIdle, MessageDisplay, PreSkillShellCommand.

## When to use / not
- Use: rules that must always hold (block `rm -rf`, protect files, run formatter after Edit, notify when idle,
  inject context at SessionStart, Stop hook exit 2 = "keep working until tests pass").
- Anthropic's rule: if a CLAUDE.md line keeps needing emphasis, turn it into a hook.
- Not: judgment-heavy guidance (CLAUDE.md/skills), UI changes (mods).

## Notes
- Exit code 2 blocks/feeds stderr back to Claude; JSON output gives fine-grained decisions (allow/deny/ask, additionalContext).
- Pitfall: exit 1 (or any other non-zero) is a NON-blocking error - the action proceeds, e.g. a TaskCompleted test
  hook that exits 1 lets the task be marked completed anyway. Most test runners exit 1 on failure, so wrap them:
  `npm test || exit 2`. Exceptions: hooks with `onFailure: "block"`.
- Per event: Stop exit 2 = keep working; TaskCompleted exit 2 = task not marked complete; PostToolUse exit 2 only shows
  stderr to Claude (the tool already ran). Layering: PostToolUse lint, TaskCompleted tests, Stop full suite
  (strat-stop-hook-quality-gate).
- Hooks run with your credentials; review project hooks. `claude -p` runs project hooks even in untrusted folders unless `--bare`.
- `${CLAUDE_PROJECT_DIR}` stays at launch root inside worktrees; read `cwd` from input JSON.
- `"disableAllHooks": true` turns off hooks, mods and custom status line.
- v2.1.354: `mcp_tool` hooks retry instead of blocking (`"onFailure": "block"` restores it); managed PostToolUse
  hooks can no longer turn a failed call into a success; reverted: SubagentStop hooks can no longer block or read
  structured output - use a PreToolUse hook on `StructuredOutput`.

## vs alternatives
- feat-mods: in-process JS, can draw UI and rewrite events. feat-memory-claude-md: advisory, not enforced.

## Sources
- https://code.claude.com/docs/en/hooks-guide.md
- https://code.claude.com/docs/en/best-practices.md
- https://code.claude.com/docs/en/hooks.md (exit code table)
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md (2.1.354 hook changes)
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, AIE 2026-11-12; hooks [12:20]-[13:19])
