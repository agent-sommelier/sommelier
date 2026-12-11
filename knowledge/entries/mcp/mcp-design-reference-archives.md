---
id: mcp-design-reference-archives
type: mcp
title: Design reference MCPs - Inspo and awwwards-mcp
summary: "MCPs for agent-pulled real-site design references: Inspo (832 curated production sites), awwwards-mcp (award sites, capture/record)."
keywords: [design reference, inspiration sites, inspo, awwwards, collect references, inspiration, site capture, reference sites, real site examples, moodboard, award winning, website references, award sites, best websites, pinterest for web]
tags:
  activity: [design, frontend]
  object: [web-ui]
  technique: [browser-automation]
status: watch
alternatives: [skill-agent-browser]
related: [mcp-figma, skill-cook]
implements: [strat-reference-image-first-build]
superseded_by: none
source_url: https://github.com/Nutlope/inspo
install: "claude mcp add awwwards -- npx -y awwwards-mcp"
signals: {stars: 1161, last_commit: 2026-10-28, license: MIT, official: no}
last_verified: 2026-12-11
---
## What
Two interchangeable ways to feed reference sites into strat-reference-image-first-build without collecting
screenshots by hand.
- **Inspo** (Nutlope/inspo, MIT, 1.2k stars, site inspomcp.dev): "Real websites for your coding agent to learn design
  from, searchable over MCP." Curated archive of ~832 production sites with desktop/mobile captures and per-site
  design notes; ~15 read-only tools (find similar, get design system, collections). Remote MCP, e.g.
  `npx add-mcp https://inspomcp.dev/api/mcp --name inspo`. Cook uses it for its default 4-6 references.
- **awwwards-mcp** (INSANE0777/Awwwards-mcp, MIT, 1.2k stars, npm `awwwards-mcp`): search Awwwards-winning sites with
  real screenshots, pull "design DNA", capture and record live sites; no API key. Browser tools (capture_live_site,
  analyze_page_structure, record_site_motion, verify_build) need a global install with Playwright + ffmpeg-static.
  Companion skills repo INSANE0777/awwwards-skills (tiny).

## When to use / not
- Use: landing pages/marketing sites where you have no references yet; let the agent pick 4-12 and show you first.
- Not: when you already have brand assets or a Figma file (mcp-figma); a site you'd copy rather than learn from.

## Pros / Cons
- Pros: references come with structure/type/colour data, not just pixels; no manual screenshot folder.
- Cons: both young (2026) single-maintainer projects; tool output adds context; copying risk - ask for "same quality,
  your own style".

## vs alternatives
- skill-agent-browser: capture any live site yourself (scroll, full-page screenshots, video); no curation.
- strat-reference-image-first-build: the workflow these feed.

## Sources
- https://github.com/Nutlope/inspo ; https://github.com/INSANE0777/Awwwards-mcp (both checked 2026-12-11)
- https://composio.dev/toolkits/inspo_mcp.md (tool list)
- https://www.youtube.com/watch?v=-bv2xKQzZio (AI LABS, 2026-11-12; [02:04]-[02:35]; detail in research/videos/-bv2xKQzZio.md)
