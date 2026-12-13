---
id: skill-k-skill
type: skill
title: k-skill (NomaDamas) Korean services skill pack
summary: "130+ skills for Korean life and work: KTX/bus, Kakao Map, real estate, law, DART, HWP editing, Naver news/blog, Korean humanizer."
keywords: [korean, hwp, hangul document, naver, kakao map, spell check, real estate, korean law, korean services, ktx, dart, korean company filings, korean news, train tickets korea, korean humanizer]
tags:
  activity: [research, writing, document-processing]
  object: [korean]
  technique: []
status: active
alternatives: []
related: [strat-korean-translation-localization]
superseded_by: none
source_url: https://github.com/NomaDamas/k-skill
install: "npx --yes skills add NomaDamas/k-skill --skill <name> -g"
signals: {stars: 8675, last_commit: 2026-12-09, official: no}
last_verified: 2026-12-13
---
## What
By NomaDamas (Marker-Inc-Korea, AutoRAG team). Notable: korean-spell-check, korean-humanizer,
korean-character-count, hwp / rhwp-edit (HWP files), korean-law-search, k-dart, kosis-stats, bok-ecos-stats,
naver-news-search, naver-blog-research, naver-ad-performance, kakao-map, korean-transit-route, railway-timetable,
real-estate-search, delivery-tracking, coupang/danawa price search.

## When to use / not
- Use: any Korea-specific data or document task (HWP, laws, public stats, Naver).
- Not: install `--all` (130+ descriptions bloat context) - pick per need.

## vs alternatives
- skill-humanizer: English AI-tell removal; k-skill's korean-humanizer is the Korean counterpart.
- skill-im-not-ai: standalone Korean humanizer with scan + light/standard/heavy rewrite; deeper than k-skill's
  korean-humanizer - compare on your own text.

## Notes
Several skills route through the author's proxy server ("via proxy") or need public-data API keys; booking
skills (bus, forest lodge) can take real actions - confirm before any reservation or payment.

The README counts 134 skills and says the CLI collects usage statistics (no arguments or file contents);
opt out with `KSKILL_ANALYTICS_DISABLED=1`. The railway timetable skill is lookup only (no booking).
A user report (2026-07) found setup tricky (marketplace prompt takes the repo name only; Node.js needed) and
that most skills work without keys through the hosted proxy; train booking and patent search need credentials.

## Sources
- https://github.com/NomaDamas/k-skill (README, opened 2026-12-13)
- https://www.gpters.org/dev/post/take-peek-k-skill-0EyBvhb5dFgEyop (GPTers community user, 2026-07-28; installed in Claude Code, tried Kurly and Naver news searches; setup pitfalls)
