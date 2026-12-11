---
id: src-ykdojo-claude-code-tips
type: source
title: ykdojo/claude-code-tips - continuously updated 45+ tips repo
summary: "Actively maintained practitioner tips (handoff, half-clone, worktrees, auto mode, remote control) plus a dx plugin; tracks versions."
keywords: [claude code tips, tips collection, github, usage tips, ykdojo, tips repo, power user tips, tips and tricks, claude code tricks, productivity hacks, learn claude code]
tags:
  activity: [meta]
  object: [claude-code, github]
  technique: [context-management, plugin, hooks]
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/ykdojo/claude-code-tips
signals: {official: no}
last_verified: 2026-12-11
---
## What
- 45+ numbered tips from basics to advanced, updated with new Claude Code versions (auto mode, remote control,
  output styles, attribution settings). dx plugin: `/dx:handoff`, `/dx:half-clone`, `/dx:gha`,
  `/dx:review-claudemd`, `/dx:reddit-fetch`.
- Install: `claude plugin marketplace add ykdojo/claude-code-tips` then `claude plugin install dx@ykdojo`.

## How to re-check
- Weekly: `gh api repos/ykdojo/claude-code-tips/commits?per_page=10` - new/changed tips and version notes
  (e.g. deprecated settings such as `includeCoAuthoredBy` -> `attribution`).

## Sources
- https://github.com/ykdojo/claude-code-tips
