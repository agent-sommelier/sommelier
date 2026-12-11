---
id: plugin-wshobson-agents
type: plugin
title: wshobson/agents (claude-code-workflows marketplace)
summary: "Community marketplace of 90+ focused plugins bundling specialist subagents, commands and skills across languages, infra, security, data."
keywords: [agent collection, subagent, plugin collection, wshobson, specialist subagents, subagent collection, devops subagents, kubernetes, infrastructure agents, ready-made subagents, expert agents, prebuilt agents, specialist helpers]
tags:
  activity: [coding, architecture, devops, security]
  object: [codebase]
  technique: [subagent, skill]
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/wshobson/agents
install: "/plugin marketplace add wshobson/agents then /plugin install <plugin>@claude-code-workflows"
signals: {stars: 43419, last_commit: 2026-12-08, official: no}
last_verified: 2026-12-11
---
## What
Marketplace `claude-code-workflows` with ~93 granular plugins (e.g. python-development, kubernetes-operations,
security-scanning, full-stack-orchestration), each a small set of specialist agents + commands + skills, with
model tiering (Haiku for cheap agents, Opus/Sonnet for reasoning).

## When to use / not
- Use to cherry-pick a specialist agent for a stack (k8s, terraform, ML, SEO) without a whole methodology.
- Not for a single coherent workflow; installing many plugins bloats agent lists.

## Pros / Cons
- + Granular, install only what you need; actively maintained; also targets Codex.
- - Unreviewed by Anthropic; quality varies per plugin; overlapping agent names with other kits.

## vs alternatives
- plugin-everything-claude-code: one integrated harness; prefer for an opinionated all-in setup.
- plugin-claude-plugins-official: reviewed vendor/Anthropic plugins; prefer when trust matters.

## Sources
- https://github.com/wshobson/agents
