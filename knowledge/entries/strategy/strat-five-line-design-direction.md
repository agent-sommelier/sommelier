---
id: strat-five-line-design-direction
type: strategy
title: Five-line design direction before any UI change
summary: "Write Product, Character, World, Moments, Signature; ban 'clean/modern/minimal'; approve before Claude edits UI (changes force redo)."
keywords: [design direction, design brief, set direction, design prompt, mood, set the mood, design intent, before ui change, ban clean modern, product character, design signature, before redesign, design looks generic, describe the look, style direction]
tags:
  activity: [design, frontend]
  object: [web-ui]
  technique: [prompting, planning-mode]
status: active
alternatives: [strat-reference-image-first-build]
superseded_by: none
source_url: https://youtu.be/6rgRkP3kqXk
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Before touching UI code, Claude writes (and you approve) five lines:
- Product - what it is and for whom.
- Character - its personality in a few concrete words.
- World - the setting/material it borrows from.
- Moments - the 1-2 places where colour and emphasis concentrate.
- Signature - one mark only this product would have.
Template adjectives ("clean", "modern", "minimal") are banned because they fit any template. Stop and wait for
"proceed" or "change direction" before implementation.

## When to use / not
- Use: any redesign or new page prompt, with or without a design skill (unslop bakes it in).
- Not: tiny fixes inside an established design system (follow DESIGN.md instead).

## vs alternatives
- strat-reference-image-first-build: direction from images; combine - images for look, 5 lines for intent.

## Sources
- https://youtu.be/6rgRkP3kqXk (To The J (TTJ), 2026-11-11; [03:41]-[04:06])
