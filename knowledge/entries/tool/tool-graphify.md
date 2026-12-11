---
id: tool-graphify
type: tool
title: Graphify - local knowledge graph of a codebase for coding agents
summary: "Local AST knowledge graph of code, SQL, configs, docs; Claude queries it via /graphify or MCP instead of opening file after file."
keywords: [graphify, code map, knowledge graph, codebase map, codebase, large project, file exploration, save tokens, ast graph, query graph, index code, file after file, big repo, slow code exploration, find code fast]
tags:
  activity: [coding, research, architecture]
  object: [codebase, knowledge-base]
  technique: [retrieval, mcp, skill, context-management]
status: watch
alternatives: []
implements: [strat-codebase-onboarding]
superseded_by: none
source_url: https://github.com/Graphify-Labs/graphify
install: "uv tool install graphifyy && graphify install   then /graphify . in Claude Code"
signals: {stars: 159500, license: Apache-2.0, official: no}
last_verified: 2026-12-11
---
## What
tree-sitter parses code locally (no LLM, nothing leaves the machine) into `graph.json` + `graph.html` +
`GRAPH_REPORT.md`; edges tagged EXTRACTED or INFERRED; Leiden communities. Docs/PDFs/images get a semantic pass with
your model or API key. MCP tools `query_graph`, `shortest_path`, `affected`, `god_nodes` (local `graphify-mcp` or a
hosted endpoint).

## When to use / not
- Use: large, long-lived repos where Claude spends many reads finding structure or blast radius.
- Not: small repos (Claude's own grep/read is enough); when code must not reach a hosted service (use local MCP).

## Pros / Cons
- Pros: mapping is local and free of model usage for code; graph doubles as human documentation.
- Cons: setup and re-indexing; savings unquantified; the doc pass does spend tokens; hosted MCP sends data out.

## vs alternatives
- mcp-serena: live LSP symbol lookup/edits; no prebuilt graph. skill-archify: diagrams for people, not agent queries.
- plugin-understand-anything (watch): richer human-facing dashboard and onboarding tours; heavier multi-agent build. feat-code-intelligence-lsp: official LSP diagnostics/navigation.
- strat-codebase-onboarding (active): built-in recipe without extra tools; add a graph only for repeated queries.

## Sources
- https://github.com/Graphify-Labs/graphify (README, opened 2026-12-11)
- https://www.youtube.com/watch?v=jz9mcLTkeUc (Parker Prompts, 2026-11-17; [13:17]-[13:51])
