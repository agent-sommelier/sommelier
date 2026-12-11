---
id: strat-cli-skills-vs-mcp-choice
type: strategy
title: Choose CLI+skill or MCP by features and auth - not by token fear
summary: "With deferred tool loading the old MCP token tax is mostly gone; pick CLI+skill for scriptable tools, MCP for OAuth/stateful services."
keywords: [mcp, cli, tool choice, skill vs mcp, token cost, connector, cli vs mcp, mcp token cost, command line tool, better than mcp, gh vs mcp, too many mcp tools, mcp context bloat]
tags:
  activity: [meta, automation]
  object: [claude-code]
  technique: [mcp, skill, context-management]
status: active
alternatives: []
related: [tool-google-workspace-cli, strat-deprecated-prune-mcp-for-tokens]
superseded_by: none
source_url: https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
- 2025 advice: MCP servers dump thousands of schema tokens -> replace with CLIs. In 2026 Claude Code defers MCP tool
  definitions by default (tool search; `ENABLE_TOOL_SEARCH`), loading a schema only when used.
- Checkly (2026-07) re-measured Playwright MCP vs playwright-cli+skill: ~48-50k vs ~45-48k tokens - "no big difference".
- Decide by capability instead:
  - CLI + skill: tool already has a good CLI (`gh`, `gcloud`, ffmpeg), output is pipeable/greppable, composable in
    scripts and hooks, works headless.
  - MCP: OAuth/token refresh, stateful sessions, SaaS with no CLI, org-managed connectors, desktop/Cowork use.
- Still prune servers you never use (instructions + noise), and re-check `/context` periodically.
- Example: tool-google-workspace-cli (gwscli/gws) - Sheets/Drive/Gmail from a CLI + skills instead of an MCP.

## When to use / not
- Use: when adding any new integration.
- Not relevant: when tool search is disabled (proxies via `ANTHROPIC_BASE_URL`, some cloud providers) - there the
  old token math still applies.

## Pros / Cons
- Pros: picks the better interface, not the cheaper-in-2025 one.
- Cons: benchmarks are small and vendor-written; behaviour varies by version/provider.

## Sources
- https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/ (2026-07-30)
- https://code.claude.com/docs/en/agent-sdk/tool-search
- https://dev.to/gentic_news/cli-vs-mcp-hands-on-experiments-show-250-tokens-vs-over-2000-for-the-same-task-2ei2
- https://www.youtube.com/watch?v=9gZXj1dqp40 (Nate Herk, 2026-11-27, sponsored by Blotato; tracker sheet via gws CLI rather than MCP [10:50]-[11:00])
