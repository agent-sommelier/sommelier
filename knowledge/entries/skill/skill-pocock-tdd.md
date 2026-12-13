---
id: skill-pocock-tdd
type: skill
title: tdd (Matt Pocock)
summary: "Red-green-refactor loop with guidance on what makes good vs bad tests and when to prefer integration tests; small and composable."
keywords: [tdd, test-driven development, write tests, integration test, red green refactor, good tests, test quality, tests first, bad tests, what to test, unit tests]
tags:
  activity: [coding, testing]
  object: [codebase]
  technique: [verification]
status: active
alternatives: [skill-superpowers-tdd]
implements: [strat-tdd-failing-tests-first]
superseded_by: none
source_url: https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd
install: "claude plugin install mattpocock-skills@claude-plugins-official"
signals: {stars: 344276, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
Triggers on "test-first", "red-green-refactor", "integration tests". Keeps feedback loops tight; pairs with
`/implement` and `/diagnosing-bugs` in the same set.

## When to use / not
- Use: you want opt-in TDD (`/tdd`) with guidance on good vs bad tests and vertical slices.
- Not: always-on enforcement (see skill-superpowers-tdd); the maker himself has mixed feelings about TDD with agents.

## vs alternatives
- skill-superpowers-tdd: mandatory, auto-enforced TDD; prefer if the agent keeps skipping tests.
- skill-addyosmani-agent-skills: TDD within a full SDLC pack.

## Sources
- https://github.com/mattpocock/skills
- https://dev.to/yimtheppariyapol/mattpocockskills-review-a-real-engineers-claude-160k-stars-4d3f (yim_rei, Jul 16 (year not shown); critical read of the SKILL.md files, not a run; says it names mistakes such as tests coupled to implementation and stresses vertical slices)
- https://newsletter.pragmaticengineer.com/p/ai-skills-with-matt-pocock (Gergely Orosz, The Pragmatic Engineer, 2026-09-17; interview with the maker: mixed feelings about TDD with agents, wants proof the code works with or without TDD)
