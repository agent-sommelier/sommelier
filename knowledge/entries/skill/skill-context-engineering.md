---
id: skill-context-engineering
type: skill
title: Agent Skills for Context Engineering (muratcankoylan)
summary: "Context engineering skills for agent builders: context fundamentals/degradation, compression, memory, multi-agent patterns, evaluation"
keywords: [context engineering, agent architecture, multi-agent, memory architecture, evaluation, context engineering skills, context degradation, context compression, agent memory design, multi-agent patterns, agent forgets things, context window limits, agent builder patterns]
tags:
  activity: [ai-engineering, architecture]
  object: [claude-api]
  technique: [context-management, subagent, memory]
status: watch
alternatives: [skill-harness]
related: [skill-huggingface-skills]
superseded_by: none
source_url: https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering
install: "/plugin marketplace add muratcankoylan/Agent-Skills-for-Context-Engineering && /plugin install context-engineering@context-engineering-marketplace"
signals: {stars: 18510, last_commit: 2026-11-27, official: no}
last_verified: 2026-12-11
---
## What
Knowledge skills: context-fundamentals, context-degradation (lost-in-the-middle, poisoning), context-compression,
context-optimization, memory-systems, multi-agent-patterns, tool-design, evaluation, project development.

## When to use / not
- Use: designing your own agents/harnesses, RAG, memory layers, evals.
- Not: day-to-day app coding.

## vs alternatives
- skill-anthropic-claude-api: concrete API usage; prefer when writing calls.
- skill-harness: generates Claude Code agent teams; prefer for in-Claude-Code workflows.

## Notes
- `watch`: no independent source found (December 2026).

## Sources
- https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering
