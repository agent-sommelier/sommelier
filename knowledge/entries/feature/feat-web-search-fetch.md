---
id: feat-web-search-fetch
type: feature
title: Built-in web search and fetch (Claude Code WebSearch/WebFetch, API web_search/web_fetch)
summary: "Zero-setup web access: Claude Code WebSearch/WebFetch tools and API server tools web_search/web_fetch with citations and domain filters."
keywords: [web search, search the web, web fetch, read webpage, internet search, latest info, sources, fetch url, read this url, look up online, google it, current news, check website, browse internet]
tags:
  activity: [research]
  object: [web-data, claude-code]
  technique: [retrieval]
status: active
alternatives: [mcp-exa, mcp-web-search-apis, mcp-firecrawl]
related: [skill-anthropic-deep-research]
superseded_by: none
source_url: https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool
signals: {official: yes}
stage: ga
last_verified: 2026-12-11
---
## What
- Claude Code: `WebSearch` (returns result titles/URLs; US-only in this harness) and `WebFetch` (fetches a URL,
  converts to markdown, answers a prompt over it with a small model; 15-min cache; fails on auth-walled pages).
  Permission rules can allow/deny by domain (`WebFetch(domain:example.com)`).
- API: server tools `web_search` (`web_search_20260209`, dynamic filtering, `max_uses`, allowed/blocked domains,
  user_location, cited results, billed per search) and `web_fetch` (full page/PDF content). Managed Agents have both
  on by default.

## When to use / not
- Use first for ordinary lookups and reading a known URL - nothing to install, no extra key.
- Not: heavy crawling, JS-heavy sites, structured scraping (mcp-firecrawl / mcp-apify), semantic/code search at
  volume (mcp-exa), or logged-in pages (browser tools).

## Notes
- Cost (API, checked 2026-12-11): web search $10 per 1,000 searches + result tokens (failed searches not
  billed); web fetch no surcharge, only tokens (average page ~2.5k, large doc ~25k, PDF ~125k; cap with
  `max_content_tokens`). Research tiers: skill-anthropic-deep-research (Notes).

## vs alternatives
- mcp-exa: semantic search, code-context search, contents API; better recall for "find pages like this".
- mcp-web-search-apis: Tavily / Brave / Perplexity hosted MCPs; pick for non-US results (Brave), answer-style search.
- mcp-firecrawl: scraping/crawling to clean markdown. feat-claude-app-research: report in the claude.ai UI.

## Sources
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/web-search-tool ; .../web-fetch-tool
- https://code.claude.com/docs/en/tools-reference
- https://platform.claude.com/docs/en/about-claude/pricing (Web search tool, Web fetch tool)
