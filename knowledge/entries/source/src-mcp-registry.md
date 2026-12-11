---
id: src-mcp-registry
type: source
title: Official MCP Registry (registry.modelcontextprotocol.io)
summary: "The MCP project's official server registry with a REST API; canonical list of published MCP servers and their packages/remotes."
keywords: [mcp registry, mcp list, official registry, find connectors, find mcp server, mcp server list, search mcp servers, browse mcp servers, is there an mcp, official mcp list, connector catalog]
tags:
  activity: [meta, research]
  object: [claude-code]
  technique: [mcp]
status: active
alternatives: [src-mcpmarket]
superseded_by: none
source_url: https://registry.modelcontextprotocol.io/
signals: {stars: 7552, last_commit: 2026-12-09, official: yes}
last_verified: 2026-12-11
---
## What
Registry backend (github.com/modelcontextprotocol/registry) with API docs at /docs; servers publish metadata
(npm/pypi/docker packages, remote URLs, namespaced names like io.github.owner/name). In Claude sessions the
`mcp-registry` connector tools (search_mcp_registry, suggest_connectors) query Anthropic's connector directory.

## How to re-check
- Query the API for recently updated servers; cross-check with GitHub stars/last commit via `gh api repos/<o>/<r>`.
- Reference servers: github.com/modelcontextprotocol/servers (92k stars) - only a few remain maintained (memory, fetch, filesystem, git, time, sequential-thinking, everything).

## Notes
- Listing is not a security review; namespaced ownership verification helps avoid impostor packages.

## Sources
- https://registry.modelcontextprotocol.io/ ; https://github.com/modelcontextprotocol/registry
