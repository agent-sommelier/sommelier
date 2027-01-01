---
id: skill-ponytail
type: skill
title: Ponytail - minimal-code ("laziest senior dev") skill
summary: "Makes Claude reuse what exists before writing code (7-rung ladder); A/B: same 20/20 hidden tests, 116 -> 52 changed lines, less time/cost"
keywords: [ponytail, reduce code, minimal code, concise code, overengineering, minimal implementation, less code, reuse existing code, smaller diff, too much code, small changes, keep it simple, bloated code, simplest solution, avoid rewriting]
tags:
  activity: [coding, code-review]
  object: [codebase]
  technique: [plugin, prompting]
status: active
alternatives: [strat-karpathy-coding-guidelines]
implements: [strat-writer-reviewer-simplify-pass]
superseded_by: none
source_url: https://github.com/DietrichGebert/ponytail
install: "/plugin marketplace add DietrichGebert/ponytail  then  /plugin install ponytail@ponytail"
signals: {stars: 208426, last_commit: 2026-12-10, license: MIT, official: no}
last_verified: 2026-12-11
---
## What
Before writing code it stops at the first rung that holds: does this need to exist -> already in the codebase ->
standard library -> native platform feature -> installed dependency -> one line -> only then the minimum that works
(+ one small test if it has logic). Reads the touched code first. Also `/ponytail-review` for diffs. Invoke with
`/ponytail` (`/ponytail lite|full|ultra|off`; no argument re-enables at the default level). Always on once installed;
`/ponytail band` hides the cost band above the prompt.

## When to use / not
- Use: Claude's diffs keep bloating (extra libraries, hand-built components, speculative abstractions).
- Not: when you want broad test coverage from the same run (it writes fewer self-tests; ask separately).

## Measured (A/B, median of 3)
Todo app due-date/recurrence feature: hidden tests 20/20 both; changed lines 116 -> 52; less time and cost. It
disclosed a trade-off itself (added `monthDay` instead of baseline's `anchorDay`; strict shape checks could fail).
Vendor README ("Ponytail 5", Claude Code, Opus 5.5, 39 tasks incl. a FastAPI + React repo, 5 runs each): -53% code,
-41% time, -26% cost, -45% tokens; risky logic shipped with a test 98% vs 68% without. Vendor claim - the independent
A/B above supports the direction. Repo v5.3.3 also ships Codex, Cursor, Kiro, OpenCode, Devin, Grok plugins.

## vs alternatives
- skill-caveman: trims prose/output tokens; ponytail trims the code diff. Different problems, can combine.
- strat-writer-reviewer-simplify-pass: after-the-fact simplify; ponytail prevents the bloat up front.
- plugin-superpowers: adds design + TDD process (more lines/tests); opposite direction.

## Notes
Independent numbers are smaller: a video cites an unnamed third-party test at ~-10% cost (vs vendor -26%) and
questions the star growth (unproven). README date-picker demo: library/hand-built calendar 335 lines -> 10 lines
(native date input + existing component). Treat vendor %s as upper bounds; our A/B above is the trusted figure.
Install only from DietrichGebert/ponytail or npm `@dietrichgebert/ponytail` (author warns of fake copies with .exe).
The fake `0xwilliamortiz/ponytail-improved` 4.8.4 marketplace shipped a signed gup.exe that side-loads a malicious
libcurl.dll on Windows (issue #735, closed 2026-10-05); part of the TrojanPony campaign (strat-vet-third-party-skills).

## Sources
- https://github.com/DietrichGebert/ponytail (README, opened 2026-12-11)
- https://github.com/DietrichGebert/ponytail/issues/735
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; [16:10]-[17:22])
- https://www.youtube.com/watch?v=4vMut4ZEUoY (Onkeuteuri, 2026-12-08; README benchmark [03:38]-[04:25])
- https://www.youtube.com/watch?v=XJILzLeuAfg (Eralnam / Boston Builder, 2026-11-25; influencer; toggle + -10% third-party claim [05:52]-[08:30])
- https://www.youtube.com/watch?v=jz9mcLTkeUc (Parker Prompts, 2026-11-17; [12:19]-[12:55])
