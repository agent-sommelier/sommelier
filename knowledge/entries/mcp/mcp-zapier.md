---
id: mcp-zapier
type: mcp
title: Zapier MCP (official) - actions across 10,000+ apps
summary: "Hosted Zapier MCP: Claude runs actions in 10,000+ apps with Zapier-managed OAuth; plugin in claude-plugins-official; consumes Zapier tasks."
keywords: [zapier, zapier automation, app integration, workflow, no-code, zap, zapier mcp, connect apps, 10000 apps, app actions, airtable, send a message, add a row, automate between apps, ifttt alternative]
tags:
  activity: [automation]
  object: [google-workspace, slack, notion]
  technique: []
status: active
alternatives: []
superseded_by: none
source_url: https://zapier.com/mcp
install: "Claude connector 'Zapier' (mcp.zapier.com); Claude Code: /plugin install zapier@claude-plugins-official"
signals: {stars: 469, last_commit: 2026-12-08, official: yes}
last_verified: 2026-12-11
---
## What
Remote server `https://mcp.zapier.com/api/v1/connect`. 10,000+ apps, 90,000+ triggers/actions; Claude asks approval
before using it and gives sign-in links for apps not yet connected; credentials stay at Zapier. The zapier/mcp repo
ships the client plugin (guided first run, skills that spot repeated work) via zapier/marketplace,
claude-plugins-official, and knowledge-work-plugins for Cowork.

## When to use / not
- Use: one-off or chat-driven actions in SaaS apps without building anything (create a CRM row, post to a channel).
- Not: complex, versioned, self-hosted workflows - mcp-n8n; or a single service that has its own official MCP.

## vs alternatives
- mcp-n8n: self-hostable workflow builder; better for durable multi-step pipelines you own.
- Composio (ComposioHQ/composio, 31.5k stars): developer SDK/MCP gateway for hundreds of toolkits in your own agents; not reviewed.

## Notes
- Billing (docs.zapier.com/mcp/overview/usage): calls are free until 2027-01-05, then 1 task per successful tool call;
  failed calls never use tasks; free "By Zapier" apps use none. Actions are real (send, post, delete) - keep approvals on.

## Sources
- https://zapier.com/mcp ; https://github.com/zapier/mcp (README 2026-12-11)
