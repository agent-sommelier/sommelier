# I Grew a Faceless Instagram With Claude (Real Results) — Nate Herk | AI Automation (2026-11-27, 13:42, 88,239 views) — https://www.youtube.com/watch?v=9gZXj1dqp40
Trust: practitioner/influencer, SPONSORED by Blotato (says so at [06:36]; affiliate code in description); signal quality 3/5 — real account and real
numbers shown on screen (Instagram insights, tracker sheet, Blotato dashboard), concrete pipeline diagram, but one account, self-reported, no
control, and the publishing tool is the sponsor. The skills themselves are not shown (only a free "resource guide" behind his Skool community).

## Pipeline as shown (diagram "How the AIS Instagram carousels get made and how the numbers feed back in", frames f_00008, f_00044-f_00050)
Trigger: Claude Code scheduled task "every 4 hours" (or ad hoc: paste an X link + "make me an AIS carousel about this").
1. Find — big stories + live sagas — TwitterAPI.io (X), WebSearch, Scrape Creators.
2. Research — primary source, fact sheet — headless Chromium (screenshots; downloads + clips videos).
3. Build — HTML slides, real video + replies — kie.ai + Higgsfield "(only if nothing real)".
4. Render + review — swipe preview, layout check — "Nate approves (or standing approval)"; routine runs with auto-approval.
5. Publish — carousel goes live — Blotato API; "ClickUp ledger" on diagram (spoken: Google Sheets tracker).
6. Comment to DM — keyword -> follow -> link — Blotato DM automations.
Feedback (green, "24h later"): Measure (24h + 7d reach, shares, saves, comments; Blotato analytics API) -> Tracker sheet (one row per post;
Google Sheets via gws CLI, Google login) -> Scoreboard (what beat the median, what's hot on big pages; Scrape Creators on competitor pages)
-> Growth log + lessons (Monday review: one change to try this week; docs/GROWTH-LOG.md, docs/LESSONS.md). "Every run reads the
scoreboard before it picks the next story." Dashed boxes = API, login or person.
Run log of the live demo (f_00013): read post -> research story -> plan format/cover/slides -> gather clips/assets -> build, render,
visually check -> caption, preview, export, tracker. Before posting on "approve" it re-checks that sources are still accurate [09:39].

## Items
- [NEW] strategy — Self-improving faceless SNS content loop (find -> research -> build -> render/review -> publish -> comment-to-DM -> measure -> scoreboard -> weekly lessons)
  What: Scheduled Claude Code task every 4h builds branded carousels from news; posts via a scheduler API; 24h/7d metrics land in a tracker
  sheet; a scoreboard (beat-the-median + competitor "hot on big pages") is read before each story pick; a Monday review writes GROWTH-LOG.md /
  LESSONS.md and changes ONE thing in the skill per week. Whole system = "markdown files, skills and a few API keys", portable to a VPS.
  Evidence: [00:14]-[01:45], [02:13]-[03:19], [10:06]-[11:58]; diagram f_00044-f_00050 (sheet_005/006)  Confidence: high (shown)
  Proposed entry: id=strat-sns-self-improving-content-loop, tags a:sns-management a:automation o:instagram t:scheduling t:skill t:verification,
  keywords_ko [Instagram automation, faceless account, carousel automation, automated SNS operation, performance feedback, weekly retrospective, auto posting], summary "Scheduled skill finds stories,
  builds and posts carousels, logs 24h/7d metrics to a sheet, reads a beat-the-median scoreboard each run and changes one thing weekly."
- [UPDATE strat-content-repurposing-skill-chain] strategy — add the feedback half and the "one change per week" rule
  What: existing entry ends at "log performance back into a file"; add concrete loop (tracker row per post, median scoreboard, competitor
  pages, weekly GROWTH-LOG/LESSONS -> skill edit) and cross-link to the new loop entry. Note the opposite stance on the human gate:
  Nate uses "standing approval" (auto-post) for the routine and approval only for ad hoc runs [03:01]-[03:11].  Evidence: [10:12]-[11:38]  Confidence: high
- [NEW] tool — Blotato (multi-platform publishing + comment-to-DM automations + analytics API)
  What: Scheduler for Instagram, Facebook, TikTok, YouTube, LinkedIn, X, Threads, Pinterest, Bluesky, Slack, Discord (connect dialog f_00030);
  claims official Instagram/Facebook integration [06:21]; API key from Settings into Claude Code `.env` (or a connector) [06:46]-[06:58];
  DM automations: comment keyword -> "follow us, tap done when you followed" -> send resource link (follow-gated) [07:21]-[08:13];
  analytics API for reach/shares/saves/comments [10:45]; plans limit scheduled posts and DM automations [08:14]. Paid; sponsor of the video.
  Evidence: [05:18]-[08:27]; frames f_00024-f_00035  Confidence: high (features shown) / low (independence)
  Proposed entry: id=tool-blotato, tags a:sns-management a:automation o:instagram t:api t:scheduling, keywords_ko [Blotato, SNS scheduled posting,
  comment DM automation, Instagram DM, multi-platform posting, social scheduler], summary "Paid scheduler for 11 platforms with official IG/FB integration, comment-keyword
  DM automations and an analytics API; Claude drives it via API key in .env." alternatives: tool-postiz, mcp-instagram-graph.
- [NEW] tool — TwitterAPI.io (third-party X/Twitter data API)
  What: used in the Find step to read X posts/replies (cheaper alternative to the official X API; pay-per-use). Name from diagram f_00009/f_00044.
  Evidence: [02:25], diagram  Confidence: med (name on screen; pricing not shown)
  Proposed entry: id=tool-twitterapi-io, tags a:research a:sns-management o:x t:api, keywords_ko [Twitter API, X data, tweet collection, X crawling],
  summary "Third-party pay-per-call X API for reading posts, replies and trends; used as the 'find stories' source in SNS agent pipelines."
  Note ToS: unofficial scraping-based API; X terms risk.
- [NEW] tool — Scrape Creators (social-media scraping API)
  What: subscription API that returns public data from Instagram/TikTok/YouTube etc.; used for other platforms in Find and for the competitor
  scoreboard ("what's hot on big pages"); API key in `.env` [11:04]-[11:16].  Evidence: [02:28], [11:04]-[11:16]; diagram  Confidence: med
  Proposed entry: id=tool-scrape-creators, tags a:research a:sns-management o:instagram o:tiktok t:api, keywords_ko [Scrape Creators,
  competitor account analysis, SNS scraping, Instagram crawling, TikTok data], summary "Paid API for public social data (IG, TikTok, YouTube...); feeds competitor
  scoreboards and story discovery in Claude SNS loops." alternatives: mcp-apify, skill-social-media-research.
- [UPDATE tool-creative-asset-generators] tool — kie.ai + Higgsfield as image/video generators, "only if nothing real"
  What: add kie.ai (aggregator API for many image/video models) and Higgsfield; rule from the diagram: generate only when no real
  screenshot/clip exists — real primary-source media first.  Evidence: [02:41]-[02:47], diagram f_00011  Confidence: med
- [NEW] tool — Google Workspace CLI `gws` (googleworkspace/cli, community, ~32.7k stars)
  What: CLI over Workspace APIs (Sheets, Drive, Docs...) with Google login; Nate uses it for the tracker sheet instead of an MCP; alternatives he
  names: a Claude artifact, ClickUp or Notion board [10:50]-[11:00].  Evidence: [10:50], diagram f_00048 "Google Sheets (gws CLI, Google login)"
  Confidence: med (repo verified via gh: "Community CLI for Google Workspace APIs", pushed 2026-12-05)
  Proposed entry: id=tool-gws-cli, tags a:automation a:data-analysis o:google-workspace t:cli, keywords_ko [Google Sheets, Google Workspace CLI,
  sheet automation, Google Drive, gws], summary "Community CLI for Google Workspace APIs (Sheets, Drive, Docs, Gmail); agents log rows and read files
  with a Google login, no MCP needed." Related: strat-cli-skills-vs-mcp-choice.
- [NEW] strategy/anti-pattern — Warm up a new social account before automating (avoid "view jail")
  What: drip posts slowly at first; use the account by hand (scroll niche content, like, comment) so it looks human and the algorithm learns the
  niche; otherwise reach gets throttled. Claim, no data.  Evidence: [04:13]-[04:45]  Confidence: low (folk wisdom)
  Proposed entry: fold into strat-sns-self-improving-content-loop as a "Risks / start-up" note rather than a separate entry.
- [NEW] strategy — Comment-keyword lead magnet (comment WORD -> DM with resource)
  What: end a carousel with "comment MOTION and we'll DM you the prompts"; drove ~500 comments on a 38k-view post [00:52]-[01:19]; the
  skill also auto-creates the resource doc and the DM automation per post [07:13]-[07:17]. Follow-gating optional.
  Evidence: [00:48]-[01:23], [07:21]-[08:13]  Confidence: high (shown)  Proposed: note inside strat-sns-self-improving-content-loop.
- [KNOWN strat-interview-driven-spec] strategy — Hand a written setup guide to Claude and let it interview you
  What: guide "written for two readers: you, and the AI agent"; prompt to start: read the guide, interview me about audience/gifts/brand, set up
  each piece in order (tracker sheet, carousel skill, Blotato publishing + DM scripts, routine, feedback loop), "Ask before posting anything or
  switching on an automation"; "build each piece as a script it can run and check, not as one long prompt."  Evidence: [01:48], frame f_00007
  Confidence: high. Could add the two-reader guide + "scripts not one long prompt" line as an example.
- [KNOWN feat-scheduled-tasks-desktop / feat-scheduled-tasks-cloud] feature — routine every 4 hours ("put this on a routine")  Evidence: [01:28]-[01:40]
- [KNOWN strat-prompt-cache-friendly-sessions] — his Claude Code Desktop shows a custom status band "cache warm 60m | ctx 203k | rewrite ≈ $1.62 |
  week 19% | session $3.53 | handoff" (f_00016) — same cache-keeper mod already recorded. Model bar: Opus 5.5, Fast, High, Auto.
- [KNOWN strat-verification-feedback-loop-browser] — headless Chromium screenshots of sources + visual check of rendered slides before export.

## Measured results (author's claims, on screen)
- 0 -> 3,500 followers in 60 days (account started 2026-09-24, 3,500 on 2026-11-24) [00:00]-[00:11]; profile shows 295 posts, 3,553 followers
  (f_00019/f_00052) => roughly 5 posts/day. "99% automated" except early manual setup.
- Best post "Internet reacts to Anthropic's IPO": ~294.8k views, 99% from non-followers (insights panel f_00004) [00:33]-[00:47].
- Keyword post: ~38k views, ~500 comments via "comment MOTION" CTA [00:52]-[00:56].
- Blotato dashboard: 13-14 connected accounts across his brands; DM automations with 33-60% "replied" rates (f_00026, f_00028).
- Monetisation not yet achieved: "there will be monetization opportunities at some point" (sponsors, account sale, funnel) [12:24]-[12:45].

## Platform-policy / risk notes (for the ontology entry, not claims from the video unless cited)
- Auto-posting news with "standing approval" (no human gate) at ~5 posts/day: misinformation risk; mitigated only by an automated source
  re-check [09:39]. The FBI-hack demo carousel was not AI-related and the agent itself flagged "no AI claims in here" [08:46].
- Reposting others' X posts/replies, screenshots and downloaded video clips in carousels: copyright / Instagram originality downranking risk.
- Generated images (kie.ai/Higgsfield) of real people/news: Meta requires "AI info" labelling of photorealistic AI media; deepfake-of-public-figure risk.
- Follow-gated DMs ("follow first, then we send the link") and comment-to-DM automation: allowed via official Messaging API within Meta's 24h
  window, but incentivised follows can conflict with Instagram's inauthentic-behaviour rules — use the official integration only (he stresses
  Blotato is an official IG/FB integration). Contrast tool-instagrapi (private API, ban risk).
- Third-party X data APIs (TwitterAPI.io) and scrapers (Scrape Creators) operate outside X/Meta official APIs: ToS risk, keys in .env.
- New-account throttling ("view jail") claim -> warm up, drip posts.

## Outdated / superseded claims
- None about Claude itself. Diagram says "ClickUp ledger" under Publish while speech says Google Sheets — the stack changed over time; treat
  the tracker store as interchangeable (Sheets/gws, artifact, ClickUp, Notion).

## Notable quotes (<=15 words each, at most 2)
- "the system is basically just markdown files, skills and a few API keys" [11:53]
- "Every run reads the scoreboard before it picks the next story." (diagram caption, f_00050)
