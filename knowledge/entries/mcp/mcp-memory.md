---
id: mcp-memory
type: mcp
title: Memory MCP (reference knowledge-graph server)
summary: "Reference MCP server storing entities, relations and observations in a local JSON knowledge graph for cross-session recall."
keywords: [memory, knowledge graph, long-term memory, entities, memory mcp, knowledge graph memory, entities and relations, cross-session recall, remember across sessions, local knowledge graph, remember facts, entity memory, remember preferences]
tags:
  activity: [meta]
  object: [claude-code]
  technique: [memory]
status: active
alternatives: [plugin-claude-mem]
superseded_by: none
source_url: https://github.com/modelcontextprotocol/servers/tree/main/src/memory
install: "claude mcp add memory -- npx -y @modelcontextprotocol/server-memory"
signals: {stars: 92718, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
One of the MCP steering group's maintained reference servers (with filesystem, fetch, git, sequential-thinking,
time, everything). Tools: create_entities/relations, add_observations, search_nodes, read_graph.

## When to use / not
- Use for tiny structured fact stores (people, preferences) or learning how MCP memory works.
- Not for large knowledge bases (whole graph is a single JSONL file; read_graph dumps it all into context).

## Pros / Cons
- + Official reference, local only, simple.
- - Reference-quality (not production), no semantic search, manual curation by the model.

## vs alternatives
- mcp-basic-memory: Markdown files + search, human-editable; prefer for notes you also read.
- plugin-claude-mem: automatic capture via hooks; prefer for zero-effort session recall.

## Notes
- Skip reference filesystem/git servers in Claude Code - built-in tools already do that.

## Sources
- https://github.com/modelcontextprotocol/servers
