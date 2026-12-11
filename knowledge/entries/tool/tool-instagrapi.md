---
id: tool-instagrapi
type: tool
title: instagrapi - Instagram private API library (high ToS risk)
summary: "Python wrapper of Instagram's private mobile API: post, DM, follow, insights. Powerful but violates ToS and risks bans."
keywords: [instagrapi, instagram automation, instagram bot, unofficial api, account ban risk, unofficial instagram api, private api, auto follow, account ban, send instagram dms, auto post to instagram, instagram python library]
tags:
  activity: [sns-management, automation]
  object: [instagram]
  technique: [cli]
status: watch
alternatives: [tool-postiz, tool-instaloader, tool-sns-automation-apis]
superseded_by: none
source_url: https://github.com/subzeroid/instagrapi
install: "pip install instagrapi"
signals: {stars: 7256, last_commit: 2026-12-08, official: no}
last_verified: 2026-12-11
---
## What
Logs in as a user (session/2FA) and calls private endpoints: upload photo/reel/story, DMs, comments, followers,
hashtag/location search. Maintainers also sell a hosted API (HikerAPI).

## When to use / not
- Only for throwaway/test accounts or features the Graph API lacks, with explicit user acceptance of risk.
- Do not use on a main/brand account; never let an agent run it unattended.

## Pros / Cons
- + Most complete feature set, works on personal accounts.
- - Violates Instagram ToS; action blocks, checkpoints, permanent bans; stores session credentials.

## vs alternatives
- mcp-instagram-graph: official API, Business/Creator only; prefer for anything important.
- tool-postiz: official-API scheduler; prefer for publishing.

## Sources
- https://github.com/subzeroid/instagrapi
