---
id: skill-anthropic-frontend-design
type: skill
title: frontend-design (Anthropic official)
summary: "Official short skill pushing distinctive, non-generic UI: commit to an aesthetic direction, typography, motion, avoid AI-slop defaults."
keywords: [frontend design, web design, ui design, landing page, website design, distinctive ui, beautiful website, typography, make it prettier, not generic, stylish ui, unique look]
tags:
  activity: [design, frontend]
  object: [web-ui]
  technique: [prompting]
status: active
alternatives: [skill-impeccable, skill-taste-skill, skill-hallmark, skill-unslop, skill-ui-ux-pro-max]
part_of: plugin-frontend-design
related: [strat-ai-ui-tells-checklist]
superseded_by: none
source_url: https://github.com/anthropics/skills/tree/main/skills/frontend-design
install: "/plugin install example-skills@anthropic-agent-skills"
signals: {stars: 206664, last_commit: 2026-12-04, installs: 1200000, official: yes}
last_verified: 2026-12-11
---
## What
A single SKILL.md of design principles (bold aesthetic choice, font pairing, color commitment, spatial
composition, motion). Ships inside the official `frontend-design` plugin (plugin-frontend-design, installed as
`frontend-design:frontend-design`) and in anthropics/skills; install one packaging, not both. Comparisons live here.

## When to use / not
- Use: one-off pages, artifacts, prototypes where you want better-than-default taste cheaply.
- Not: maintaining an existing design system (no audit/critique workflow).

## vs alternatives
- skill-impeccable: full design workflow with critique/audit/polish and detector; prefer for production UI.
- skill-taste-skill: art direction with reference imagery; prefer for brand-heavy landing pages.
- skill-ui-ux-pro-max: data-driven style/palette lookup; prefer when you need concrete tokens fast.
- skill-hallmark: theme-first, real photos; 0 AI tells in the A/B at 4.6x cost.
- skill-unslop: retrofits an existing AI-looking UI instead of generating a new one.

## Notes
No scripts; very low token cost; safest option.

## Measured (A/B, median of 3, Opus 5.5)
Cafe homepage on strat-ai-ui-tells-checklist: plain Claude 4 tells -> frontend-design 2 (emoji and low-contrast text
gone; still identical repeated cards and 0 real photos). Sets fonts/colours first so the hero has personality.
2.1x time, 2.6x cost - cheapest of the three web skills tested; good for a fast first draft.

## Sources
- https://github.com/anthropics/skills ; https://skills.sh/
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; 13-skill with/without A/B; [11:09]-[12:00], [12:41]-[12:56])
