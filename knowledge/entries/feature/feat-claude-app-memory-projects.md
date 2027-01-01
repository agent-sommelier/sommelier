---
id: feat-claude-app-memory-projects
type: feature
title: "claude.ai memory by topic and Projects as one conversation"
summary: "claude.ai Settings > Memory: edit/delete memory by topic, sensitive topics opt-in (Aug 2026); redesigned Projects run sub-threads (beta)."
keywords: [memory settings, manage memory, memory by topic, sensitive topics, project, claude app memory, delete memory, claude.ai memory, forget this, project threads, claude.ai projects, sub threads, projects redesign, remembers about me, what claude knows]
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
last_verified: 2027-01-02
---
## What
- Memory (Aug 25 2026): Settings > Memory lists memories under topics; read, edit or delete each. Sensitive topics
  (e.g. health) are off by default and saved only with "include sensitive topics in memory" on.
- Projects redesigned "from folder to conversation" (Sep 17 2026, beta for select Pro/Max, waitlist): a coordinator
  chat sends work to threads that run as cloud sessions and report back. Since Dec 22 2026 (beta, Pro/Max/Ultra)
  projects can message each other, after an Allow once / Always allow prompt.
- Memory is on by default for most Team and Enterprise orgs created on or after Oct 31 2026.

## When to use / not
- Use: when your role/context changes, edit the memory list first instead of re-explaining in every chat.
- Not: for Claude Code project rules - use CLAUDE.md (feat-memory-claude-md).

## vs alternatives
- feat-memory-claude-md: Claude Code's file-based memory. feat-cloud-sessions-projects: Claude Code side of Projects.

## Sources
- https://claude.com/resources/articles/claudes-memory-works-everywhere-and-you-decide-whats-in-it
- https://claude.com/resources/articles/projects-redesigned
- https://claude.com/changelog/projects-can-message-each-other
- https://youtu.be/FXmf7Du3564 (Honjaps, 2026-11-20; map zone 1 [01:39]-[02:08])
