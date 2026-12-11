---
id: skill-anthropic-mcp-builder
type: skill
title: mcp-builder (Anthropic official)
summary: "Official guide for building high-quality MCP servers in TypeScript or Python: tool design, research, implementation and eval creation."
keywords: [mcp server, build mcp, mcp development, connector development, tool design, build mcp server, mcp builder, custom mcp, mcp in python, mcp in typescript, own connector, connect my api, wrap an api]
tags:
  activity: [ai-engineering, coding, backend]
  object: [claude-api]
  technique: [mcp]
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/anthropics/skills/tree/main/skills/mcp-builder
install: "/plugin install example-skills@anthropic-agent-skills"
signals: {stars: 206664, last_commit: 2026-12-04, official: yes}
last_verified: 2026-12-11
---
## What
Four phases: research the API and MCP spec, implement (FastMCP / TS SDK) with agent-friendly tool design,
review, create evaluation questions to test the server with an LLM.

## When to use / not
- Use: wrapping an API/service as an MCP server.
- Not: when a skill + CLI would do (often cheaper in context than a new MCP server).

## vs alternatives
- skill-anthropic-claude-api: calling Claude directly from your code.

## Sources
- https://github.com/anthropics/skills ; https://modelcontextprotocol.io
