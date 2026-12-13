---
id: plugin-everything-claude-code
type: plugin
title: ECC - Everything Claude Code (affaan-m)
summary: "Large agent-harness kit: agents, skills, hooks, instincts, memory, security scans and rules for Claude Code and other agents."
keywords: [ecc, everything claude code, harness, hook collection, agent kit, harness kit, instincts, all in one setup, starter pack, preconfigured setup, power user setup]
tags:
  activity: [coding, meta, security]
  object: [claude-code, codebase]
  technique: [subagent, hooks, memory, skill]
status: watch
alternatives: [plugin-superpowers, plugin-wshobson-agents, plugin-ruflo, plugin-feature-dev]
superseded_by: none
source_url: https://github.com/affaan-m/ECC
install: "/plugin marketplace add affaan-m/ECC (see README for current install)"
signals: {stars: 320743, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-13
---
## What
Formerly "everything-claude-code", now "ECC - the agent harness performance optimization system": dozens of
agents and skills, hooks (session memory, continuous learning "instincts"), language rules, security scanning
(AgentShield), research-first dev; targets Claude Code, Codex, OpenCode, Cursor.

## When to use / not
- Use when you want a complete pre-built harness and are willing to curate/disable parts.
- Avoid combining with another methodology kit (Superpowers, Ruflo) in the same project - hooks and rules conflict.

## Pros / Cons
- + Very broad, very active, strong community (one of the top Claude Code repos).
- - Heavy: many hooks run on every session/tool call; more context and latency; large trust surface (community hooks execute shell).

## vs alternatives
- plugin-superpowers: lighter, methodology-only; prefer if you mainly want plan/TDD discipline.
- plugin-wshobson-agents: pick-and-choose agents; prefer for minimal footprint.
- plugin-ruflo: swarm/orchestration-centric with MCP server; prefer for multi-agent swarms.

## Notes
- `watch`: no independent source found (December 2026); one Medium review was not readable (HTTP 403).
- Read hooks before enabling. Star growth is extreme; treat stars as popularity, not quality proof.

## Sources
- https://github.com/affaan-m/ECC
