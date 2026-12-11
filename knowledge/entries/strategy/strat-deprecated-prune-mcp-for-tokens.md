---
id: strat-deprecated-prune-mcp-for-tokens
type: strategy
title: Outdated - uninstall MCP servers because their schemas eat context
summary: 2025-era advice to delete MCP servers for token cost; deferred tool search made it largely obsolete - choose by capability instead.
keywords: [mcp tokens, outdated, deprecated, remove mcp, token tax, remove mcp servers, mcp token tax, uninstall mcp, mcp eats context, too many mcp, mcp context cost, disable mcp servers, mcp bloat]
tags:
  activity: [meta]
  object: [claude-code]
  technique: [mcp, context-management]
status: deprecated
alternatives: []
superseded_by: strat-cli-skills-vs-mcp-choice
source_url: https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What (old practice)
"I deleted all my MCP servers and everything got faster": measure tool-definition tokens (e.g. 4 servers ~12k
tokens, GitHub MCP ~90 tools) and replace every server with CLI calls to save context.

## Why outdated
- Claude Code now defers MCP tool definitions (tool search on by default); only names sit in context until a tool
  is used. Re-measurements in 2026 show near-parity for the same task.
- Still valid only where tool search is off (non-first-party `ANTHROPIC_BASE_URL` proxies, some cloud providers).

## Replaced by
- strat-cli-skills-vs-mcp-choice (choose by auth/state/composability).

## Sources
- https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/
- https://code.claude.com/docs/en/agent-sdk/tool-search
- https://dev.to/prefrontalsys/i-deleted-all-my-mcp-servers-and-everything-got-faster-3k8l
