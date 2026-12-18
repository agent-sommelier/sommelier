---
id: plugin-feature-dev
type: plugin
title: feature-dev (Anthropic official)
summary: "Official /feature-dev command: 7-phase feature workflow with code-explorer, code-architect and code-reviewer subagents."
keywords: [feature development, build a feature, subagent, code exploration, architecture planning, feature-dev, new feature, code architect, code explorer, feature workflow, add functionality, explore existing code, architecture design review, design document]
tags:
  activity: [coding, architecture, code-review]
  object: [codebase]
  technique: [subagent, planning-mode]
status: active
alternatives: [plugin-superpowers]
related: [plugin-knowledge-work-plugins]
superseded_by: none
source_url: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/feature-dev
install: "/plugin install feature-dev@claude-plugins-official"
signals: {stars: 49572, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
`/feature-dev <description>` runs discovery -> codebase exploration (parallel code-explorer agents) -> clarifying
questions -> architecture options (code-architect) -> implementation -> quality review (code-reviewer) -> summary.

## When to use / not
- Use for a single non-trivial feature in an existing codebase when you want structure without adopting a whole methodology.
- Not needed for small fixes; overkill for greenfield prototypes.

## Pros / Cons
- + Official, small, explicit (only runs when invoked), good at asking clarifying questions before coding.
- - No TDD enforcement or persistent plan files; spawns several subagents (token cost).

## vs alternatives
- plugin-superpowers: always-on methodology (TDD, plans, worktrees); prefer for sustained project work.
- plugin-everything-claude-code: large harness; prefer if you want many specialist agents.

## Sources
- https://github.com/anthropics/claude-plugins-official
