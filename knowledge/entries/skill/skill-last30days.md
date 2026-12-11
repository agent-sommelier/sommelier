---
id: skill-last30days
type: skill
title: last30days (mvanhorn) social research skill
summary: "Researches any topic across Reddit, X, YouTube, TikTok, HN, Polymarket, GitHub and web for the last 30 days, scored by real engagement."
keywords: [latest trends, trend research, research, reddit, social research, community reaction, last 30 days, last30days, trending now, reddit research, what people say, recent buzz, whats trending, social media buzz, public opinion]
tags:
  activity: [research, sns-management]
  object: [youtube, social-media]
  technique: [subagent]
status: active
alternatives: [skill-social-media-research, skill-notebooklm]
related: [skill-youtube-full]
superseded_by: none
source_url: https://github.com/mvanhorn/last30days-skill
install: "/plugin marketplace add mvanhorn/last30days-skill && /plugin install last30days"
signals: {stars: 83151, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
`/last30days <topic>` searches sources in parallel, ranks by upvotes/likes/engagement, and an agent judge writes
one brief with citations. Reddit, HN, Polymarket, GitHub, arXiv work without keys; a setup wizard unlocks X,
YouTube, TikTok via your keys/browser sessions.

## When to use / not
- Use: "what is the community saying right now" about a tool, person, company, trend; fresh AI-tool news.
- Not: academic literature reviews; evergreen facts.

## vs alternatives
- skill-social-media-research: creator/competitor analytics (outliers, comments) via paid ScrapeCreators API; prefer for SNS strategy.
- skill-academic-research-skills: papers and citations; prefer for scholarly work.
- Claude's built-in deep research / WebSearch: broader web, weaker on Reddit/X engagement.

## Notes
First run installs several helper CLIs and may use your logged-in browser sessions: review before granting.
Token-heavy (many parallel fetches).

## Sources
- https://github.com/mvanhorn/last30days-skill ; https://www.shareuhack.com/en/tools/claude-skills-ranking
