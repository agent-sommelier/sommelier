---
id: strat-claude-surface-by-delegation-level
type: strategy
title: Pick the Claude surface by job size and where the work ends
summary: "Pick surface by job size: chat -> create docs -> in apps -> Cowork schedules -> Claude Code on files -> many sessions; web/docs=Cowork."
keywords: [which claude, cowork, claude code, usage map, delegate, hand off work, choose surface, cowork or code, where to start, job size, which claude product, chat or cowork, app or terminal, non coder claude]
tags:
  activity: [meta, planning]
  object: [claude-code, claude-app]
  technique: [cloud-session, scheduling]
status: active
alternatives: []
related: [strat-local-cloud-handoff-teleport]
superseded_by: none
source_url: https://youtu.be/FXmf7Du3564
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Escalation ladder (the bigger the job, the further out):
1. Ask - one claude.ai window (feat-claude-app-cowork-unified).
2. Make - Docs/Slides/Design/Sheets/Whiteboards/Data (feat-claude-app-create-surfaces).
3. Inside apps you already use - Google Workspace, Word, Adobe/Box, Chrome panel (feat-claude-in-office-apps).
4. Delegate - Cowork scheduled tasks, phone notifications (feat-cowork-scheduled-tasks).
5. Your computer - Claude Code desktop/CLI for local files and site code (no terminal knowledge needed in Desktop).
6. Team of Claudes - several sessions messaging each other (feat-agent-view-and-teams); start with two.
Rule of thumb: work that ends in web pages and documents -> Cowork; work that must touch your files or site code ->
Claude Code. Payments, passwords, logins, transfers, submits stay manual.

## When to use / not
- Use: choosing where to start a non-trivial task, explaining Claude options to non-developers.
- Not: choosing between Claude Code features (see feature entries directly).

## Notes
- Each extra session/delegation drains plan limits proportionally.
- Local sessions stop when the laptop sleeps; for work that must survive use cloud sessions/scheduled tasks
  (the creator uses an always-on Mac mini instead).

## Cases
- Sales-team member tested one task per surface: terms summary in claude.ai (accurate on spot-check, missed an
  auto-renewal nuance); slide condensing in Cowork (under 3 min, some figures wrong); CSV merge to Excel in Claude Code
  (about 8 min, one duplicate missed). Conclusion: chat for thinking, Cowork for document deliverables, Claude Code for
  heavy data and file operations; agentic surfaces use more of the plan (Classmethod, 2026-04-20).

## Sources
- https://dev.classmethod.jp/articles/claude-ai-vs-cowork-vs-code-comparison/ (Classmethod DevelopersIO, 2026-04-20; same
  task types tried on claude.ai, Cowork and Claude Code; usage cost differs by surface)
- https://youtu.be/FXmf7Du3564 (Honjaps, 2026-11-20, 789k views; map [00:45], Cowork vs Code [05:25]-[05:45], team [06:36]-[07:21])
