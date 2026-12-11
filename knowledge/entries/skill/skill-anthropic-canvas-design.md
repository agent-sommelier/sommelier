---
id: skill-anthropic-canvas-design
type: skill
title: canvas-design (Anthropic official poster/visual skill)
summary: "Official skill: original posters, art and static visuals as PNG/PDF from a written design philosophy; no account or API needed."
keywords: [poster, visual graphics, card news, make an image, graphic, cover image, thumbnail, make a poster, art piece, static visual, canvas-design, visual art, instagram image, design a flyer, banner image]
tags:
  activity: [design]
  object: [image, pdf]
  technique: []
status: active
alternatives: [skill-kami, tool-creative-asset-generators]
implements: [strat-sns-card-news-pipeline]
related: [skill-anthropic-theme-brand]
superseded_by: none
source_url: https://github.com/anthropics/skills/tree/main/skills/canvas-design
install: "/plugin install example-skills@anthropic-agent-skills"
signals: {stars: 206845, last_commit: 2026-12-04, official: yes}
last_verified: 2026-12-11
---
## What
Writes a short design philosophy, then renders a static piece (poster, cover, art) to .png/.pdf with code and bundled
fonts. Instructs original work, never copying an artist's style.

## When to use / not
- Use: one-off posters, covers, event cards, thumbnail backgrounds.
- Not: brand-locked templates many people edit (mcp-canva) or typeset documents (skill-kami).

## vs alternatives
- mcp-canva: edits in Canva with brand kits; needs a paid Canva plan.
- skill-kami: report/slide/PDF typesetting rather than art.
- tool-creative-asset-generators: diffusion image generators for photographic/illustrated assets.

## Notes
- Check Hangul rendering: the bundled fonts may lack Korean glyphs - point it at Pretendard / Noto Sans KR.

## Sources
- https://github.com/anthropics/skills/tree/main/skills/canvas-design (SKILL.md frontmatter, 2026-12-11)
