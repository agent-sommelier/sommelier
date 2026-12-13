---
id: mcp-figma
type: mcp
title: Figma MCP Server (official Dev Mode / remote)
summary: "Official Figma MCP: read frames, variables, components for design-to-code; the remote server also writes and edits Figma files."
keywords: [figma, edit figma file, design to code, design system, figma mcp, figma variables, dev mode, code connect, figma frames, figma to code, mockup to code, match the design, design tokens]
tags:
  activity: [design, frontend]
  object: [figma, web-ui]
  technique: [plugin]
status: active
alternatives: [mcp-framelink-figma]
related: [mcp-storybook, plugin-design]
superseded_by: none
source_url: https://github.com/figma/mcp-server-guide
install: "claude plugin install figma@claude-plugins-official (or claude mcp add --transport http figma https://mcp.figma.com/mcp)"
signals: {stars: 2559, last_commit: 2026-12-09, official: yes}
last_verified: 2026-12-13
---
## What
Official server (remote OAuth, or desktop-app local server) exposing selection/frame code context, screenshots,
variables/tokens and Code Connect mappings; plugin bundles usage skills. Remote server only: write to canvas (`use_figma`)
creates and edits native content in Figma files.

## When to use / not
- Use to implement UI from Figma frames with real tokens/components, or to sync design-system info.
- Use for someone who works in Figma and wants Claude to fill or change their files there. How well it lays out finished graphics is
  not evidenced here: try it on a copy of one file first.
- Not useful without Figma access; some features need paid Dev/Full seats and have rate limits.

## Pros / Cons
- + Official, richest data (Code Connect, variables), OAuth instead of personal tokens.
- - Writing: Professional, Education, Organization or Enterprise plan, edit access, a Full seat outside drafts; `use_figma` alone
  adds no new images, and fonts must be in the Figma account (2026-12-13). Starter and View/Collab seats: up to 20 tool calls a month.
- - Seat/plan gating and rate limits; large frames produce big context payloads.

## vs alternatives
- mcp-framelink-figma: community, uses a personal API token, trims layout data to save tokens; prefer on free plans.

## Sources
- https://github.com/figma/mcp-server-guide
- https://developers.figma.com/docs/figma-mcp-server/write-to-canvas (writing, plans, limits)
- https://help.figma.com/hc/en-us/articles/32132100833559 (plans, seats, call limits)
