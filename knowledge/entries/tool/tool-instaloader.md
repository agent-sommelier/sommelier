---
id: tool-instaloader
type: tool
title: Instaloader - Instagram public data downloader
summary: "Python CLI/library to download Instagram posts, reels, captions, comments and profile metadata; read-only, rate-limited."
keywords: [instaloader, instagram, instagram download, collect posts, download reels, download instagram, scrape instagram profile, download posts, public instagram profile, download comments, backup instagram, save instagram photos, instagram captions]
tags:
  activity: [sns-management, research, data-analysis]
  object: [instagram]
  technique: [cli]
status: active
alternatives: [tool-yt-dlp]
superseded_by: none
source_url: https://github.com/instaloader/instaloader
install: "pip install instaloader"
signals: {stars: 14094, last_commit: 2026-12-01, official: no}
last_verified: 2026-12-11
---
## What
`instaloader profile <name>` downloads media + captions + metadata JSON; supports hashtags, stories (logged in),
comments, resume, fast-update.

## When to use / not
- Use for small research pulls of public content (own account archive, a few reference accounts).
- Not for posting or account management; not for large-scale scraping.

## Pros / Cons
- + Free, local, read-only, mature.
- - Instagram aggressively rate-limits/blocks; logging in risks checkpoints on your account; scraping breaches Instagram ToS - use a non-primary account or official API.

## vs alternatives
- mcp-apify: hosted scrapers with proxies; prefer for scale (paid).
- tool-instagrapi: private API with write actions; higher risk.
- mcp-instagram-graph: official API for your own Business account; prefer for your own analytics.

## Sources
- https://github.com/instaloader/instaloader
