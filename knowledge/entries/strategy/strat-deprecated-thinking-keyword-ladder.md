---
id: strat-deprecated-thinking-keyword-ladder
type: strategy
title: Outdated - think / think hard / think harder / ultrathink budget ladder
summary: "2025 magic-word thinking-budget ladder is gone; use /effort levels. ultrathink = deeper reasoning for one turn (xhigh on some surfaces)."
keywords: [ultrathink, thinking keywords, think hard, reasoning effort, effort, outdated, deprecated, thinking budget, magic words, think harder keyword, ultrathink still work, say think harder, think harder, deeper thinking, thinking mode]
tags:
  activity: [meta]
  object: [claude-code]
  technique: [prompting, effort, model-selection]
status: deprecated
alternatives: []
related: [strat-spec-prompt-priorities-done-condition]
superseded_by: feat-effort-levels
source_url: https://claude.com/changelog/claude-code-ultrathink
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What (old practice)
Sprinkle "think" < "think hard" < "think harder" < "ultrathink" in prompts to allocate 4k-32k thinking tokens.

## Why outdated
- Thinking became on by default and the keyword ladder was removed (early 2026); fixed `budget_tokens` is
  deprecated/unsupported on current models.
- Reasoning depth is set with effort levels: `/effort` (low ... xhigh/max), `--effort`, settings.
- `ultrathink` was restored (changelog 2026-10-26) with a new meaning: an in-context request for deeper reasoning on
  *this turn* without changing session effort. It raises the turn to xhigh only in the terminal (>= 2.1.311, rainbow
  word), VS Code chat and the desktop Code tab local session (>= 2.1.316); not on Bedrock/Agent Platform/gateways
  (model-config.md, Dec 2026). The other words ("think hard", "be thorough") are plain text inside the effort budget.
- "Keep going / loop until done / don't be lazy" is the same mistake: it causes over-work. Say `continue` if a run
  stops short; for unattended runs use `/goal` or a `Stop` hook (best-practices "What you can stop doing").
- Community practice from the Fable 5.2 showcase: with a precise spec, low/medium effort is often enough.

## Replaced by
- `/effort` for the session; `ultrathink` for a one-turn bump; better specs
  (strat-spec-prompt-priorities-done-condition).

## Sources
- https://claude.com/changelog/claude-code-ultrathink
- https://dev.to/af2905g/most-claude-code-thinking-keywords-no-longer-work-in-the-nov-2025-build-lki
- https://awesomeagents.ai/news/claude-code-ultrathink-returns-medium-effort-default/
- https://code.claude.com/docs/en/model-config.md (ultrathink surfaces)
- https://www.youtube.com/watch?v=GWydKZ8udfo (Office Worker AI Playbook 2026-11-28; think hard/loop-until-done as outdated [03:49]-[05:30])
