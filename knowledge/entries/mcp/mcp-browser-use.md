---
id: mcp-browser-use
type: mcp
title: Browser Use (plugin / MCP)
summary: "Browser Use gives Claude a real browser - your Chrome or a Browser Use Cloud browser - for task-level web automation; partner plugin."
keywords: [browser use, browser automation, browser agent, cloud browser, browser-use, ai browser agent, browser use cloud, automate website tasks, multi step flow, online booking, fill web forms, use my chrome, website chores, real browser tasks]
tags:
  activity: [automation, research]
  object: [browser]
  technique: [browser-automation, plugin]
status: active
alternatives: [mcp-playwright, mcp-chrome-devtools, mcp-firecrawl]
superseded_by: none
source_url: https://github.com/browser-use/browser-use
install: "/plugin install browser-use@claude-plugins-official"
signals: {stars: 123187, last_commit: 2026-12-09, official: yes}
last_verified: 2026-12-11
---
## What
Browser Use (open-source agentic browser library, 123k stars) packaged for Claude as a partner plugin: browser-harness
for driving your local Chrome or hosted cloud browsers (stealth, proxies, captcha handling on their cloud side).

## When to use / not
- Use for multi-step web chores on real sites (research portals, dashboards without APIs).
- Not for deterministic tests (Playwright) or bulk scraping at scale (Apify/Firecrawl).

## Pros / Cons
- + Higher-level, robust on messy sites; cloud option avoids local setup.
- - Cloud browsers send page data to a third party and cost money; driving your own Chrome exposes logged-in sessions; ToS of target sites still apply.

## vs alternatives
- mcp-playwright: deterministic, local, free; prefer for testing your own app.
- mcp-chrome-devtools: debugging-focused; prefer for perf/network analysis.
- mcp-apify: ready-made scrapers per site; prefer for structured data extraction.

## Sources
- https://github.com/browser-use/browser-use ; Claude plugin directory listing "browser-use" (partner)
