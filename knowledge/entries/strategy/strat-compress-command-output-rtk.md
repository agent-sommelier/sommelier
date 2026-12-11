---
id: strat-compress-command-output-rtk
type: strategy
title: Compress noisy shell output before it reaches context (rtk)
summary: A PreToolUse hook rewrites Bash commands through rtk so git/test/build output is condensed; claims 60-90% token savings on command output.
keywords: [save tokens, compress output, rtk, reduce logs, cut costs, noisy output, long logs, trim command output, verbose test output, huge build output, shorter shell output, token heavy commands]
tags:
  activity: [meta]
  object: [claude-code]
  technique: [context-management, hooks]
status: watch
alternatives: []
related: [strat-handoff-doc-fresh-session, strat-cost-reduction-checklist]
superseded_by: none
source_url: https://github.com/rtk-ai/rtk
signals: {evidence: low, stars: 86100, version: v1.2.0, license: Apache-2.0, official: no}
last_verified: 2026-12-11
---
## What
- Install rtk from `rtk-ai/rtk` (beware the unrelated "Rust Type Kit" with the same name), then `rtk init -g`:
  adds a hook that rewrites e.g. `git status` -> `rtk git status`; restart Claude Code.
- `rtk gain` shows savings; `rtk discover` scans history for compressible commands; on failures the raw output is
  saved (tee) so nothing is lost.
- Only Bash goes through it; Read/Grep/Glob are untouched.
- Cheaper DIY version: tell Claude (or a hook) to pipe long commands through `| tail -50`, `--quiet`, `grep -E`.

## When to use / not
- Use: heavy test/build/log output, long agentic loops, usage-limit pressure.
- Not: when you need full logs for debugging; unvetted binaries in security-sensitive environments.

## Pros / Cons
- Pros: recommended by marmelab; large savings claimed on verbose commands.
- Cons: savings figures are self-reported; compressed output can hide the clue you needed; third-party binary
  intercepting every command.
- Signals (Nov 2026): single Rust binary, "60-90% fewer tokens on common dev commands" (vendor), active releases;
  only cleans command output, not files Claude opens. Savings still unmeasured independently - keep `watch`.

## Sources
- https://github.com/rtk-ai/rtk
- https://marmelab.com/blog/2026/04/24/claude-code-tips-i-wish-id-had-from-day-one.html
- https://www.youtube.com/watch?v=jz9mcLTkeUc (Parker Prompts, 2026-11-17; [12:55]-[13:17])
