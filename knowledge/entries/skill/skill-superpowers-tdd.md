---
id: skill-superpowers-tdd
type: skill
title: test-driven-development (obra/superpowers)
summary: "Strict RED-GREEN-REFACTOR enforcement: auto-triggers before implementation code and forbids writing code before a failing test."
keywords: [tdd, test-driven development, red green refactor, write tests first, test first, failing test first, strict tdd, red green, skips tests, unit test workflow, tests before code]
tags:
  activity: [coding, testing]
  object: [codebase]
  technique: [verification]
status: active
alternatives: [skill-testmu-agent-skills]
implements: [strat-tdd-failing-tests-first]
part_of: plugin-superpowers
superseded_by: none
source_url: https://github.com/obra/superpowers/tree/main/skills/test-driven-development
install: "/plugin install superpowers@claude-plugins-official"
signals: {stars: 335899, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
"Use when implementing any feature or bugfix, before writing implementation code". Watch the test fail,
write minimal code, refactor; includes testing anti-patterns reference.

## When to use / not
- Use: you want TDD to be non-negotiable across the session.
- Not: exploratory spikes, UI tweaks where tests add little.

## vs alternatives
- plugin-superpowers: the bundle this skill ships in (15 skills as of 2026-12, auto-triggered).
- skill-pocock-tdd: user-invoked `/tdd`, emphasises good vs bad tests and integration tests; prefer for opt-in TDD.
- skill-addyosmani-agent-skills (test-driven-development): similar guidance inside a broader SDLC set.

## Notes
Superpowers (336k stars) is the most-starred skills framework; ships as one plugin, auto-triggers aggressively.

## Sources
- https://github.com/obra/superpowers
- https://www.mejba.me/blog/superpowers-plugin-claude-code-review (Engr Mejba Ahmed, 2026-04-14, revised 2026-08-14; weekly user of Superpowers 6.3.0, no benchmarks; describes the TDD enforcement and notes it annoys developers who do not test, which matters for team rollout)
