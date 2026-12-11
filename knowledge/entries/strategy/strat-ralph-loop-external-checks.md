---
id: strat-ralph-loop-external-checks
type: strategy
title: Ralph loop - rerun a fixed prompt until external checks pass
summary: Feed the same PROMPT.md to Claude in a loop until tests/linters pass; good for mechanical migrations and costly otherwise.
keywords: [ralph loop, repeat execution, autonomous loop, long run, auto repeat, overnight, until tests pass, until done, rerun until green, mechanical migration, prompt.md loop, until lint passes, fix all errors, repetitive migration]
tags:
  activity: [automation, coding]
  object: [codebase]
  technique: [hooks, headless, verification]
status: watch
alternatives: [strat-tdd-failing-tests-first, strat-stop-hook-quality-gate]
related: [strat-rule-plus-throwaway-skill-migration]
superseded_by: none
source_url: https://www.dreamhost.com/blog/ralph-wiggum/
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Geoffrey Huntley's 2025 hack, now an official Claude Code plugin (ralph-wiggum, Stop-hook based) and on the
Thoughtworks Radar (2026-04). The harness, not the model, decides "done".
```bash
for i in $(seq 1 30); do            # MAX_ITERS cap
  claude -p "$(cat PROMPT.md)" --permission-mode acceptEdits
  ./ci.sh && exit 0                  # executable completion check
done; exit 1
```
- Keep PROMPT.md fixed; write progress to a file the next iteration reads; add time + iteration limits.
- Run in a sandbox/disposable VM - long unattended loops usually need broad permissions.

## When to use / not
- Use: refactors, framework/library migrations, lint/type cleanup, conformance to a test suite.
- Not: exploratory or taste-driven work without acceptance tests (loops invent features and thrash).

## Pros / Cons
- Pros: hours of autonomous progress; fresh context each iteration avoids rot.
- Cons: token-hungry (one guide: $50-100+ for 50 iterations on a big repo); vague tests -> chaos; plugin state
  file quirks.

## vs alternatives
- Built-in `/goal <condition>` (2026) keeps a session working until an evaluator says done - try it before a
  hand-rolled loop (see feat-loop-goal).
- strat-stop-hook-quality-gate: single-session version - blocks stopping until tests pass.
- strat-tdd-failing-tests-first: human-in-loop variant; write the tests the loop will chase.

## Notes
- Checks alone are not enough for migrations: in a 212-run benchmark, rules/CI-only runs finished 8/8 but with the
  most shortcuts (16.4/run vs 2.0 with skill + rules; errors turned into crashes or fake success) and every run
  passed its own check. Pair the loop with a transition skill, shortcut-banning rules, protected tests, and the
  public APIs listed in PROMPT.md (strat-rule-plus-throwaway-skill-migration).

## Sources
- https://www.dreamhost.com/blog/ralph-wiggum/ (2026-02-04)
- https://www.thoughtworks.com/es-es/radar/techniques/ralph-loop
- https://venturebeat.com/technology/how-ralph-wiggum-went-from-the-simpsons-to-the-biggest-name-in-ai-right-now
- https://www.youtube.com/watch?v=BLXKd0IUqM8 (AI Engineer, Justin Poehnelt 2026-12-07; slides 19/22/24 [12:17]-[17:30])
