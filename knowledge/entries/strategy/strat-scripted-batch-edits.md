---
id: strat-scripted-batch-edits
type: strategy
title: Batch mechanical multi-file edits into one script call
summary: "For renames and mass replacements have Claude write one assert-guarded script + one lint/test command: ~3x fewer tokens than per-file edits."
keywords: [batch edit, bulk change, mass edit, rename, multiple files, script edit, bulk rename, mass replace, rename across files, find and replace, codemod, same change everywhere, change many files, too many edits, replace everywhere]
tags:
  activity: [coding]
  object: [codebase]
  technique: [context-management, prompting]
status: active
alternatives: []
superseded_by: none
source_url: https://youtu.be/AnUH-wLTizU
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Instead of read -> edit -> read -> edit per file (10 turns, ~60k input tokens in the example), ask for one
`python3 <<'PY'` (or sed/codemod) script that edits every call site with assert-guarded replacements, prints the diff,
then runs `lint && typecheck && test` in the same call (2 turns, ~7k tokens). Search with `rg -n` + `head` instead of
reading whole files. Strong models chained 2.2-3.7 commands per call and cut tokens 1.4-3.0x.

## When to use / not
- Use: renames, rebrands, API signature changes, repetitive config edits across many files.
- Not: judgment-heavy edits that differ per file; weaker/cheaper models (gain ~1x).

## Notes
- Edits made through Bash are not tracked by checkpoints / `/rewind` (feat-checkpointing-rewind): commit or stash first.
- Code Mode (feat-code-mode) does the same inside Claude Code with tracked `edit()` calls.

## Sources
- https://youtu.be/AnUH-wLTizU (AI Engineer, talk 2026-11-11; two paths [02:04], bash payoff [10:44]-[13:08])
