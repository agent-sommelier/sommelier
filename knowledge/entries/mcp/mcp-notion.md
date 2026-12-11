---
id: mcp-notion
type: mcp
title: Notion MCP (official remote)
summary: "Notion's hosted MCP: search, read and write pages and databases with OAuth; local open-source server is in maintenance mode."
keywords: [notion, notion docs, wiki, notion integration, notion page, notion database, notion wiki, team wiki, notion workspace, notion notes, update notion, connect notion, task database]
tags:
  activity: [writing, planning]
  object: [notion]
  technique: [plugin]
status: active
alternatives: []
superseded_by: none
source_url: https://developers.notion.com/docs/mcp
install: "claude mcp add --transport http notion https://mcp.notion.com/mcp (or /plugin install notion@claude-plugins-official)"
signals: {stars: 4748, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
Remote Notion MCP with semantic workspace search, page/database read/write, Markdown-friendly content. The
makenotion/notion-mcp-server local project now says to use the remote server. Claude Code plugin adds Notion skills.

## When to use / not
- Use to pull specs/notes from Notion into coding sessions or publish docs/reports back.
- Not as primary memory for code agents (latency, workspace permissions).

## Pros / Cons
- + Official, OAuth scoped to your workspace, no token handling.
- - Writes are real (can edit shared pages); workspace content enters model context.

## vs alternatives
- mcp-basic-memory: local Markdown knowledge base; prefer for private agent memory.

## Sources
- https://github.com/makenotion/notion-mcp-server (README notice) ; https://developers.notion.com/docs/mcp
