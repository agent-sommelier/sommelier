---
id: mcp-firecrawl
type: mcp
title: Firecrawl MCP
summary: "Scrape, crawl, map and search the web into clean Markdown/JSON; handles JS-heavy pages. Hosted API key required."
keywords: [firecrawl, crawling, scraping, web scraping, markdown conversion, crawl website, scrape pages, scrape website, website to markdown, crawl site, js heavy pages, site map, extract page content, read whole website, llm ready text]
tags:
  activity: [research, automation]
  object: [web-data]
  technique: [plugin]
status: active
alternatives: [mcp-web-search-apis]
superseded_by: none
source_url: https://github.com/firecrawl/firecrawl-mcp-server
install: "claude mcp add firecrawl -e FIRECRAWL_API_KEY=fc-... -- npx -y firecrawl-mcp@latest"
signals: {stars: 8038, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
Vendor MCP: scrape (single URL -> Markdown), crawl (site), map (URL discovery), search, extract (LLM structured),
plus deep research. Plugin `firecrawl@claude-plugins-official`.

## When to use / not
- Use when WebFetch fails on JS-rendered pages or you need many pages as clean Markdown.
- Not needed for a few static pages (built-in WebFetch is free).

## Pros / Cons
- + Clean output, robust rendering, self-host option (open source core).
- - Paid credits; target sites' ToS/robots apply; scraped text is a prompt-injection vector.

## vs alternatives
- mcp-exa: semantic search index first, fetch second; prefer for finding sources.
- mcp-apify: per-site ready-made scrapers (Instagram, Google Maps...); prefer for platform data.

## Sources
- https://github.com/firecrawl/firecrawl-mcp-server
