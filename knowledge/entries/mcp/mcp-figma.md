---
id: mcp-figma
type: mcp
title: Figma MCP Server (official Dev Mode / remote)
summary: "Figma's official MCP: read frames, variables, components and Code Connect into Claude for design-to-code; remote server at mcp.figma.com."
keywords: [figma, design to code, design system, figma mcp, figma variables, dev mode, code connect, figma frames, figma to code, mockup to code, match the design, design tokens]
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
last_verified: 2026-12-11
---
## What
Official server (remote OAuth, or desktop-app local server) exposing selection/frame code context, screenshots,
variables/tokens, Code Connect mappings, and write-to-canvas capabilities; plugin bundles usage skills.

## When to use / not
- Use to implement UI from Figma frames with real tokens/components, or to sync design-system info.
- Not useful without Figma access; some features need paid Dev/Full seats and have rate limits.

## Pros / Cons
- + Official, richest data (Code Connect, variables), OAuth instead of personal tokens.
- - Seat/plan gating and rate limits; large frames produce big context payloads.

## vs alternatives
- mcp-framelink-figma: community, uses a personal API token, trims layout data to save tokens; prefer on free plans.

## Sources
- https://github.com/figma/mcp-server-guide
