---
id: plugin-claude-md-management
type: plugin
title: claude-md-management and claude-code-setup (Anthropic official)
summary: "Official plugins to audit/improve CLAUDE.md files and to scan a repo and recommend hooks, skills, MCP servers and subagents."
keywords: [claude.md, memory management, recommend settings, initial setup, claude-md-management, claude-code-setup, improve claude.md, recommend hooks, recommend mcp, repo setup, audit claude.md, outdated instructions, suggest subagents]
tags:
  activity: [meta]
  object: [claude-code, codebase]
  technique: [memory, hooks]
status: active
alternatives: []
related: [plugin-everything-claude-code]
superseded_by: none
source_url: https://github.com/anthropics/claude-plugins-official
install: "/plugin install claude-md-management@claude-plugins-official"
signals: {stars: 49572, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
- claude-md-management: audit CLAUDE.md quality, capture session learnings into it, keep it lean.
- claude-code-setup: analyzes a codebase and recommends tailored automations (hooks, skills, MCP servers, subagents).
- Related official: hookify (make hooks from conversation patterns), session-report (HTML usage report), receipts.

## When to use / not
- Use when onboarding a repo to Claude Code or when CLAUDE.md has grown stale/bloated.
- Not needed if the project already has curated memory and you only want a one-off `/init`.

## Pros / Cons
- + Official, low risk, small context.
- - Recommendations are generic starting points; review before installing what it suggests.

## vs alternatives
- plugin-everything-claude-code: ships ready-made rules/hooks/instincts instead of recommending; heavier.

## Sources
- https://github.com/anthropics/claude-plugins-official
