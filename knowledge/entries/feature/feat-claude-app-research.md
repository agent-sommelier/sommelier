---
id: feat-claude-app-research
type: feature
title: claude.ai Research (multi-search cited reports)
summary: "claude.ai Research: chained web/connector searches for minutes -> cited report; paid plans; state conditions and 'mark unverified'."
keywords: [research mode, claude research, web research, cited report, sources, find grants, claude.ai research, multi source search, research button, long web search, thorough answer, background research]
tags:
  activity: [research]
  object: [claude-app, web-data]
  technique: [prompting]
status: active
alternatives: [mcp-exa, skill-academic-research-skills, skill-anthropic-deep-research, feat-web-search-fetch]
related: [feat-dynamic-workflows]
superseded_by: none
source_url: https://support.claude.com/en/articles/11088861-using-research-on-claude-ai
signals: {official: yes}
last_verified: 2027-01-02
---
## What
Turn on Research in the composer ("+" > Research; on mobile maybe under "More"; web search must be on). Claude runs several searches
that build on each other, can also read connected tools (Google Workspace etc.; on mobile web only), and returns a
report with citations in minutes. Paid plans (Pro, Max, Ultra, Team, Enterprise) on web, desktop and mobile; uses limits
faster than normal chat. Cannot use local MCP servers configured in Claude Desktop.
Prompt pattern (video): task + "conditions:" bullets (region, eligibility, "cite official notices, write
'unconfirmed' when not verified") + result shape (conclusion first, then a table with source links). Shown run:
109 sources, 5 min 38 s.

## When to use / not
- Use: one-off desk research in the claude.ai app (grants, vendors, regulations, market scans).
- Not: research inside a repo or one you want repeatable/scripted - use Claude Code with search MCPs or
  feat-dynamic-workflows.

## Pros / Cons
- Pros: no setup; citations to check; can include your connected documents.
- Cons: paid plans only; heavier usage; still verify key claims at the cited source.

## vs alternatives
- mcp-exa: search inside Claude Code. feat-dynamic-workflows: large scripted fan-out with cross-checking.
- skill-anthropic-deep-research: installed skill doing the same multi-source report inside Claude Code/Cowork with subagents.

## Sources
- https://support.claude.com/en/articles/11088861-using-research-on-claude-ai
- https://www.youtube.com/watch?v=Z2alL7ve3bg (Greenkokki AI, 2026-11-14; [05:13]-[06:08]; detail in research/videos/Z2alL7ve3bg.md)
