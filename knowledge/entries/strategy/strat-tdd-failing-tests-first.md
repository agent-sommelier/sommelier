---
id: strat-tdd-failing-tests-first
type: strategy
title: TDD with Claude - commit failing tests before any implementation
summary: "Have Claude write tests from the spec, confirm they fail, commit them, then implement until green without touching the tests."
keywords: [tdd, test-driven, failing tests, tests first, verification, failing tests first, commit tests first, tests from spec, tests before implementation, red tests, test driven development, stop editing tests, tests then code]
tags:
  activity: [testing, coding]
  object: [codebase]
  technique: [verification, prompting]
status: active
alternatives: []
related: [strat-verification-feedback-loop-browser]
superseded_by: none
source_url: https://github.com/ykdojo/claude-code-tips
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
1. "Write tests for <behaviour> from SPEC.md. Do not implement. Run them and show they fail for the right reason."
2. Review the tests (this is where your judgment goes), then commit them.
3. "Implement until all tests pass. Do not modify the tests." (commit makes test tampering visible in `git diff`).
4. Optionally enforce with a Stop hook that runs the suite (strat-stop-hook-quality-gate).
- Superpowers' TDD skill and Every's workflow automate red-green-refactor; ykdojo tip 34; TESTING.md documenting
  how Claude tests (tip 48) helps future sessions.

## When to use / not
- Use: well-specified logic, bug fixes (write the reproducing test first), refactors.
- Not: visual/UX work (use screenshot or critic loops), throwaway prototypes.

## Pros / Cons
- Pros: objective done-condition; prevents "it works" hallucinations; tests outlive the session.
- Cons: Claude may write tests that mirror its intended implementation - review them; slower start.

## vs alternatives
- strat-ralph-loop-external-checks: same "external check decides done" idea, run unattended in a loop.

## Sources
- https://github.com/ykdojo/claude-code-tips (tips 34, 48)
- https://dev.to/truongpx396/spec-kit-vs-superpowers-a-comprehensive-comparison-practical-guide-to-combining-both-52jj
