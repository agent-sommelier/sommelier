---
id: feat-checkpointing-rewind
type: feature
title: "Checkpoints and /rewind"
summary: "Every prompt checkpoints Claude's file edits; /rewind (Esc Esc) restores code, conversation or both, or summarizes from a point."
keywords: [checkpoint, rewind, undo, restore, revert changes, roll back, undo changes, undo edits, restore code, go back, claude broke it, previous version, esc esc]
tags:
  activity: [coding, debugging]
  object: [claude-code]
  technique: [context-management]
status: active
alternatives: [feat-context-compaction]
related: [strat-scripted-batch-edits]
implements: [strat-rewind-instead-of-correcting]
superseded_by: none
source_url: https://code.claude.com/docs/en/checkpointing.md
signals: {official: yes}
last_verified: 2027-01-02
---
## What
`/rewind` (alias `/undo`) or double `Esc` on an empty prompt. Options: Restore code and conversation, Restore
conversation, Restore code, Summarize from here / Summarize up to here (targeted compaction).
Snapshots kept for the 100 most recent checkpoints, swept ~30 days later (`cleanupPeriodDays`).

## When to use / not
- Use: Claude went down a wrong path - rewind and re-prompt instead of arguing in context; try alternatives cheaply.
- Not a replacement for git: commit before risky work.

## Notes
- Once Claude edited a file with its edit tools, /rewind also undoes later Bash changes to it; files changed only by
  Bash are not tracked. Subagent edits: rewinding restores only files Claude itself already edited. Also not tracked:
  symlinked/hard-linked files, background `/code-review --fix` edits. Restore can discard external edits to tracked
  files; mid-turn messages show "No code restore"; after `/clear` a `/resume <id> (previous session)` entry appears.
- Agent SDK offers file checkpointing too.

## vs alternatives
- feat-context-compaction: "Summarize from here" frees context without losing earlier turns' outcome.

## Sources
- https://code.claude.com/docs/en/checkpointing.md
