---
id: feat-scheduled-tasks-desktop
type: feature
title: Desktop (local) scheduled tasks
summary: Claude Desktop starts a fresh local session on a schedule with your files and MCP tools; runs only while app open and PC awake.
keywords: [scheduled task, schedule, desktop schedule, run daily, run weekly, recurring report, local schedule, desktop scheduled task, local scheduled task, every day, schedule locally, daily at, this pc, local mcp]
tags:
  activity: [automation]
  object: [claude-code, claude-app]
  technique: [scheduling]
status: active
alternatives: []
superseded_by: none
source_url: https://code.claude.com/docs/en/desktop-scheduled-tasks.md
signals: {official: yes}
os: [macos, windows]
last_verified: 2026-12-11
---
## What
Code tab > Scheduled > New task, toggle "Only on this computer", pick folder, schedule (Hourly/Daily/Weekdays/Weekly/
Manual/Custom cron in local time), permission mode and model. Or just ask Claude in a local Desktop session
("set up a daily code review at 9am", "remind me at 3pm tomorrow"). Prompt stored at
`~/.claude/scheduled-tasks/<task-name>/SKILL.md` (edit takes effect next run); MCP tools `create_scheduled_task` etc.

## When to use / not
- Use: recurring work needing local files, local MCP config, or desktop apps (briefings, dependency audits).
- Not: must run when PC is off or on GitHub/API events (cloud tasks); quick in-session polling (/loop).

## Notes
- Requires Desktop 1.1.5368+. Forms enforce >=1h; Claude can set 1-minute intervals or one-time runs.
- Missed runs: on wake, one catch-up run for the latest missed slot (last 7 days) - write prompts that check the date.
- Avoid stalls: click "Run now" once and "always allow" the prompts; or set task mode to Accept edits/auto.
- Option "Worktree" gives each run an isolated checkout. Fable models may need usage credits or runs are skipped.
- Enable "Keep computer awake" in settings; lid close still sleeps.

## vs alternatives
- feat-scheduled-tasks-cloud: Anthropic cloud, fresh repo clone, API/GitHub triggers, min 1h.
- feat-loop-goal: `/loop` inside an open session, 1-minute granularity, dies with the session.

## Sources
- https://code.claude.com/docs/en/desktop-scheduled-tasks.md
