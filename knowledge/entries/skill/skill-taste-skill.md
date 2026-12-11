---
id: skill-taste-skill
type: skill
title: Taste Skill (Leonxlnx) anti-slop art direction
summary: "Gives coding agents taste: art direction, reference images and a browser screenshot loop to escape generic AI-looking frontends."
keywords: [design taste, art direction, frontend, landing page, anti-slop, taste skill, reference images, generic frontend, premium look, visual iteration, looks generic, ugly website, stylish site, design references]
tags:
  activity: [design, frontend]
  object: [web-ui]
  technique: [verification, browser-automation]
status: active
alternatives: [skill-unslop, skill-ui-ux-pro-max]
superseded_by: none
source_url: https://github.com/Leonxlnx/taste-skill
install: "npx skills add https://github.com/Leonxlnx/taste-skill --skill design-taste-frontend"
signals: {stars: 127918, last_commit: 2026-12-04, installs: 888200, official: no}
last_verified: 2026-12-11
---
## What
`design-taste-frontend` skill: picks an art direction, sources reference photos (bundled Wikimedia set),
renders and screenshots with headless Chrome to self-check.

## When to use / not
- Use: marketing sites, hero sections, visual identity where "looks AI-generated" is the risk.
- Not: dense app UI / dashboards (impeccable's Operate mode or design-system work fits better).

## vs alternatives
- skill-impeccable: broader verbs (audit, polish, harden) and design-system docs; prefer for whole products.
- skill-anthropic-frontend-design: text-only guidance, cheapest; prefer for quick artifacts.
- skill-hallmark: same 0-tell result in the A/B, cheaper (2x / 4.6x); pick 1 of 3 themes first.
- skill-unslop: for retrofitting an existing AI-looking UI rather than generating a new one.

## Notes
Needs Node 22+ and Chrome/Edge; scripts run locally, no API keys. Optional ffmpeg.
Author Leon Lin (@LexnLin) later published his workflow and a follow-up loop skill, skill-cook: taste-skill is
one-pass art direction + self-check; Cook iterates for hours against references with fresh critics. Pick taste-skill
for a normal page, Cook only when you accept hours of runtime.

## Measured (A/B, 1 run, Opus 5.5)
Cafe homepage: AI tells 4 -> 0; real photos from the first screen (6 sourced, photo-credits page); bundled checker
inspected the page in a browser 3 times. Slowest and costliest: 3.1x time, 6x cost; final browser check can add
~10 min. Use when you need a finished page with photos.

## Sources
- https://github.com/Leonxlnx/taste-skill ; https://www.shareuhack.com/en/tools/claude-skills-ranking
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; 13-skill with/without A/B; [12:01]-[12:20], [13:07])
- https://www.youtube.com/watch?v=-bv2xKQzZio (AI LABS, 2026-11-12; author + Cook [00:00]-[00:20], [12:53]; detail in research/videos/-bv2xKQzZio.md)
