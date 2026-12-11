---
id: mcp-context7
type: mcp
title: Context7 (Upstash) - up-to-date library docs
summary: "Fetches current, version-specific library docs and code examples into context so Claude stops using outdated APIs. MCP or CLI+skill."
keywords: [context7, official docs, library docs, latest docs, api docs, latest version, up-to-date docs, outdated api, version-specific docs, api reference, docs for library, current docs, deprecated api, hallucinated api, wrong function names]
tags:
  activity: [coding, research]
  object: [library-docs]
  technique: [skill, context-management]
status: active
alternatives: [mcp-exa, mcp-serena]
superseded_by: none
source_url: https://github.com/upstash/context7
install: "npx ctx7 setup --claude (or claude mcp add --transport http context7 https://mcp.context7.com/mcp)"
signals: {stars: 66212, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
Two tools: resolve a library id, then pull focused doc snippets (optionally by topic/version). `npx ctx7 setup`
does OAuth, creates an API key, and installs either CLI+Skill mode or MCP mode. Also `context7@claude-plugins-official`.

## When to use / not
- Use when coding against fast-moving libraries (Next.js, Tailwind, SDKs) or after the model's knowledge cutoff.
- Not for private/internal docs (unless you index them) or general web research.

## Pros / Cons
- + Most common "install first" MCP in 2026 guides; tiny tool surface; free key raises rate limits.
- - Community-submitted library index (quality varies, possible poisoning); queries go to Upstash servers.

## vs alternatives
- mcp-exa: general web/code search incl. GitHub; prefer when the library is not indexed in Context7.
- mcp-serena: semantic navigation of YOUR codebase; complementary, not a docs source.

## Notes
- CLI+skill mode costs fewer context tokens than MCP mode.

## Sources
- https://github.com/upstash/context7 ; firecrawl/composio "best MCP servers 2026" roundups
