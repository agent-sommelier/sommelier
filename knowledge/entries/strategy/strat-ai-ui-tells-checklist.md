---
id: strat-ai-ui-tells-checklist
type: strategy
title: Grade generated UI against a fixed "AI tell" checklist
summary: "10 checkable AI-look tells (purple gradient, emoji icons, identical cards, no real photos, fake stats, low contrast...) to grade/fix UI"
keywords: [ai look, ai feel, remove ai look, design checklist, web design review, design review, before and after, ai tell checklist, purple gradient, emoji icons, looks ai generated, grade ui, slop checklist, cheap looking site, generic ai design]
tags:
  activity: [design, frontend, code-review]
  object: [web-ui]
  technique: [verification, prompting]
status: active
alternatives: []
related: [strat-blind-critic-subagent, strat-five-line-design-direction, tool-static-site-hosting]
superseded_by: none
source_url: https://youtu.be/fuNsKrTZTEQ
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
Pass/fail rubric used in a controlled skill A/B (baseline cafe site: 4 tells; frontend-design 2; taste-skill,
hallmark 0): (1) purple gradient, (2) emoji icons, (3) default font, (4) centered hero + 2 buttons, (5) 3-4
identical repeated cards, (6) zero real photos, (7) invented numbers/testimonials, (8) same-template sections
repeated, (9) low-contrast text, (10) horizontal overflow on mobile.
Extra tells from unslop practice: gradient text, glow on every card, emoji per menu item, sparkle "New"/AI badges,
ALL-CAPS English micro-labels, "Welcome back, X!" headlines, trailing periods on headings, inconsistent spacing
(7/13/11 px), small grey low-contrast text, decorative English labels in a Korean UI.
Fix rules: keep chrome (menus, buttons, backgrounds) quiet and put colour on 1-2 content moments; polish in order
spacing -> color -> icons -> copy -> type -> layout -> details -> visuals -> motion.

## When to use / not
- Use: as the grading step of a design skill, a blind critic subagent prompt, or an A/B between design skills.
- Not: as a style guide for brand-heavy sites that intentionally use gradients/emoji.

## Notes
- Verify visually before shipping: keep the original, generate a side-by-side before/after page, approve, then deploy.
- English-tuned design skills thin Hangul weights; re-check Korean font weight/size afterwards.
- Overlaps impeccable's `detect`, hallmark's `sloplint` and unslop's 64-item `signs.md` (automated versions).
- Prevent tells #4/#5 in the brief: "one big, bold headline, one short line of text and a clear button, with no
  small labels, badges or extra notes"; one goal per page; a "we don't need X" scope line.
- Before publishing ask for a "replace before publish" list (invented reviews, numbers, contacts, licence numbers -
  fake reviews carry legal risk).
- More bans (Cook's default list, skill-cook): eyebrow labels, all-caps monospace, beige, 01/02/03 counters, glowing
  orbs, decorative particles, em dashes. A ban only stops what you name - the model moves to the next default look,
  so prefer a detector/skill-held list over a ban list that grows in every prompt.
- Cluster rule + swap test (AI Labs' paywalled detector): flag a page only when many tells co-occur (one fade can be
  intended); then hide the logo and rename the domain noun - if the UI could equally be a habit tracker, CRM or to-do
  app, it fails, because nothing on screen comes from the actual job.
- Mobile QA pass: check 320/375/430 px; hero fits the first screen; tap targets >= 44 px; hover effects only on
  pointer devices; darker overlay for text on photos; smaller images for phones; no-JS menu fallback.

## Sources
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; checklist [11:27], results [12:41]-[13:07])
- https://youtu.be/6rgRkP3kqXk (To The J (TTJ), 2026-11-11; tells [02:20]-[04:25], Korean weights [08:02], before/after [11:10])
- https://www.youtube.com/watch?v=dSBMdZtIsnk (Metics Media, 2026-11-20; brief [06:00]-[09:31], placeholders [10:27], mobile [22:51]-[23:04])
- https://www.youtube.com/watch?v=-bv2xKQzZio (AI LABS, 2026-11-12; bans [08:42]-[09:18], detector/swap test [09:18]-[10:02])
