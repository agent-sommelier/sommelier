---
id: plugin-ruflo
type: plugin
title: Ruflo (ex claude-flow, ruvnet) - multi-agent swarm harness
summary: "Swarm orchestration harness: agents, hooks, vector memory and an MCP server for coordinating many Claude Code agents."
keywords: [ruflo, claude-flow, swarm, multi-agent, orchestration, agent swarm, swarm orchestration, vector memory, many agents, agent army, hive mind, coordinate agents]
tags:
  activity: [coding, automation, ai-engineering]
  object: [claude-code, codebase]
  technique: [subagent, mcp, memory, hooks]
status: active
alternatives: [tool-orca]
superseded_by: none
source_url: https://github.com/ruvnet/ruflo
install: "npx ruflo@latest init (or the ruflo plugins from the Claude plugin directory)"
signals: {stars: 84017, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
Successor of claude-flow. `npx ruflo init` adds agents, hooks, memory and an MCP server (`npx -y ruflo@latest mcp start`)
to a project; directory plugins include ruflo-ai-team; local store shows ruflo-console, ruflo-swarm, ruflo-mods,
ruflo-protector UI mods.

## When to use / not
- Use for large tasks you want split across a coordinated agent swarm with shared memory.
- Not for normal single-feature work - built-in subagents/agent teams are simpler and cheaper.

## Pros / Cons
- + Rich orchestration, persistent memory, works with Codex and other MCP clients.
- - Complex, many moving parts and tools (heavy MCP surface), fast-changing APIs; swarm runs consume quota quickly.

## vs alternatives
- plugin-everything-claude-code: harness focused on single-agent quality; prefer unless you need swarms.
- tool-orca: external app running a fleet of agent CLIs; prefer for parallel independent tasks across repos.

## Sources
- https://github.com/ruvnet/ruflo ; local ~/.claude/plugins/store (2026-12-11)
