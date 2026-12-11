---
id: mcp-instagram-graph
type: mcp
title: Instagram Graph API MCP (community, e.g. jlbadano/ig-mcp)
summary: "Community MCPs over Meta's official Instagram Graph API: posts, insights, comments, DMs, publishing for Business/Creator accounts."
keywords: [instagram, insta, instagram post, instagram insights, manage comments, instagram dm, upload post, instagram graph api, publish to instagram, business account, creator account, ig mcp, reach and likes, follower stats, reply to comments]
tags:
  activity: [sns-management, data-analysis]
  object: [instagram]
  technique: [human-gate]
status: watch
alternatives: [tool-postiz, tool-instagrapi, tool-sns-automation-apis, skill-instagram-agent-skill]
related: [strat-sns-self-improving-content-loop, tool-instaloader]
implements: [strat-instagram-own-insights]
superseded_by: none
source_url: https://github.com/jlbadano/ig-mcp
install: "npx -y @jlbadano/ig-mcp (needs Meta app + long-lived token)"
signals: {stars: 213, last_commit: 2026-12-08, official: no}
last_verified: 2026-12-11
---
## What
No official Meta Instagram MCP exists (Meta hosts only an ads MCP). Community servers wrap the official Graph API:
profile/media insights, comments, publishing (image/reel/carousel from public URLs), DMs (need app review).
Plugin directory also lists "instagram" (riasistemas channel for DMs/comments, partner-reviewed).

## When to use / not
- Use for your OWN Business/Creator account: analytics, comment triage, scheduled publishing.
- Personal accounts are not supported by the Graph API.

## Pros / Cons
- + Uses the sanctioned API: lowest ban risk among automation options.
- - Setup friction (Meta app, Page link, ~60-day tokens); publish limits (~25-100/day); small projects.

## vs alternatives
- tool-postiz: multi-platform scheduler with its own MCP/agent; prefer for cross-posting calendars.
- tool-instagrapi: private API, full features, high ban/ToS risk; avoid for main accounts.
- mcp-apify: scrape public data of other accounts; prefer for competitor research.
- strat-instagram-own-insights (active): own-account metrics via Insights or the official API directly; safest start.

## Notes
- Access token = full account control; store in env, never in repo.

## Sources
- https://github.com/jlbadano/ig-mcp ; web search 2026-12-11 (no official Meta IG MCP found)
