---
id: strat-sns-self-improving-content-loop
type: strategy
title: Self-improving SNS content loop - scheduled build, metrics tracker, scoreboard, weekly lesson
summary: "Scheduled skill posts carousels, logs 24h/7d metrics to a sheet, reads beat-the-median scoreboard each run, changes one thing weekly."
keywords: [instagram automation, instagram, auto posting, carousel, faceless account, social media automation, performance feedback, weekly retrospective, posting schedule, scoreboard, content metrics, self-improving content, better over time, real numbers, grow followers]
tags:
  activity: [sns-management, automation, data-analysis]
  object: [instagram, social-media, spreadsheet]
  technique: [scheduling, skill, verification]
status: watch
alternatives: []
related: [tool-sns-automation-apis, tool-creative-asset-generators, tool-google-workspace-cli, tool-postiz, tool-instagrapi, strat-staged-claude-video-edit]
superseded_by: none
source_url: https://www.youtube.com/watch?v=9gZXj1dqp40
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Faceless Instagram news-carousel account run by a Claude Code scheduled task (every 4 h, or ad hoc from a pasted X
link). "Just markdown files, skills and a few API keys" - portable to a VPS.
1. Find: big stories + live sagas (X data API, WebSearch, social scraper; tool-sns-automation-apis).
2. Research: primary source + fact sheet; headless Chromium screenshots, downloads/clips real video.
3. Build: HTML slides with real media; generated images "only if nothing real" (tool-creative-asset-generators).
4. Render + review: swipe preview, visual layout check, re-check sources are still accurate before posting.
5. Publish via a scheduler API; 6. comment-keyword -> DM with the resource (lead magnet, ~500 comments on a 38k-view post).
Feedback half: 24h and 7d reach/shares/saves/comments -> one tracker row per post (Google Sheets via
tool-google-workspace-cli; an artifact, Notion or ClickUp works too) -> scoreboard (what beat the median + what is hot
on big competitor pages) -> Monday review writes `GROWTH-LOG.md` / `LESSONS.md` and changes ONE thing in the skill.
"Every run reads the scoreboard before it picks the next story." Setup: hand Claude a written guide and let it
interview you (strat-interview-driven-spec), build each piece as a checkable script, not one long prompt.

## When to use / not
- Use: repeatable post formats where metrics are available by API; when you will review the weekly lessons yourself.
- Not: personal-voice accounts; news niches where one wrong post is costly; anything you won't watch for weeks.

## Platform policy risks (do not recommend the risky parts)
- Auto-posting with "standing approval" (no human gate, ~5 posts/day): misinformation and brand risk; keep a human
  approval step (strat-human-gate-irreversible-actions) at least until the format is proven.
- Reusing others' posts, screenshots and downloaded clips: copyright and Instagram unoriginal-content downranking.
- AI-generated photoreal images of real people/news: Meta "AI info" label duty; deepfake risk - label or avoid.
- Third-party X APIs and social scrapers sit outside official APIs: ToS risk; publish only through official
  integrations (tool-postiz, mcp-instagram-graph, or a vendor using the official Graph API) - never tool-instagrapi.
- Follow-gated DMs and recolored/re-hooked duplicates posted to slip past Instagram's similar-content filter (claimed
  in EYzW3slyG24 for Trial Reels): inauthentic-behaviour/spam risk. Do not recommend; genuine hook A/B tests only.
- New accounts: creator advises a slow, manual warm-up before automating (folk wisdom, no data).

## Pros / Cons
- Pros: closes the loop that most repurposing tutorials leave open; one-change-per-week keeps learning attributable.
- Cons: single self-reported account (0 -> 3,500 followers in 60 days, ~295 posts, best post ~295k views, no
  monetisation yet); sponsor's tool in the stack; the skills themselves are not public.

## vs alternatives
- strat-content-repurposing-skill-chain: one long piece -> many posts with a human gate; add this feedback half to it.
- strat-instagram-own-insights: only the measure step, manual and official-data only; start there.

## Sources
- https://www.youtube.com/watch?v=9gZXj1dqp40 (Nate Herk, 2026-11-27, sponsored by Blotato [06:36]; pipeline [02:13]-[03:19],
  standing approval [03:01]-[03:11], warm-up [04:13]-[04:45], DM automation [07:21]-[08:13], source re-check [09:39],
  feedback loop [10:06]-[11:58], results [00:00]-[01:23])
- https://www.youtube.com/watch?v=EYzW3slyG24 (Chase AI, 2026-12-07; Trial Reels variants [18:35]-[19:48])
