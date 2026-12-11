---
id: skill-anthropic-morning
type: skill
title: morning (Anthropic morning brief skill)
summary: "Installed app skill: renders your morning brief (calendar, mail, tasks) as a styled HTML artifact, or schedules it every weekday."
keywords_ko: [모닝브리핑, 아침브리핑, 오늘일정, 일정브리핑, 하루요약, 브리핑, 아침요약]
tags:
  activity: [communication, automation]
  object: [google-workspace, claude-app]
  technique: [artifact]
status: active
alternatives: []
related: [strat-email-triage-draft-replies]
superseded_by: none
source_url: https://claude.ai
signals: {official: yes}
last_verified: 2026-12-11
---
## What
`anthropic-skills:morning`, shipped with the Claude desktop app (installed on the user's machine as of 2026-12-11).
Run it with `/morning` or "show my morning brief": it gathers today's items from connected sources (calendar, mail)
and renders a styled HTML artifact; it can also set itself up as a recurring weekday task.

## When to use / not
- Use: an explicit request to run, see or set up the morning brief. Connect Gmail/Calendar first
  (mcp-google-workspace-connectors).
- Not: a plain question about today's schedule - answer it directly (the skill's own trigger rule).

## Notes
- Scheduled runs use the app's scheduled tasks (feat-cowork-scheduled-tasks / feat-scheduled-tasks-cloud); the brief
  only reads - replies go through strat-email-triage-draft-replies with a human send.

## Sources
- Session skill listing (Claude desktop, 2026-12-11): description of `anthropic-skills:morning`.
