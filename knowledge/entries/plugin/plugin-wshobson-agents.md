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
last_verified: 2026-12-13
---
## What
Marketplace `claude-code-workflows` with 94 granular plugins (README: 199 agents, 186 skills, 103 commands) (e.g. python-development, kubernetes-operations,
security-scanning, full-stack-orchestration), each a small set of specialist agents + commands + skills, with
model tiering (Haiku for cheap agents, Opus/Sonnet for reasoning).

## When to use / not
- Use to cherry-pick a specialist agent for a stack (k8s, terraform, ML, SEO) without a whole methodology.
- Not for a single coherent workflow; installing many plugins bloats agent lists.

## Pros / Cons
- + Granular, install only what you need; actively maintained; also targets Codex.
- - Unreviewed by Anthropic; quality varies per plugin; overlapping agent names with other kits.
- - An independent review finds some agents are broad capability lists rather than deep experts, and Agent Teams is experimental.

## vs alternatives
- plugin-everything-claude-code: one integrated harness; prefer for an opinionated all-in setup.
- plugin-claude-plugins-official: reviewed vendor/Anthropic plugins; prefer when trust matters.

## Sources
- https://github.com/wshobson/agents
- https://www.heyuan110.com/posts/ai/2026-04-20-wshobson-agents-deep-dive/ (Bruce, 2026-04-21; read the repo and critical discussions, installed it on a project; broad agents, generic context, experimental Agent Teams; context cost is an estimate, not measured)
