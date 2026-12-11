---
id: mcp-slack
type: mcp
title: Slack MCP (official, slackapi plugin)
summary: "Slack's official MCP server + skills plugin: search messages, read channels and threads, post messages from Claude."
keywords: [slack, slack message, slack channel, slack integration, post to slack, search slack, slack thread, send slack message, read slack, team chat, slack summary]
tags:
  activity: [writing, automation]
  object: [slack]
  technique: [plugin]
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/slackapi/slack-skills-plugin
install: "/plugin install slack@claude-plugins-official"
signals: {stars: 180, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
Slack-hosted MCP server (OAuth) with workspace search, channel/thread reads, message posting, canvases; the plugin
adds Slack skills. Community alternative korotovsky/slack-mcp-server (stealth/user-token modes) is less safe.

## When to use / not
- Use to summarize threads, find decisions, draft/post updates.
- Posting is "sending a message on the user's behalf" - confirm each send.

## Pros / Cons
- + Official, admin-approvable app, respects Slack permissions.
- - Workspace admin approval may be required; message content flows into context.

## Notes
- Avoid unofficial user-token/browser-cookie servers: ToS and account-security risk.

## Sources
- https://github.com/slackapi/slack-skills-plugin
