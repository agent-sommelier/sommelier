---
id: skill-pocock-code-review
type: skill
title: code-review (Matt Pocock)
summary: "Reviews changes since a commit/branch on two axes in parallel subagents: repo coding standards and match to the originating spec."
keywords: [code review, pr review, spec verification, review, review against spec, coding standards, review since commit, matt pocock, review branch changes, check against requirements, style guide check, spec compliance]
tags:
  activity: [code-review]
  object: [codebase, github]
  technique: [subagent]
status: active
alternatives: [skill-superpowers-code-review]
superseded_by: none
source_url: https://github.com/mattpocock/skills/tree/main/skills/engineering/code-review
install: "claude plugin install mattpocock-skills@claude-plugins-official"
signals: {stars: 344276, last_commit: 2026-12-10, installs: 997100, official: no}
last_verified: 2026-12-11
---
## What
"Review since X": Standards reviewer (documented conventions) + Spec reviewer (issue/spec requirements) run in
parallel and are reported side by side.

## vs alternatives
- plugin-pr-review-toolkit: official multi-agent PR review plugin (tests, comments, types, silent failures); prefer for broad PR audits.
- skill-superpowers-code-review: per-task review inside the Superpowers loop; prefer with that pipeline.
- Built-in `/code-review` (correctness bugs, effort levels) needs no install; this skill adds spec conformance.

## Notes
Works best when the repo has documented standards and specs from `/to-spec`.

## Sources
- https://github.com/mattpocock/skills ; https://skills.sh/
