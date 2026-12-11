---
id: tool-vibe-kanban
type: tool
title: Vibe Kanban (BloopAI) - sunsetting
summary: "Kanban board that ran coding agents per card in worktrees; the project announced it is sunsetting. Do not adopt."
keywords: [vibe kanban, kanban, parallel agents, sunset, kanban board agents, agent task board, worktree per task, discontinued, still maintained]
tags:
  activity: [coding, planning]
  object: [claude-code, codebase]
  technique: [worktree]
status: deprecated
alternatives: []
superseded_by: [tool-claude-squad]
source_url: https://github.com/BloopAI/vibe-kanban
install: "npx vibe-kanban"
signals: {stars: 28961, last_commit: 2026-12-05, official: no}
last_verified: 2026-12-11
---
## What
Web UI where each task card spawns Claude Code/Codex in its own git worktree, with diff review and merge.

## When to use / not
- README banner: "Vibe Kanban is sunsetting" (vibekanban.com/blog/shutdown). Existing users should migrate.

## vs alternatives
- tool-orca: active GUI fleet manager; prefer.
- tool-claude-squad: terminal worktree manager; prefer for CLI users.
- multica-ai/multica (60k stars): self-hostable team board for coding agents; candidate replacement (unvetted).
- Replacement (2026-12-11): tool-claude-squad is the closest verified, active one (CLI, not a board); tool-orca is
  watch; built-in parallel sessions: feat-agent-view-and-teams (preview). No verified kanban-board equivalent.

## Sources
- https://github.com/BloopAI/vibe-kanban (README, 2026-12-11)
