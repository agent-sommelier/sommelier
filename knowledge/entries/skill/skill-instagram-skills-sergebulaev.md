---
id: skill-instagram-skills-sergebulaev
type: skill
title: instagram-skills (sergebulaev)
summary: "Nine Instagram marketing skills: captions, carousels, Reels hooks, hashtags, profile, weekly plan; draft-only unless Publora is connected."
keywords: [instagram, instagram marketing, hashtags, reels hook, carousel, schedule posts, instagram caption, instagram profile, weekly content plan, publora, grow instagram, instagram content, post ideas, reels ideas]
tags:
  activity: [sns-management, writing]
  object: [instagram]
  technique: []
status: watch
alternatives: [skill-marketingskills, tool-postiz]
superseded_by: none
source_url: https://github.com/sergebulaev/instagram-skills
install: "npx skills add sergebulaev/instagram-skills"
signals: {stars: 1033, last_commit: 2026-12-04, official: no}
last_verified: 2026-12-11
---
## What
Draft -> humanize -> approval -> publish flow. Draft-only by default (you post in the app with your own media).
Optional auto-post goes through the bundle's own `lib/publora_client.py` (`PUBLORA_API_KEY` +
`INSTAGRAM_PLATFORM_ID`, Business/Creator account); Publora's separate `publora/skills` are not needed.
`ig-audience-insights` reads niche/profile data via Apify (`APIFY_TOKEN`). Also installs as a plugin:
`/plugin marketplace add sergebulaev/instagram-skills`, then `/plugin install instagram-skills@instagram-skills`.

## When to use / not
- Use: drafting captions, hooks, hashtags and a weekly plan in your voice, with you posting by hand.
- Not: unattended posting; nothing here reviews images or video, you supply the media. Auto-post and niche
  data need third-party accounts (Publora, Apify).

## vs alternatives
- tool-postiz: alternative publishing/scheduling backend.
- skill-instagram-agent-skill: richer command set and hook formulas, but unmaintained; prefer for drafting depth.
- skill-marketingskills: cross-network marketing generalist.

## Notes
`watch`: young (created 2026-07) but steadily maintained. Auto-posting needs a Publora account; confirm every post before it goes live.

## Sources
- https://github.com/sergebulaev/instagram-skills (README + .env.example, checked 2026-12-11) ; https://skillsmp.com/creators/sergebulaev/instagram-skills
