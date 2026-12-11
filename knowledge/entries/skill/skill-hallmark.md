---
id: skill-hallmark
type: skill
title: Hallmark (Nutlope) - theme-first anti-slop web design skill
summary: "Anti-AI-slop design: pick 1 of 3 themes, build, sloplint; A/B cafe site: AI tells 4 -> 0, real photos, cheaper than taste-skill (1 run)"
keywords: [homepage design, web design, choose theme, theme, homepage, remove ai look, hallmark, website theme, sloplint, anti-slop website, ai slop website, generic looking, landing page style]
tags:
  activity: [design, frontend]
  object: [web-ui]
  technique: [plugin, verification]
status: active
alternatives: [skill-taste-skill, skill-impeccable, skill-unslop]
superseded_by: none
source_url: https://github.com/Nutlope/hallmark
install: "npx skills add nutlope/hallmark -g --agent claude-code   (or /plugin marketplace add nutlope/hallmark, /plugin install hallmark@hallmark)"
signals: {stars: 69209, last_commit: 2026-11-11, license: MIT, official: no}
last_verified: 2026-12-11
---
## What
Skill with bundled themes and references; asks you to choose 1 of 3 themes before building. `sloplint.mjs`
(`--render` for browser checks) lints any page for slop patterns; `install-hook.mjs` adds an edit-time check to
Claude Code. As plugin it is invoked as `/hallmark:hallmark`.

## When to use / not
- Use: new marketing/landing pages where a finished look with real photos matters, at lower cost than taste-skill.
- Not: retrofitting an existing product UI (skill-unslop) or design-system maintenance (skill-impeccable).

## Measured (A/B, 1 run)
Cafe homepage on the 10-item AI-tell checklist: 4 -> 0 tells, 3 real photos with credits; 2x time, 4.6x cost
(taste-skill: also 0 tells but 3.1x / 6x).

## Notes
Node 18+. Browser checks need `npm i -g puppeteer-core` and Chrome; static checks run without.

## Sources
- https://github.com/Nutlope/hallmark (README install, opened 2026-12-11)
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; [12:20]-[12:35], [13:07])
