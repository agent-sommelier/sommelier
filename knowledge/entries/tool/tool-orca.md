---
id: tool-orca
type: tool
title: Orca (stablyai) - fleet manager for agent CLIs
summary: "Desktop, mobile and remote app that runs a fleet of coding agents (Claude Code, Codex...) on your own subscriptions; very new."
keywords: [orca, parallel agents, multi-session, mobile control, orchestration, agent fleet, fleet of agents, agent cli fleet, coding agent fleet, own subscriptions, agents side by side, agents from phone, run many agents, manage agent sessions, codex and claude]
tags:
  activity: [coding, meta]
  object: [claude-code, mobile-app]
  technique: [worktree, subagent]
status: watch
alternatives: [tool-t3-code, tool-vibe-kanban]
superseded_by: none
source_url: https://github.com/stablyai/orca
install: "download from https://orca.dev/download"
signals: {stars: 172285, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
Created 2026-03. IDE-like app for launching and supervising many agent sessions ("bots") in parallel, with
worktrees, editor panels, plugin catalog, iOS/Android remote control.

## When to use / not
- Watch: evaluate if you regularly run 3+ agents in parallel and want GUI + phone control.
- Claude desktop app / Claude Code remote control already cover single-session mobile control.

## Pros / Cons
- + Multi-agent, cross-device, uses your existing subscriptions.
- - Extremely fast star growth (172k in 9 months) - treat as hype signal; new codebase controls your agent credentials and repos.

## vs alternatives
- tool-claude-squad: minimal tmux TUI; prefer for terminal-only.
- plugin-ruflo: coordinated swarms inside Claude Code; prefer when agents must collaborate on one task.
- tool-t3-code (96k): unit of work = conversation thread / approval / PR, models switchable mid-thread.
- Herdr (no entry, repo not verified): unit = terminal session, with state detection and remote reattach.
- All three are free OSS control planes; Orca's unit is a per-task git worktree with integrated review
  (browser/diff/editor). Subscriptions, APIs and remote compute cost extra (AI research summary shown by Heodeu AI).

## Sources
- https://github.com/stablyai/orca
- https://www.youtube.com/watch?v=DIOWx683NdU (Heodeu AI, 2026-12-08; comparison [10:10]-[11:06])
