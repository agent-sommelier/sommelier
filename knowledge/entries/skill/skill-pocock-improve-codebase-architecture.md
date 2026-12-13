---
id: skill-pocock-improve-codebase-architecture
type: skill
title: improve-codebase-architecture / codebase-design (Matt Pocock)
summary: "Scans a codebase for deep-module opportunities, renders an HTML report, then grills you through the chosen refactor."
keywords: [improve architecture, refactoring, module design, code structure, monolith, microservices, deep modules, refactor architecture, module boundaries, codebase design, messy codebase, spaghetti code, hard to maintain, untangle codebase]
tags:
  activity: [architecture, coding]
  object: [codebase]
  technique: []
status: watch
alternatives: []
superseded_by: none
source_url: https://github.com/mattpocock/skills/tree/main/skills/engineering/improve-codebase-architecture
install: "claude plugin install mattpocock-skills@claude-plugins-official"
signals: {stars: 344276, last_commit: 2026-12-10, installs: 1100000, official: no}
last_verified: 2026-12-11
---
## What
Applies Ousterhout's "deep modules" idea: finds shallow seams, proposes deepening, shows an HTML report.
`codebase-design` (1.1M installs) is the shared vocabulary skill other skills load; `domain-modeling` adds DDD terms.

## When to use / not
- Use: fighting agent-accelerated entropy; before big refactors; making code AI-navigable.
- Not: greenfield system design from requirements (use an ADR/system-design workflow).

## vs alternatives
- skill-addyosmani-agent-skills (api-and-interface-design, documentation-and-adrs): broader SDLC framing; prefer for API contracts and ADR discipline.
- skill-pocock-grill-me (grill-with-docs): records decisions as ADRs during planning.

## Notes
- `watch`: no independent source found (December 2026). A third-party review (dev.to, yim_rei) only praised the sibling skill codebase-design after reading it, without running it.

## Sources
- https://github.com/mattpocock/skills
