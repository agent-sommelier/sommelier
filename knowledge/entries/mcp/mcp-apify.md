---
id: mcp-apify
type: mcp
title: Apify MCP - thousands of ready-made scrapers
summary: "Official Apify MCP: run Apify Store Actors (Instagram, TikTok, YouTube, Google Maps scrapers, crawlers) from Claude; pay per use."
keywords: [apify, scraping, instagram crawling, data collection, apify actor, ready-made scraper, instagram scraper, tiktok scraper, google maps scraper, scrape reviews, web scraper, crawl a website, scrape youtube, pull public data]
tags:
  activity: [research, sns-management, data-analysis]
  object: [web-data, instagram, youtube]
  technique: [plugin]
status: active
alternatives: [mcp-firecrawl, mcp-browser-use, tool-instaloader, mcp-instagram-graph, tool-sns-automation-apis]
superseded_by: none
source_url: https://github.com/apify/apify-mcp-server
install: "claude mcp add --transport http apify https://mcp.apify.com"
signals: {stars: 20214, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
Hosted MCP that searches the Apify Store and runs Actors as tools (dynamic tool loading), returning datasets.
Popular Actors: Instagram profile/post/comment scrapers, TikTok, YouTube, Google Maps, website content crawler.

## When to use / not
- Use for competitor/SNS research datasets, public profile metrics, bulk structured extraction.
- Not for posting/managing your own accounts (use official APIs / Postiz).

## Pros / Cons
- + No scraper maintenance; proxies handled; partner plugin.
- - Pay-per-result costs; scraping platforms like Instagram can breach their ToS even for public data; dataset outputs can be large (context).

## vs alternatives
- mcp-firecrawl: generic site to Markdown; prefer for docs/articles.
- tool-instaloader: free local CLI for Instagram public data; prefer for small one-off pulls.

## Sources
- https://github.com/apify/apify-mcp-server
