---
id: mcp-basic-memory
type: mcp
title: Basic Memory - Markdown knowledge base MCP
summary: "Local-first MCP that reads and writes a Markdown knowledge graph (Obsidian-compatible) so agents and humans share persistent notes."
keywords: [basic memory, markdown, obsidian, knowledge base, notes, markdown knowledge base, persistent notes, shared notes, knowledge base mcp, local-first notes, obsidian vault, remember across sessions, long term memory, knowledge graph]
tags:
  activity: [meta, writing, research]
  object: [claude-code]
  technique: [memory]
status: watch
alternatives: [mcp-memory, plugin-claude-mem, mcp-notion]
superseded_by: none
source_url: https://github.com/basicmachines-co/basic-memory
install: "claude mcp add basic-memory -- uvx basic-memory mcp"
signals: {stars: 4903, last_commit: 2026-12-09, official: no}
last_verified: 2026-12-13
---
## What
Notes are plain Markdown files with observations and wiki-style relations, indexed in SQLite for search; MCP tools
to write/read/search/build context. Optional cloud sync (paid).

## When to use / not
- Use for a curated, human-readable knowledge base shared across Claude sessions and apps.
- Not needed if CLAUDE.md + project docs already cover it.

## Pros / Cons
- + Files you own, Obsidian-friendly, semantic-ish search, multiple projects.
- - Agent can write noise into notes; needs uv/Python.

## vs alternatives
- mcp-memory: minimal JSON graph; prefer for tiny fact sets.
- plugin-claude-mem: automatic capture; prefer for activity recall over curated notes.
- mcp-notion: team-shared cloud docs; prefer when others must read/edit.

## Notes
- `watch`: no independent source found (December 2026).
- Publisher: third party (Basic Machines) | Access: reads and writes a local notes folder, SQLite index; cloud sync optional and paid | Main risk: agent writes noise into notes; AGPL-3.0 licence.

## Sources
- https://github.com/basicmachines-co/basic-memory
