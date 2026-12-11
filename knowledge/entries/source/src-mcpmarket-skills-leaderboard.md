---
id: src-mcpmarket-skills-leaderboard
type: source
title: MCP Market Agent Skills Leaderboard
summary: "Skill directory ranking individual skills by the GitHub stars of their parent repo; good for discovery, weak as a quality signal."
keywords: [skill ranking, leaderboard, mcp market, skill market, skills leaderboard, mcp market skills, skill stars, popular skills, skill popularity, trending skills, most starred]
tags:
  activity: [meta, research]
  object: [claude-code]
  technique: [skill]
status: active
alternatives: [src-skills-sh, src-shareuhack-skills-ranking]
superseded_by: none
source_url: https://mcpmarket.com/tools/skills/leaderboard
signals: {official: no}
last_verified: 2026-12-11
---
## What
mcpmarket.com lists skills scraped from GitHub and publishes daily "top skill list" pages (also /ko, /ja, /zh).

## Caveats
- Ranking inherits the parent repo's stars, so any small skill inside a mega-repo (BMAD, sickn33 collections)
  can rank #1 (e.g. 2026-05-31 #1 was a BMAD checkpoint-review skill). Not per-need.
- Returned HTTP 429 to automated fetches on 2026-12-11; open in a browser or use the daily list URLs
  (`/daily/skills/top-skill-list-<month>-<day>-<year>`).

- Browser check 2026-12-11 (top 100): #1-#7 are all from the OpenClaw repo (388k stars each: local TTS,
  background coding agent, meme maker...), #11-#100 mostly from Everything Claude Code (244k/215k, see
  plugin-everything-claude-code), with many duplicates (3x "Frontend Slides", 4x "Exa Neural Search").
  Useful only to spot individual skills inside mega-repos; compare by need, never by rank.

## Sources
- https://mcpmarket.com/ko/tools/skills/leaderboard (user-provided)
- https://mcpmarket.com/daily/skills/top-skill-list-may-31-2026
