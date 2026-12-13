---
id: tool-claude-squad
type: tool
title: Claude Squad - parallel agent sessions in tmux + worktrees
summary: "TUI that runs multiple Claude Code/Codex/OpenCode agents in separate git worktrees and tmux sessions; review and push each."
keywords: [claude squad, parallel sessions, worktree, multi-session, tmux, tmux sessions, parallel agents terminal, agents in worktrees, terminal ui, multiple agents, codex agents, several claude sessions, manage many agents]
tags:
  activity: [coding, meta]
  object: [claude-code, codebase]
  technique: [worktree, subagent]
status: active
alternatives: [tool-orca, tool-vibe-kanban, tool-t3-code]
implements: [strat-parallel-sessions-worktrees]
superseded_by: none
source_url: https://github.com/smtg-ai/claude-squad
install: "brew install claude-squad (needs tmux; WSL on Windows)"
signals: {stars: 8960, last_commit: 2026-11-13, official: no}
last_verified: 2026-12-13
---
## What
`cs` creates an isolated worktree per task, launches the agent in a tmux pane, lets you switch, diff, auto-yes, and
commit/push per session.

## When to use / not
- Use to run 2-6 independent tasks in parallel from the terminal.
- On native Windows needs WSL (tmux). Claude Code's own worktree flag / desktop app parallel sessions may be enough.

## Pros / Cons
- + Simple, terminal-native, agent-agnostic.
- - tmux dependency; auto-yes mode removes approval safety; slower development pace in late 2026.

## vs alternatives
- tool-orca: full desktop/mobile app for agent fleets; prefer for GUI and remote control.
- tool-vibe-kanban: kanban board UI; sunsetting - do not adopt.

## Sources
- https://github.com/smtg-ai/claude-squad
- https://dev.to/stevengonsalvez/claude-squad-run-multiple-ai-agents-in-parallel-without-the-mess-1hfl (Steven Gonsalvez, April/July, year not shown; runs several agents in one repo, reviews each diff; for independent tasks only, needs tmux, AGPL licence; impressions, no measurements)
