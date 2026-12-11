---
id: tool-playwright-cli
type: tool
title: Playwright CLI (@playwright/cli) with agent skills
summary: "Microsoft's CLI + SKILL for coding agents: browser actions via concise commands with snapshots on disk; more token-efficient than MCP."
keywords: [playwright cli, browser automation, save tokens, browser testing, playwright/cli, browser commands, token-efficient browser, cli browser automation, token efficient playwright, playwright without mcp, instead of mcp, end to end tests, automate browser cheaply, web app testing]
tags:
  activity: [testing, frontend, automation]
  object: [browser, web-ui]
  technique: [cli, skill, browser-automation, context-management]
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/microsoft/playwright-cli
install: "npm install -g @playwright/cli@latest (then install its skills)"
signals: {stars: 15814, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
Same Playwright engine as the MCP, exposed as shell commands (open, click, fill, snapshot, screenshot, codegen)
with a bundled skill. Page snapshots are written to files the agent reads selectively.

## When to use / not
- Use in Claude Code (has Bash) for browser verification during long coding sessions.
- MCP remains better for clients without a shell or for tight agentic loops needing structured tool results.

## Pros / Cons
- + Official; Microsoft and GitHub (gh-aw moved its built-in Playwright to CLI-only, 2026-09) cite lower token use.
- - Savings vary by task (Checkly test found near parity); requires Node in PATH.

## vs alternatives
- mcp-playwright: tool-call interface, zero shell; prefer for non-coding clients.
- mcp-chrome-devtools: perf/network debugging; prefer for diagnosing.

## Sources
- https://github.com/microsoft/playwright-cli ; https://github.github.com/gh-aw/blog/2026-09-01-why-playwright-cli-replaces-playwright-mcp/ ; https://www.checklyhq.com/blog/mcp-vs-cli-token-efficiency/
