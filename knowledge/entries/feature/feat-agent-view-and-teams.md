---
id: feat-agent-view-and-teams
type: feature
title: Agent view, background sessions, agent teams and cross-session messaging
summary: "Run many Claude sessions in parallel: claude agents / --bg dashboard (preview), agent teams with a lead (experimental), session messaging."
keywords: [agent view, background sessions, agent teams, parallel sessions, cross-session messaging, multi-agent, team lead, session dashboard, in the background, watch sessions, monitor sessions, several at once, many sessions, many claude windows, multiple claudes]
tags:
  activity: [coding, meta]
  object: [claude-code, codebase]
  technique: [subagent, worktree]
status: watch
alternatives: [feat-subagents, feat-dynamic-workflows, feat-cloud-sessions-projects]
related: [feat-worktrees, strat-claude-surface-by-delegation-level]
implements: [strat-parallel-sessions-worktrees, strat-agent-teams-adversarial-review, strat-orchestrator-workstream-delegation]
superseded_by: none
source_url: https://code.claude.com/docs/en/agents.md
signals: {official: yes}
stage: preview
last_verified: 2027-01-02
---
## What
- Agent view (research preview): `claude agents` opens one screen of all background sessions; dispatch with
  `claude --bg "<prompt>"`; `claude attach|logs|stop|respawn|rm <id>`; `/fork` copies the current session into a new
  background session; `/background` moves the current one. Background sessions edit in their own worktree.
- Agent teams (experimental, off by default): `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`; a lead splits work, teammates
  share a task list and message each other; display `teammateMode` auto|tmux|iterm2. Hooks: TeammateIdle, TaskCreated, TaskCompleted.
- Desktop app: one sidebar tracks every session grouped Needs input / Working / Completed (Nov 2026).
- Cross-session messaging (v2.1.224, Aug 2026; macOS/Linux first, native Windows v2.1.234+): Claude can list and
  message your other sessions (local, other machine, cloud) via ListAgents / SendMessage. Beginner pattern: start
  with two - a finder session hands findings to an organizer session, you only review.

## When to use / not
- Agent view: several independent tasks you hand off and check back on.
- Agent teams: Claude should plan, assign and supervise a group; partition files per teammate (no worktree isolation).
- Not: a quick side search (use a subagent) or 25+ uniform items (use a dynamic workflow).

## Notes
- Token use multiplies with each session. Teams: one team per session, no nesting, no `-p`, no rewind of teammates.
- Background sessions survive machine sleep but stop on shutdown; use cloud sessions/projects for work that must survive.
- By default background sessions commit and push (or open a draft PR) unless your git instructions say otherwise.
- Delete in agent view removes the Claude-created worktree including uncommitted changes; `claude rm` keeps worktree
  and row when uncommitted changes exist; deletion is refused with unpushed commits.
- The agents page lists five approaches, Projects included.

## vs alternatives
- feat-subagents: in-session, summary-only. feat-dynamic-workflows: script orchestration at scale.
- feat-cloud-sessions-projects: runs in the cloud, survives laptop off.

## Sources
- https://code.claude.com/docs/en/agents.md
- https://code.claude.com/docs/en/agent-view.md
- https://code.claude.com/docs/en/agent-teams.md
- https://code.claude.com/docs/en/whats-new/2026-w32
- https://www.youtube.com/watch?v=EuOg5f_Egns (Claude monthly 2026-11-23; desktop sidebar [03:22])
- https://youtu.be/FXmf7Du3564 (Honjaps, 2026-11-20; zone 6 [06:36]-[07:21])
