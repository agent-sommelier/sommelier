---
id: strat-hooks-format-guard-notify
type: strategy
title: "Starter hook set - auto-format, guard destructive commands, notify, re-inject after compaction"
summary: "Four small deterministic hooks power users run - PostToolUse format, PreToolUse block, Notification alert, SessionStart(compact) reminders."
keywords: [hook setup, auto format, block dangerous commands, notification, hook recipes, format on save, block rm -rf, notify when done, desktop notification, starter hooks, stop accidental delete, ping when done, prettier on save]
tags:
  activity: [automation, security]
  object: [claude-code]
  technique: [hooks]
status: active
alternatives: [strat-stop-hook-quality-gate]
superseded_by: none
source_url: https://dev.to/lukaszfryc/claude-code-hooks-complete-guide-with-20-ready-to-use-examples-2026-dcg
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
In `.claude/settings.json` (`hooks`); exit 2 = block (stderr goes to Claude), 0 = proceed.
- PostToolUse `Write|Edit`: formatter on the edited file, e.g.
  `jq -r '.tool_input.file_path' | xargs npx prettier --write 2>/dev/null; exit 0` (Boris: `bun run format || true`).
- PreToolUse `Bash`: grep the command for `rm -rf /`, `git push --force`, `git reset --hard`, `DROP TABLE` ->
  `echo "Blocked: use --force-with-lease" >&2; exit 2`.
- PreToolUse `Write|Edit`: block `.env`, `secrets/`, lockfiles.
- Notification (`permission_prompt|idle_prompt`): desktop alert (`osascript`, `notify-send`, PowerShell toast)
  so parallel sessions don't sit idle.
- SessionStart matcher `compact`: echo critical project reminders back after auto-compaction.
- Optional PostToolUse `Bash` audit log; async test run for changed test files.

## When to use / not
- Use: rules that must hold every time; keep each hook fast (<1 s) and boring.
- Not: preferences or judgment calls (put those in CLAUDE.md); heavy scripts on every tool call.

## Pros / Cons
- Pros: deterministic, unlike CLAUDE.md; saves CI round-trips; cheap.
- Cons: brittle regex guards are bypassable; a buggy hook blocks all work; event names change across versions -
  verify against the docs.

## Sources
- https://dev.to/lukaszfryc/claude-code-hooks-complete-guide-with-20-ready-to-use-examples-2026-dcg
- https://code.claude.com/docs/en/hooks-guide
- https://www.infoq.com/news/2026/01/claude-code-creator-workflow
