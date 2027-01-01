---
id: feat-claude-api-platform-tools
type: feature
title: "Claude API toolbox: server tools, client tools and API features (when to use each)"
summary: "API building blocks: web search/fetch, code execution, tool search, MCP connector, memory tool, structured outputs, Files, batch, caching."
keywords: [claude api, api features, web search tool, batch api, citations, files api, server tools, structured outputs, memory tool, json schema output, batch requests, cheaper api calls, build with api, api cost]
tags:
  activity: [ai-engineering]
  object: [claude-api]
  technique: []
status: active
related: [strat-agent-layer-choice, skill-anthropic-claude-api, strat-product-rag-retrieval, feat-web-search-fetch, strat-data-analysis-compute-verify]
superseded_by: none
source_url: https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
signals: {official: yes}
stage: ga
last_verified: 2027-01-02
---
## What
Server tools (run by Anthropic, no handler code):
- `web_search` (type `web_search_20260209`+; newest `web_search_20260318` adds response-inclusion control; dynamic filtering of results by code; `max_uses`, allowed/blocked domains,
  user_location; billed per search on top of tokens). `web_fetch`: full page/PDF content of given URLs.
- `code_execution`: sandboxed Python/Bash container to analyze data and create files (extra usage pricing).
- `tool_search`: load tools on demand when you have hundreds/thousands. Advisor tool (feat-advisor-tool).
- MCP connector: call remote MCP servers straight from the Messages API.
Anthropic-schema client tools (you execute): memory tool (files you control), bash, text editor, computer use, browser use.
API features: structured outputs and `strict: true` tools (schema-exact JSON), Files API (upload once, reference by
id), citations and `search_result` content blocks (grounded answers for RAG), Message Batches (async, discounted),
prompt caching, token counting, streaming. SDK tool runner (beta) runs the tool loop for you (strat-agent-layer-choice).

## When to use / not
- Use as a checklist before writing infrastructure: often a server tool or API feature replaces custom code.
- Not a reference for exact params/model ids - load the claude-api skill (skill-anthropic-claude-api) when coding.

## Notes
- `web_search_20260209`+ is not ZDR/HIPAA-eligible by default (dynamic filtering); set `allowed_callers: ["direct"]` to turn it off.
- Anthropic has no embedding model; docs point to Voyage AI (strat-product-rag-retrieval).

## Sources
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview ; .../tool-use/web-search-tool ; https://platform.claude.com/llms.txt (feature pages)
