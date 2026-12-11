---
id: mcp-web-search-apis
type: mcp
title: "Search-API MCPs: Tavily, Brave Search, Perplexity (official servers)"
summary: "Official hosted search MCPs (API keys): Tavily (search/extract/crawl), Brave (independent index, local/news), Perplexity (answers/research)."
keywords: [web search, search api, tavily, brave search, perplexity, search mcp, research, news search, local search, answer engine, search as a tool, search the internet, google alternative, fresh results]
tags:
  activity: [research]
  object: [web-data]
  technique: [retrieval]
status: active
alternatives: []
related: [strat-secrets-handling]
superseded_by: none
source_url: https://github.com/tavily-ai/tavily-mcp
install: "claude mcp add --transport http tavily https://mcp.tavily.com/mcp (see each vendor for key setup)"
signals: {stars: 2514, last_commit: 2026-11-18, official: yes}
last_verified: 2026-12-11
---
## What
- Tavily (tavily-ai/tavily-mcp, 2.5k stars, MIT): remote `https://mcp.tavily.com/mcp` (API key via header/OAuth or
  `?tavilyApiKey=`); search, extract, map, crawl tuned for agents; free monthly credits.
- Brave Search (brave/brave-search-mcp-server, 1.6k, MIT): `brave_web_search`, local/place, news, image, video, answers,
  llm_context (`brave_summarizer` deprecated, replaced by `brave_answers`); own independent index; needs `BRAVE_API_KEY` (or `BRAVE_API_KEY_FILE`); npx or Docker.
- Perplexity (perplexityai/modelcontextprotocol, 2.7k, MIT): hosted `https://api.perplexity.ai/mcp` with bearer key
  or `npx -y @perplexity-ai/mcp-server`; search plus answer/research tools (calls Perplexity's own models).

## When to use / not
- Use: when built-in WebSearch is too thin (non-US results, news/local, many queries in a pipeline) or you want an
  answer engine as a second opinion.
- Not: default lookups - feat-web-search-fetch costs nothing extra.

## vs alternatives
- mcp-exa: neural/semantic search and code context; stronger for "similar pages" and docs discovery.
- feat-web-search-fetch: built in, no key. mcp-firecrawl: crawling/scraping rather than search.

## Notes
- Keys in URLs end up in config files and logs; prefer header/env/file options and user scope (strat-secrets-handling).
- Each is paid per request beyond free tiers.

## Sources
- https://github.com/tavily-ai/tavily-mcp ; https://github.com/brave/brave-search-mcp-server ; https://github.com/perplexityai/modelcontextprotocol (READMEs 2026-12-11)
