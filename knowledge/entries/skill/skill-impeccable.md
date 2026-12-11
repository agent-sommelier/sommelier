---
id: skill-impeccable
type: skill
title: Impeccable (pbakaus) frontend design vocabulary
summary: "Design-director skill, 20+ sub-commands (shape, critique, audit, polish, bolder, animate) + anti-slop detector hook"
keywords: [design, frontend, improve ui, design review, landing page, design system, impeccable, polish ui, ui critique, ui audit, animate ui, design director, make ui prettier, bolder design, visual hierarchy]
tags:
  activity: [design, frontend]
  object: [web-ui, mobile-app]
  technique: [hooks, verification]
status: active
alternatives: [skill-taste-skill, skill-unslop, skill-ui-ux-pro-max, skill-vercel-web-design-guidelines, skill-open-design]
implements: [strat-ai-ui-tells-checklist]
superseded_by: none
source_url: https://github.com/pbakaus/impeccable
install: "npx impeccable install"
signals: {stars: 124935, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
By Paul Bakaus. One skill with modes (Persuade/Operate/Read/Experience) and verbs: shape, audit, critique,
animate, bolder, quieter, colorize, typeset, layout, harden, polish, document (DESIGN.md), live. Ships a native
launcher binary (`scripts/impeccable`) for context loading, screenshots and the `detect` slop scanner.

## Local status
Installs to `~/.claude/skills/impeccable` (v4.13.2 checked), with helper subagents (impeccable-finish-reviewer,
-motion-reviewer, -documenter...).

## When to use / not
- Use: building or redesigning real UI, design critique/audit, keeping a DESIGN.md system.
- Not: quick throwaway prototypes (heavy reference loading).

## vs alternatives
- skill-anthropic-frontend-design: short official aesthetic guidance, low tokens; prefer for one-off pages.
- skill-taste-skill: art direction + reference images via headless browser; prefer for bold visual identity.
- skill-ui-ux-pro-max: searchable style/palette/font database; prefer for picking a style across many stacks.
- skill-vercel-web-design-guidelines: rule-based UI review; prefer for compliance-style audits.
- skill-unslop: narrow retrofit procedure for an existing vibe-coded screen (diagnosis, 5-line direction, approval
  gate, 9 ordered passes, strict "don't change features/URLs" invariants); lighter. Overlaps audit/quieter/polish.
- skill-hallmark / skill-taste-skill: greenfield page generation with themes and real photos.
- Rule of thumb: new page -> frontend-design (cheap) or hallmark/taste-skill; existing AI-looking UI -> unslop, or
  impeccable audit+polish if the project already uses DESIGN.md. No head-to-head test yet - A/B on one screen.

## Notes
Runs a downloaded binary and an optional design hook on every UI edit: review the installer prompts.
Token-heavy (many reference files); worth it for production UI.

## Sources
- https://github.com/pbakaus/impeccable ; https://impeccable.style/docs/hooks
- https://youtu.be/6rgRkP3kqXk (unslop positioning, 2026-11-11)
