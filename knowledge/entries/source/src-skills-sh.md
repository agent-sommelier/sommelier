---
id: src-skills-sh
type: source
title: skills.sh (Vercel open agent skills directory and leaderboard)
summary: "Install-count leaderboard behind the npx skills CLI; best breadth signal for agent skills, but counts are gamed by spam forks."
keywords: [skills directory, skill ranking, leaderboard, install count, npx skills, skills.sh, skill installs, browse skills, most installed skills, skill catalog, skills cli]
tags:
  activity: [meta, research]
  object: [claude-code]
  technique: [skill]
status: active
alternatives: [src-voltagent-awesome-agent-skills]
related: [strat-vet-third-party-skills]
superseded_by: none
source_url: https://skills.sh/
signals: {official: no}
last_verified: 2026-12-11
---
## What
Directory run by Vercel Labs for the `npx skills` CLI (vercel-labs/skills, 43k stars). Ranks individual skills by
anonymous install telemetry: All Time, Trending (24h), Hot. Each skill page links to its GitHub source.

## How to use it
- Weekly: check Trending for new entrants; confirm the owner repo on GitHub (stars, commits, real author).
- Search `skills.sh/<owner>/<repo>` for per-repo install badges.

## Caveats (seen 2026-12-11)
- Install counts are easy to inflate: dozens of `<random-owner>/superpowers` repos (ai-video-generation,
  twitter-automation, ai-avatar-video) sit near the top with ~0.6–1M installs each — name-squatting the
  well-known obra/superpowers. `designed-by-ai/skills` shows 1.9M installs with 59 GitHub stars.
- Vendor bundles (Lark/Feishu, Azure, HeyGen) inflate counts via auto-install of whole sets.
- Snapshot (video frame, late Nov 2026): 1,492,591 skills all-time; top find-skills 4.5M, hyperframes-cli 1.7M,
  agent-browser 1.6M, hyperframes 1.6M, grill-me 1.6M, design-mobile-apps (designed-by-ai, a Sleek vendor skill
  needing an API key) 1.6M.
- Vercel (tweet relayed on video, Nov 2026): ~1 million skills and ~280 million installs in 7 months - growth is
  mostly noise; vet any pick (strat-vet-third-party-skills).
- Treat installs as a noise filter only; cross-check GitHub stars, commit history and the SKILL.md contents.

## Sources
- https://skills.sh/ and https://skills.sh/trending (fetched 2026-12-11)
- https://github.com/vercel-labs/skills
- https://www.youtube.com/watch?v=XJILzLeuAfg (Eralnam / Boston Builder, 2026-11-25; influencer; leaderboard frame [22:30])
- https://www.youtube.com/watch?v=S2bgAvhOync (Eric Tech, 2026-11-26; Vercel tweet [00:14])
