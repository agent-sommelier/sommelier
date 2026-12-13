---
id: skill-pocock-to-spec
type: skill
title: to-spec / to-tickets (Matt Pocock)
summary: "Turns the current conversation into a spec in your issue tracker, then splits it into tracer-bullet tickets with blocking edges."
keywords: [write spec, prd, split tickets, break into issues, planning document, to-spec, to-tickets, split into tickets, issue tracker, tracer bullet, spec to tickets, conversation to spec, create github issues, backlog from plan]
tags:
  activity: [planning]
  object: [github, codebase]
  technique: [planning-mode]
status: active
alternatives: [skill-superpowers-brainstorming, tool-spec-kit, tool-gsd-core]
implements: [strat-spec-driven-development-files, strat-interview-driven-spec]
superseded_by: none
source_url: https://github.com/mattpocock/skills/tree/main/skills/engineering/to-spec
install: "claude plugin install mattpocock-skills@claude-plugins-official"
signals: {stars: 344276, last_commit: 2026-12-10, installs: 907900, official: no}
last_verified: 2026-12-11
---
## What
`/to-spec` synthesizes what was discussed (no new interview) into a spec published to GitHub/GitLab/local files;
`/to-tickets` breaks it into vertical-slice tickets; `/implement` and `/triage` continue the loop.

## When to use / not
- Use: engineering features after a grill session; teams using an issue tracker.
- Not: business PRDs with market/persona sections (see PM skill sets).

## vs alternatives
- tool-spec-kit: spec-driven toolkit owning the whole process; Pocock skills stay small and composable.
- tool-gsd-core: meta-prompting/spec workflow framework; heavier.
- skill-pm-skills-phuryn: product-manager PRD templates and discovery; prefer for PM-facing docs.
- skill-planning-with-files: local plan/progress files for one long task; prefer without a tracker.

## Sources
- https://github.com/mattpocock/skills
- https://buildtolaunch.substack.com/p/grill-me-skill-better-ai-results (Jenny Ouyang, 2026-08-05; used grill-me on her own projects, then /to-spec turned decisions into 13 tickets; results self-reported, one-question-at-a-time pace can feel slow)
