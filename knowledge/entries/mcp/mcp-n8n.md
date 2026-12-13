---
id: mcp-n8n
type: mcp
title: n8n-mcp (czlonkowski) - build n8n workflows with Claude
summary: "MCP giving Claude docs and schemas for 4,000+ n8n nodes plus validation, and optional n8n API access to create and deploy workflows."
keywords: [n8n, workflow automation, n8n automation, no-code, n8n workflow, n8n nodes, no-code automation, deploy n8n workflow, n8n api, zapier alternative, build automation, n8n template, visual workflow]
tags:
  activity: [automation]
  object: [web-data]
  technique: []
status: active
alternatives: [mcp-zapier]
superseded_by: none
source_url: https://github.com/czlonkowski/n8n-mcp
install: "claude mcp add n8n-mcp -- npx n8n-mcp"
signals: {stars: 23370, last_commit: 2026-12-07, official: no}
last_verified: 2026-12-13
---
## What
Node documentation/properties database, templates search, workflow validation; with N8N_API_URL/KEY it can create,
update and run workflows on your instance. Distinct from n8n's own built-in instance MCP endpoint.

## When to use / not
- Use when automation should live in n8n (scheduled, webhook-driven, non-developer maintainable).
- For one-off scripts, a Claude Code scheduled task or plain script is simpler.

## Pros / Cons
- + Greatly reduces invalid node configs; popular and active.
- - API key lets Claude change production workflows; tool set is sizable.

## vs alternatives
- mcp-zapier: hosted, 10,000+ apps, no workflow to maintain; prefer for chat-driven one-off actions, n8n for durable self-hosted pipelines.

## Cases
- Solo builder (n8n production shop): fixed a bug that had wiped codes on 140 product variants, deployed 12 workflow changes in one API call and checked the repair in about 15 minutes -> found an API key in plain text in a workflow and a Code node that crashed on first run; an autonomous agent was shut down for token cost (dev.to post, March, year not shown).

## Notes
- The README says to try changes to important workflows on a copy or staging instance first.
- Zapier's hosted MCP (`zapier@claude-plugins-official`) is the SaaS alternative for 8k+ app actions.

## Sources
- https://github.com/czlonkowski/n8n-mcp
- https://dev.to/rentierdigital/one-open-source-repo-turned-claude-code-into-an-n8n-architect-and-n8n-has-never-been-more-useful-klg (rentierdigital, March, year not shown; a user's production repairs, plain-text key found, no credential scoping)
