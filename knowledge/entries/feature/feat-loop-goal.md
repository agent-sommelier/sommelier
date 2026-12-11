---
id: feat-loop-goal
type: feature
title: "/loop (in-session recurring prompts) and /goal (work until condition met)"
summary: "/loop 5m <prompt> repeats in the open session (cron tools, 1-min min); /goal <condition> keeps Claude working until an evaluator says done."
keywords: [loop, repeat prompt, polling, goal, done condition, keep working, auto repeat, every few minutes, keep checking, keep working until, until condition met, run until done, check periodically, check back later, repeat every hour]
tags:
  activity: [automation, coding]
  object: [claude-code]
  technique: [scheduling, verification]
status: active
alternatives: [feat-scheduled-tasks-desktop, feat-scheduled-tasks-cloud]
related: [strat-ralph-loop-external-checks, strat-spec-prompt-priorities-done-condition]
superseded_by: none
source_url: https://code.claude.com/docs/en/scheduled-tasks.md
signals: {official: yes}
last_verified: 2026-12-11
---
## /loop
- `/loop [interval] [prompt]`, units s/m/h/d (`/loop 5m check the deploy`, `... every 2 hours`). No interval =
  Claude self-paces 1 min-1 h. Bare `/loop` runs `.claude/loop.md` / `~/.claude/loop.md` or a maintenance prompt.
- Tools CronCreate/CronList/CronDelete; max 50 per session; recurring tasks expire after 30 days.
- Runs only while the session is open and idle; no catch-up; up to 30 min jitter. Stop fixed loops by telling Claude "cancel ...".
- Disable: `CLAUDE_CODE_DISABLE_CRON=1`.

## /goal
- `/goal <condition>` (<=4,000 chars): after each turn a small fast model checks the condition; Claude keeps going
  until met, judged impossible, or unrecoverable error. `/goal` shows status, `/goal clear` stops. One goal per session.
- Headless: `claude -p "/goal ..." --output-format stream-json --verbose`.
- Bound it: add "or stop after 20 turns". Evaluator only sees the conversation (can't run commands) - make Claude
  print test output as evidence. Unavailable when `disableAllHooks`/`allowManagedHooksOnly`.

## When to use / not
- /loop: babysit a deploy/PR/CI during a session. /goal: unattended "until tests pass" runs (Anthropic best practice).
- Not: work that must survive closing the session (use scheduled tasks).

## vs alternatives
- feat-hooks: a Stop hook (exit 2) is the scriptable equivalent of /goal.
- feat-scheduled-tasks-desktop / feat-scheduled-tasks-cloud: persistent schedules.

## Sources
- https://code.claude.com/docs/en/scheduled-tasks.md
- https://code.claude.com/docs/en/goal.md
