---
id: feat-scheduled-tasks-cloud
type: feature
title: "Cloud scheduled tasks (formerly Routines)"
summary: "Saved prompt + repos + connectors that run on Anthropic cloud by cron, one-off time, HTTP API or GitHub events; create via /schedule."
keywords: [cloud schedule, routines, scheduled task, schedule, cron, github trigger, automation, every morning, nightly, run when pc off, laptop closed, weekly job, daily at 9, morning summary]
tags:
  activity: [automation, devops]
  object: [claude-code, github]
  technique: [scheduling, mcp]
status: active
alternatives: [feat-scheduled-tasks-desktop]
related: [strat-orchestrator-workstream-delegation, strat-agent-pr-wip-limit, skill-anthropic-morning]
implements: [strat-headless-cron-pipelines]
superseded_by: none
source_url: https://code.claude.com/docs/en/routines.md
signals: {official: yes}
stage: preview
last_verified: 2026-12-11
---
## What
Research preview (GA for Chat/Cowork on unified Enterprise). Pro, Max, Ultra, Team, Enterprise.
Create at claude.ai/code/routines, in Desktop, or CLI `/schedule` (e.g. `/schedule daily PR review at 9am`,
`/schedule tomorrow at 9am, summarize yesterday's merged PRs`). Manage: `/schedule list|update|run`.
Triggers: Schedule (presets or custom cron, min 1 hour; one-off), API (`/fire` endpoint with bearer token, beta header
`experimental-cc-routine-2026-04-01`), GitHub events (PRs, releases; needs Claude GitHub App).

## When to use / not
- Use: nightly reviews, weekly reports, PR triage, anything that must run with the laptop closed.
- Prompt pattern for a PR-review task (GitHub "PR opened" trigger): read the description and full diff (`gh pr diff`)
  plus surrounding code; `gh pr checkout`; install deps and run the existing tests and linter ("if they can't run,
  say why - don't guess"); look, in order, for correctness bugs, security issues, behavior changes not in the
  description, missing tests; comment. The create dialog warns the task uses connectors without pausing.
- Small loops beat one giant prompt for long projects: daily spec-vs-code check, hourly merge-conflict fixer,
  15-min merge sweep (strat-agent-pr-wip-limit, strat-orchestrator-workstream-delegation).
- Not: needs local files/apps (Desktop tasks); sub-hour polling (/loop).

## Notes
- Each run = fresh clone in a cloud environment (default: limited network + package managers allowlist).
- All connected connectors included by default - remove unneeded ones to limit blast radius.
- Runs use auto mode by default; count against your account's usage; belong to your account (not shared).
- GitHub webhook events have per-task/account hourly caps; excess dropped.
- Team/Enterprise: admin toggle Organization settings > Capabilities > Remote sessions.

## vs alternatives
- feat-scheduled-tasks-desktop: local machine, local files. feat-loop-goal: session-scoped.
- feat-cowork-scheduled-tasks: claude.ai/Cowork equivalent for non-code work (docs, inbox, bookkeeping).

## Sources
- https://code.claude.com/docs/en/routines.md
- https://code.claude.com/docs/en/desktop-scheduled-tasks.md
- https://www.youtube.com/watch?v=O7DN7V65F4k (Maddy Zhang 2026-12-06; PR-review task prompt [10:26]-[11:10])
- https://www.youtube.com/watch?v=OU0iA4Xo3Xw (Factory/Dex Horthy 2026-11-10; small loops [49:53]-[51:34])
