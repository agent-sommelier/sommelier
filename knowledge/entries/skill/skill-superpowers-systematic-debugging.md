---
id: skill-superpowers-systematic-debugging
type: skill
title: systematic-debugging (obra/superpowers)
summary: "Four-phase root-cause process (investigate, pattern, hypothesis, fix) that blocks guess-and-patch fixes on any bug or test failure."
keywords: [debugging, fix bug, root cause, fix error, ci failure, ci logs, build failure, bug, failing test, stack trace, guess and patch, still broken, keeps breaking, find the cause, random fixes]
tags:
  activity: [debugging, coding]
  object: [codebase]
  technique: [verification]
status: active
alternatives: []
part_of: plugin-superpowers
superseded_by: none
source_url: https://github.com/obra/superpowers/tree/main/skills/systematic-debugging
install: "/plugin install superpowers@claude-plugins-official"
signals: {stars: 335899, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
"Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes". Includes
root-cause tracing and defense-in-depth references; escalates after 3 failed fixes to question the architecture.

## When to use / not
- Use: any bug or failing test where guess-and-patch has started; CI failures with unclear cause.
- Not: trivial typos or one-line fixes, where the four phases are ceremony.

## vs alternatives
- skill-pocock-diagnosing-bugs: phase-gated loop that also covers performance regressions; prefer outside Superpowers.
- skill-addyosmani-agent-skills (debugging-and-error-recovery): lighter checklist.

## Sources
- https://github.com/obra/superpowers
- https://www.mejba.me/blog/superpowers-plugin-claude-code-review (Engr Mejba Ahmed, 2026-04-14, revised 2026-08-14; weekly user of Superpowers 6.3.0, no benchmarks; says systematic-debugging forces root-cause work and rescued sessions spiralling into guess loops; simple tasks get unnecessary ceremony)
