# Writing down a choice (sommelier:recommend §3, loaded on demand)

Only on the user's word. All files are under `<personal>`. Copy the frontmatter of an existing entry of the same type (any
file `find` or `show` names); `$S check` validates it.

- Decision, `decisions/dec-<slug>.md`: type `decision`, `applies_when:` one line, `chosen: <id>`, `considered: [ids]`, narrow
  `keywords` (the user's own words, any language) and tags so it matches its situation only, `needs: [1-3 names]` so
  `find --needs` shows it. Body: the choice, the others and why, the date.
- Switching a decision (the user said yes after `overridden N times`): set `chosen`, move the old one into `considered`,
  update the date.
- Rule, `rules/rule-<slug>.md`: `always: yes` only if every session needs it. Those are injected at session start, so keep
  them few.
- Adoption: `$S adopt` writes `choices.yaml` and pins install and source; do not edit that file by hand.
- A note that was used: add what happened under `## Cases`; it helps the next session.
- Notes clean themselves up once a day: what the shared knowledge has now, what was reviewed as wrong and what lay unused for
  90 days moves to an archive that is not searched and is emptied after 90 days (`$S notes restore <id>`). What the user
  confirmed, adopted, wrote or refers to is never moved.
