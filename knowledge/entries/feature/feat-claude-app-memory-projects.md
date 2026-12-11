---
id: feat-claude-app-memory-projects
type: feature
title: "claude.ai memory by topic and Projects as one conversation"
summary: "claude.ai Settings > Memory: edit/delete memory by topic, sensitive topics opt-in (Aug 2026); redesigned Projects run sub-threads (beta)."
keywords_ko: [메모리설정, 기억관리, 주제별기억, 민감주제, 프로젝트, 클로드앱메모리, 기억삭제]
tags:
  activity: [meta]
  object: [claude-app]
  technique: [memory, cloud-session]
status: active
stage: beta
alternatives: []
related: [feat-memory-claude-md, feat-cloud-sessions-projects, strat-claude-app-context-layers, skill-notebooklm, skill-anthropic-app-provided-skills]
superseded_by: none
source_url: https://claude.com/resources/articles/claudes-memory-works-everywhere-and-you-decide-whats-in-it
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- Memory (Aug 25 2026): Settings > Memory lists memories under topics; read, edit or delete each. Sensitive topics
  (e.g. health) are off by default and saved only with "include sensitive topics in memory" on.
- Projects redesigned "from folder to conversation" (Sep 17 2026, beta for select Pro/Max, waitlist): a coordinator
  chat sends work to threads that run as cloud sessions and report back.

## When to use / not
- Use: when your role/context changes, edit the memory list first instead of re-explaining in every chat.
- Not: for Claude Code project rules - use CLAUDE.md (feat-memory-claude-md).

## vs alternatives
- feat-memory-claude-md: Claude Code's file-based memory. feat-cloud-sessions-projects: Claude Code side of Projects.

## Sources
- https://claude.com/resources/articles/claudes-memory-works-everywhere-and-you-decide-whats-in-it
- https://claude.com/resources/articles/projects-redesigned
- https://youtu.be/FXmf7Du3564 (혼잡스, 2026-11-20; map zone 1 [01:39]-[02:08])
