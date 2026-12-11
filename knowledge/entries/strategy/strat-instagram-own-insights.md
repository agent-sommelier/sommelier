---
id: strat-instagram-own-insights
type: strategy
title: "Analyse your own Instagram performance via official data"
summary: "Own-account analytics without scrapers: Insights or official Instagram API (reach, views, saves) -> sheet -> beat-the-median review."
keywords: [instagram, instagram insights, performance analysis, reach, saves, instagram analytics, post performance, reels performance, my instagram performance, engagement rate, best posts, account stats, ig analytics, follower growth]
tags:
  activity: [sns-management, data-analysis]
  object: [instagram, spreadsheet]
  technique: [verification]
status: active
alternatives: []
related: [strat-secrets-handling, strat-sns-self-improving-content-loop]
superseded_by: none
source_url: https://developers.facebook.com/docs/instagram-platform/insights
signals: {official: yes}
last_verified: 2026-12-11
---
## What
Needs a professional (Business or Creator) account.
1. Data, safest first: (a) the app's Insights / professional dashboard - copy numbers or screenshots into a sheet;
   (b) the official Instagram API (Instagram Login) media insights: `reach`, `views`, `saved`, `likes`, `comments`,
   `shares`, `total_interactions`, `follows`, `profile_visits` (+ Reels/Stories metrics); permissions
   `instagram_business_basic` + `instagram_business_manage_insights`; `impressions` is deprecated for media after
   2024-07-02. Keep the token per strat-secrets-handling and read-only.
2. Analyse in code (strat-data-analysis-compute-verify): per post rate = saves/reach, shares/reach; compare to your
   median by format and hook.
3. Weekly: a beat-the-median table, then change one variable (hook, length, cover, time) and log it.

## When to use / not
- Use: measuring your own posts/Reels; the measure step of strat-sns-self-improving-content-loop.
- Not: competitor accounts (no official insights; scrapers break ToS - tool-instaloader/apify are risky).

## Implemented by / related
- mcp-instagram-graph (implements step 1b): community MCPs over the same API (also post/DM); unvetted, watch.
- strat-sns-self-improving-content-loop (related): full automated post-and-measure loop; this is its manual, safe
  measure step.

## Notes
- Accounts Center "Export your information" gives an account data export (can take time); a Meta Business Suite CSV
  export of insights is described only by third parties - unverified.

## Sources
- https://developers.facebook.com/docs/instagram-platform/insights ; https://help.instagram.com/181231772500920/
