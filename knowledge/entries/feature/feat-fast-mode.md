---
id: feat-fast-mode
type: feature
title: Fast mode
summary: "/fast: up to 2.5x faster output on Opus 5.5 or Fable 5.2 at premium per-token price, billed to usage credits; Opus 4.8 fast mode removed."
keywords: [fast mode, faster responses, speed up, low latency, quick replies, faster output, too slow, respond faster, waiting too long, fast command]
tags:
  activity: [coding, meta]
  object: [claude-code, claude-api]
  technique: [model-selection, effort]
status: active
alternatives: []
superseded_by: none
source_url: https://code.claude.com/docs/en/fast-mode.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
Toggle `/fast` or `"fastMode": true`. Same model, faster output (up to 2.5x). Supported: Opus 5.5 (default fast
model, $8/$40 per MTok), Fable 5.2 ($16/$80), Opus 5 (research preview, $10/$50). Flat across the 1M window.
On subscriptions it bills to usage credits only (not plan limits); Team/Ent need admin enable + credits.

## When to use / not
- Use: interactive, latency-sensitive iteration where your time costs more than tokens (live debugging, demos).
- Not: background/unattended runs, workflows, subagent fan-outs (pay premium for no benefit); cost-constrained work.

## Notes
- Opus 4.7 fast mode removed 2026-07-24; Opus 4.8 fast mode removed 2026-11-30.
- Not on Bedrock, Foundry, Claude Platform on AWS; Google Agent Platform supports Fable 5.2 only.
- Rate-limited: falls back to standard speed with cooldown. `CLAUDE_CODE_DISABLE_FAST_MODE=1`.

## vs alternatives
- feat-effort-levels: lowering effort also speeds responses, without premium pricing.

## Sources
- https://code.claude.com/docs/en/fast-mode.md
- https://www.anthropic.com/claude-opus-5-5
