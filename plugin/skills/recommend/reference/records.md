# Writing down a choice (sommelier:recommend §3, loaded on demand)

Only on the user's word. All files are under `<personal>`; `$S check` validates them.

- Decision, `decisions/dec-<slug>.md`. Narrow `keywords` (the user's own words, any language), so it matches its situation
  only; `needs` so `find --needs` shows it:
```
---
id: dec-<slug>
type: decision
title: <situation> - <choice>
summary: <one line, at most 140 characters>
keywords: [three to ten]
needs: [1-3 names]
tags: {activity: [], object: [], technique: []}
applies_when: <one line>
chosen: <id>
considered: [<ids>]
status: active
last_verified: <today>
---
## What
<the choice, the others and why not, the date>
```
- Switching a decision (the user said yes after `overridden N times`): set `chosen`, move the old one into `considered`,
  update the date.
- Rule, `rules/rule-<slug>.md`: type `rule`, the same without `chosen` and `considered`. `always: yes` only if every session
  needs it: those are injected at session start, so keep them few.
- Adoption: `$S adopt` writes `choices.yaml` and pins install and source; do not edit that file by hand.
- A note that was used: add what happened under `## Cases`; it helps the next session.
- Notes clean themselves up once a day: what the shared knowledge has now, what was reviewed as wrong and what lay unused for
  90 days moves to an archive that is not searched and is emptied after 90 days (`$S notes restore <id>`). What the user
  confirmed, adopted, wrote or refers to is never moved.
