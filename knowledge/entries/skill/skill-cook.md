---
id: skill-cook
type: skill
title: Cook (Leonxlnx) - long reference-matching build loop with critics
summary: "Leon Lin's /cook loop: intake w/ defaults, refs + numeric per-axis bar, build -> stills -> zero-context critics to >=9/10; runs 8h+ default"
keywords: [cook, reference matching, design reference, long autonomous run, design loop, critic loop, match reference, 8 hour run, overnight build, zero context critic, every axis, long build loop, same as reference, look like this, match screenshot]
tags:
  activity: [design, frontend, creative-coding]
  object: [web-ui, 3d]
  technique: [verification, subagent]
status: watch
alternatives: [skill-taste-skill, skill-hallmark, skill-impeccable]
related: [strat-ai-ui-tells-checklist, strat-anthropic-long-running-harness, strat-spec-prompt-priorities-done-condition]
implements: [strat-blind-critic-subagent, strat-reference-image-first-build]
superseded_by: none
source_url: https://github.com/Leonxlnx/cook
install: "npx skills add Leonxlnx/cook"
signals: {stars: 1154, last_commit: 2026-10-31, license: MIT, official: no}
last_verified: 2026-12-11
---
## What
By the taste-skill author (Leon Lin, @LexnLin). Repo description: "Give your agent a target, a bar and time, then let
it cook" - for visual builds that must match reference images or videos (polished UI, three.js/WebGL/shaders,
code-rendered films, motion, games). Run `/cook <what to build>` (`$cook` in Codex); also triggers on "let it cook",
"99%", "9/10 minimum", "at least 8h" or attached reference images.
- Intake (`references/intake.md`): 10 questions, each with a default ("defaults" accepted): what + stack (required),
  references (attached files; recreate closely), bar (99.9% similarity per dimension for stills; video refs ~8.5/10,
  target >=9/10; dimensions composition, light, color, materials, detail density, motion - for UI mapped to layout,
  typography, interaction), time (visual build: floor 8h; small job: hard cap 1.5h), hard rules (zero external assets,
  slop ban list, see strat-ai-ui-tells-checklist), deliverable (approved stills, then a ~1 min 1080p30 video),
  hardware (default: weak integrated GPU, quality from offline rendering), usage (5h window, ~20%/hour, never 100%),
  permissions (free licensed audio only; no push or publish).
  Then "After this I work without asking until it is done."
- Loop: build -> stills -> zero-context critics (each in its own context) -> fix against the bar; final polish only
  after the user approves stills. Files: `cook/BRIEF.md`, `cook/ROUNDS.md` (time floor, bar, calibration offset,
  usage pacing, gates, decisions log), `compare/rNN/` side-by-sides, `harness/` (shoot, compare, grade scripts).

## When to use / not
- Use: a showcase page or visual piece where matching references matters more than time or cost.
- Not: normal pages (taste-skill/hallmark finish in one pass), anything on a tight usage budget.

## Pros / Cons
- Pros: packages reference-first + numeric bar + blind critics + usage pacing into one loop; asks everything up front.
- Cons: hours of runtime and a large share of a usage window by default; quality unmeasured (one AI Labs test asked
  for a 99% match and reached ~66%); new repo.

## vs alternatives
- skill-taste-skill: same author, one-pass art direction + self-check (A/B: 3.1x time / 6x cost); prefer by default.
- skill-hallmark: cheaper 0-tell result in the A/B. strat-blind-critic-subagent: same critic idea without the skill.

## Notes
- Always set a time cap, the deliverable and your usage limit in the intake: a visual build defaults to an 8 h floor
  and a 1-minute video, not a web page.
- AI Labs video run (web UI variant, not repo defaults): refs were 4-6 real sites via Inspo
  (mcp-design-reference-archives), photos from Unsplash/Pexels, deliverable a local site + desktop/mobile stills.
- Not adopted: A/B it against taste-skill on one real task first (strat-ab-test-skill-before-adoption) - expect cost
  far above taste-skill's 6x.

## Sources
- https://github.com/Leonxlnx/cook (checked 2026-12-11: SKILL.md, references/intake.md, references/target-and-bar.md; single commit b23cac6)
- https://www.youtube.com/watch?v=-bv2xKQzZio (AI LABS, 2026-11-12; Cook [12:53]-[15:05], 8h default [13:50]; detail in research/videos/-bv2xKQzZio.md)
