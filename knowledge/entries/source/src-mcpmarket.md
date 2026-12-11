---
id: src-mcpmarket
type: source
title: MCP Market (mcpmarket.com) leaderboards and daily lists
summary: "Third-party MCP directory: top-100 leaderboard by GitHub stars plus daily new-server lists; good for spotting risers, noisy otherwise."
keywords: [mcp market, mcp ranking, leaderboard, popular mcp, mcpmarket, mcp leaderboard, popular mcp servers, new mcp servers, trending mcp, top mcp servers, best mcp]
tags:
  activity: [meta, research]
  object: [claude-code]
  technique: [mcp]
status: active
alternatives: []
related: [src-mcpmarket-skills-leaderboard]
superseded_by: none
source_url: https://mcpmarket.com/leaderboards
signals: {official: no}
last_verified: 2026-12-11
---
## What
Leaderboard of top 100 MCP servers ranked by GitHub stars; daily "top MCP server list" pages for new servers;
also lists skills/agents.

## How to re-check
- Visit /leaderboards and /daily/top-mcp-server-list-<date>. The site rate-limits automated fetches (HTTP 429 on
  2026-12-11) - fall back to web search snippets or GitHub `gh search repos "mcp server" --sort stars`.

## Notes
- Stars-only ranking favors frameworks/SDKs over useful servers; descriptions have been seen mismatched with names.
  Use as discovery only; verify on GitHub.

## Sources
- https://mcpmarket.com/leaderboards (web search snapshot 2026-12-11)
