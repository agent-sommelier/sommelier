---
id: mcp-exa
type: mcp
title: Exa MCP - neural web and code search
summary: "Exa's hosted MCP for semantic web search, page contents, code context search and deep research; free tier with rate limits."
keywords: [exa, web search, neural search, research, code search, exa search, semantic web search, code context search, find similar pages, deep research, find sources, better search results, search code examples]
tags:
  activity: [research]
  object: [web-data, library-docs]
  technique: [plugin]
status: active
alternatives: [mcp-firecrawl, mcp-web-search-apis]
related: [skill-anthropic-deep-research]
superseded_by: none
source_url: https://github.com/exa-labs/exa-mcp-server
install: "claude mcp add --transport http exa https://mcp.exa.ai/mcp"
signals: {stars: 5318, last_commit: 2026-12-02, official: yes}
last_verified: 2026-12-11
---
## What
Tools: web_search, get contents, code context search (GitHub/docs/StackOverflow snippets), company/people research,
deep researcher. Partner plugin `exa@claude-plugins-official`.

## When to use / not
- Use when built-in WebSearch results are thin, or for code-example search across the web.
- Built-in WebSearch/WebFetch is enough for most quick lookups.

## Pros / Cons
- + Semantic retrieval, good for research agents; hosted (no install).
- - API key for higher limits / paid usage; queries leave your machine.

## vs alternatives
- mcp-firecrawl: scraping/crawling focus; prefer to extract full sites.
- mcp-context7: curated library docs; prefer for API usage of known libraries.
- Others in this niche: Tavily, Brave Search, Perplexity official MCPs.
- feat-web-search-fetch: built-in WebSearch/WebFetch, no key; try first for plain lookups. mcp-web-search-apis: Tavily/Brave/Perplexity hosted MCPs.

## Sources
- https://github.com/exa-labs/exa-mcp-server
