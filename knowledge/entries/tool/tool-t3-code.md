---
id: tool-t3-code
type: tool
title: T3 Code (pingdotgg) - one thread UI for Claude Code, Codex and more
summary: "Free MIT app: Claude Code, Codex, Antigravity+ in one thread UI; switch model mid-thread, cross-provider subagents, per-provider usage."
keywords: [t3 code, codex, gemini, remaining usage, multi-model, multi-agent ui, one thread, switch model mid-thread, multi-provider, switch providers, single ui, claude code and codex, one chat for all, compare coding agents]
tags:
  activity: [coding, meta]
  object: [claude-code, usage-cost]
  technique: [subagent, model-selection]
status: watch
alternatives: []
superseded_by: none
source_url: https://github.com/pingdotgg/t3code
install: "download from https://t3.codes"
signals: {stars: 96069, last_commit: 2026-12-11, license: MIT, official: no}
last_verified: 2026-12-11
---
## What
Repo description: "The best way to control Claude Code, Codex and more from any computer or phone." Seen in use
(Dec 2026, Windows): threads where you switch provider/model inside the thread, `@` to reference other threads
(hand prompts between models without copy-paste), `$` skills and `/` commands, subagents of any provider side by side,
one panel with remaining usage per provider, approve/diff/PR/CI in one screen. Agents shown: Claude Code, Codex,
Google Antigravity; it uses your own subscriptions.

## When to use / not
- Use: you pay for 2-3 vendors and delegate between them (strat-multi-vendor-orchestration); want one place to see
  every provider's remaining quota.
- Not: Claude-only work - Claude Code/Desktop already do subagents, worktrees and remote control.

## Pros / Cons
- Pros: MIT, very active, cross-vendor handoff without scripting `codex exec`.
- Cons: third-party app holding all your agent sessions and repos; fast-moving; extra subscriptions cost money.

## vs alternatives
- tool-orca: unit = per-task worktree + integrated review; tool-claude-squad: tmux TUI; Herdr (no entry): terminal
  sessions with state detection/reattach. tool-cc-switch: switches provider configs, does not run agents.

## Sources
- https://github.com/pingdotgg/t3code (checked 2026-12-11)
- https://www.youtube.com/watch?v=DIOWx683NdU (Heodeu AI, 2026-12-08; [02:58]-[04:09], comparison [10:10]-[11:06]; detail in research/videos/DIOWx683NdU.md)
