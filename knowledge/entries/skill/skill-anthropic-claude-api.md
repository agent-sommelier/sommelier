---
id: skill-anthropic-claude-api
type: skill
title: claude-api (Anthropic official)
summary: "Official reference skill for building on the Claude API / Agent SDK: current model ids, pricing, tool use, caching, streaming, MCP, agents."
keywords: [claude api, anthropic, agent sdk, llm development, prompt caching, chatbot, claude api reference, anthropic sdk, model id, tool use api, build with claude, streaming api, build ai app, call claude, api pricing]
tags:
  activity: [ai-engineering, coding]
  object: [claude-api]
  technique: []
status: active
alternatives: [skill-anthropic-mcp-builder, skill-context-engineering]
related: [strat-agent-layer-choice]
superseded_by: none
source_url: https://github.com/anthropics/skills/tree/main/skills/claude-api
install: "/plugin install example-skills@anthropic-agent-skills"
signals: {stars: 212209, last_commit: 2026-12-22, official: yes}
last_verified: 2026-12-26
---
## What
Per-language references (Python, TypeScript, Java, Go, Ruby, C#, PHP, curl) and topic docs; prevents stale model
ids and wrong parameters. Built into Claude Code in this environment as `claude-api`.
- Sub-commands: `/claude-api prompt-audit` (prompts/tool descriptions written for older models), `/claude-api
  harness-audit` (agent loop code), `/claude-api managed-agents-secure` (compares a Managed Agents agent's settings
  with Anthropic's security guide, read-only; v2.1.304+).
- 2026-12-22 update (#2448): default model `claude-opus-5-6`, Sonnet 5.6, async tools, Rust SDK guides, C# Managed
  Agents, beta-header migration notes, a `user-profiles` subcommand. Model docs suggest it for migrations:
  `/claude-api list what breaks moving to claude-opus-5-6. Don't edit code.`

## When to use / not
- Use: any code calling Anthropic APIs, model migration, cost/caching questions.
- Not: other providers' SDKs.

## vs alternatives
- skill-anthropic-mcp-builder: building MCP servers specifically.
- skill-context-engineering: design principles for agents (memory, multi-agent, evaluation), provider-agnostic.

## Sources
- https://github.com/anthropics/skills
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://www.youtube.com/watch?v=_uyN-ie7L9g (CJ Avilla, AIE 2026-11-10; managed-agents-secure [25:00])
