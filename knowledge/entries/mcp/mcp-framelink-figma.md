---
id: mcp-framelink-figma
type: mcp
title: Framelink Figma MCP (GLips Figma-Context-MCP)
summary: "Community Figma MCP that simplifies Figma API layout data for one-shot design implementation; works with a personal API token."
keywords: [figma, framelink, implement design, figma tokens, figma to code, figma api token, figma layout, implement figma design, figma personal token, figma to html, figma frame, pixel perfect]
tags:
  activity: [design, frontend]
  object: [figma, web-ui]
  technique: []
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/GLips/Figma-Context-MCP
install: "claude mcp add framelink -- npx -y figma-developer-mcp --figma-api-key=YOUR_KEY --stdio"
signals: {stars: 16426, last_commit: 2026-12-08, official: no}
last_verified: 2026-12-13
---
## What
Fetches a Figma file/frame via REST API and returns condensed layout + style metadata (and image downloads) tuned
for code generation.

## When to use / not
- Use when the official Figma MCP is unavailable (no Dev seat) or you want lighter payloads.
- Not for Code Connect, variables write-back, or canvas editing.

## Pros / Cons
- + Free with any Figma account token; compact output.
- - Personal access token stored in config (read access to all your files); community-maintained.
- - Versions before 0.6.3 had a command-injection flaw (CVE-2025-53967, fixed September 2025); run a current version.

## vs alternatives
- mcp-figma: official, richer (Code Connect, tokens), OAuth; prefer when your plan supports it.

## Sources
- https://github.com/GLips/Figma-Context-MCP
- https://advisories.gitlab.com/npm/figma-developer-mcp/CVE-2025-53967/ (GitLab Advisory Database, 2025-09-30; versions before 0.6.3 allowed command injection via get_figma_data, fixed in 0.6.3)
