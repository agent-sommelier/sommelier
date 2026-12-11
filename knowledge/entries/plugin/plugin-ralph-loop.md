---
id: plugin-ralph-loop
type: plugin
title: ralph-loop (Anthropic official)
summary: "Official plugin implementing the Ralph Wiggum technique: a Stop hook re-feeds the same prompt so Claude iterates until a completion promise."
keywords: [ralph loop, repeat execution, autonomous run, loop, until done, until tests pass, overnight work, ralph wiggum, completion promise, iterate until done, repeat prompt, keep going, stops too early, work while sleeping, stop hook loop]
tags:
  activity: [coding, automation]
  object: [codebase]
  technique: [hooks, headless]
status: active
alternatives: []
related: [plugin-superpowers]
implements: [strat-ralph-loop-external-checks]
superseded_by: none
source_url: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/ralph-loop
install: "/plugin install ralph-loop@claude-plugins-official"
signals: {stars: 49572, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
`/ralph-loop "<task>" --completion-promise "DONE" --max-iterations N`: a Stop hook blocks exit and feeds the prompt
back; Claude sees its prior file changes each pass and keeps going until it outputs the promise or hits the cap.

## When to use / not
- Use for well-specified, verifiable grind work (make tests pass, migrate N files, fix lint) where progress is checkable.
- Not for vague goals or anything needing human judgment; always set `--max-iterations`.

## Pros / Cons
- + Simple, official; great with a test suite as the oracle.
- - Can burn lots of tokens/quota; risky with broad permissions; runs in-session (not parallel).

## vs alternatives
- plugin-superpowers: structured plan/execute with review checkpoints; prefer when design decisions remain.
- Built-in `/loop` re-runs a prompt on an interval (scheduling), not until-done.

## Sources
- https://github.com/anthropics/claude-plugins-official
