---
id: skill-unslop
type: skill
title: unslop (heydamir) - retrofit AI-looking UIs
summary: "Retrofits AI-looking UIs: 64 tells, 5-line direction, approval gate, 9 ordered passes (spacing first); keeps features, no invented numbers"
keywords: [unslop, ai look, remove ai look, slop, vibe-coded design, improve ui, dashboard design, ai looking ui, retrofit ui, spacing fixes, less generic, ai tells, looks ai made, ugly dashboard, fix ugly ui]
tags:
  activity: [design, frontend]
  object: [web-ui, mobile-app]
  technique: [plugin, verification]
status: active
alternatives: []
related: [strat-five-line-design-direction]
implements: [strat-ai-ui-tells-checklist]
superseded_by: none
source_url: https://github.com/heydamir/unslop
install: "claude plugin install unslop --marketplace heydamir/unslop   (older CLI: claude plugin marketplace add heydamir/unslop; claude plugin install unslop@heydamir)"
signals: {stars: 28612, last_commit: 2026-12-04, license: CC-BY-4.0, official: no}
last_verified: 2026-12-11
---
## What
Productised version of the author's paid "unslopping" service. `SKILL.md` procedure + references (`signs.md`: 64
tells in 10 categories; tokens, effects, visuals) + `scripts/snapshot.mjs` (save a live site from a URL) and
`story.mjs` (10-s process video). Use: `/unslop this dashboard`, `/unslop the landing hero`, or give a URL.
Steps: render+screenshot -> one-line-per-tell diagnosis -> scope (full / targeted / "already fine, 2-3 tweaks") ->
5-line direction (strat-five-line-design-direction) -> STOP for approval -> 9 passes: spacing, color, icons, copy,
type, layout, details, visuals, motion. Invariants: product name, features, section order, URLs; no invented stats.

## When to use / not
- Use: an existing product that looks AI-made and must keep its function, structure and SEO paths.
- Not: greenfield pages (hallmark / taste-skill / frontend-design); already well-designed screens (may get worse).

## Evidence (practitioner, no controlled baseline)
Applied to 3 live Korean products: big change on one (saju app), solid on a 21-page CBT site in one pass, almost
none on a JLPT app (contrast to 5.17:1, 4px grid). Downsides: Hangul font weights thinned, mood weakened.

## vs alternatives
- skill-impeccable: broad design toolkit (audit/quieter/polish overlap unslop); prefer if the project uses DESIGN.md.
- skill-hallmark / skill-taste-skill: generate new pages; not built to diagnose and minimally fix existing UI.
- No head-to-head test vs impeccable yet - A/B on one screen first (strat-ab-test-skill-before-adoption).

## Notes
URL mode needs Playwright. Re-check Korean font weights after applying. Keep originals and approve via a
before/after page; never auto-apply and deploy.

## Sources
- https://github.com/heydamir/unslop (README install, opened 2026-12-11)
- https://youtu.be/6rgRkP3kqXk (To The J (TTJ), 2026-11-11; structure [02:03], install [04:40], cases [06:03]-[10:18], caveats [11:10])
