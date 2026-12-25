---
id: model-claude-haiku-5-5
type: model
title: Claude Haiku 5.5
summary: "Fastest, cheapest current model (Oct 7 2026): classification, extraction, routing, subagents; from $0.10/$0.50 per MTok, 1M context."
keywords: [haiku, cheap model, fast model, classification, extraction, routing, bulk processing, haiku 5.5, cheapest model, fastest model, cheaper subagents, low cost model, high volume, simple tasks model, save money model]
tags:
  activity: [ai-engineering, data-analysis, automation]
  object: [claude-api, claude-code]
  technique: [model-selection, subagent]
status: active
alternatives: [model-claude-sonnet-5-5]
superseded_by: none
source_url: https://platform.claude.com/docs/en/models/haiku-5-5/overview
models: [claude-haiku-5-5]
signals: {official: yes, released: 2026-10-07}
stage: ga
last_verified: 2026-12-26
---
## What
- API id `claude-haiku-5-5`; Claude Code alias `haiku` (v2.1.293+). 1M context, 128K output, cutoff Jun 2026.
- Adaptive thinking with effort; API default effort `medium`.
- Tiered price: prompts <=100K tokens $0.10 in / $0.50 out; >100K tokens $0.50 / $2.50. Cache read $0.01 (<=100K).
- Newer tokenizer: same text ~30% more tokens than Haiku 4.5.

## When to use / not
- Use: high-volume, latency-sensitive tasks (classify, extract, route, summarize), cheap subagents (search, triage),
  `/goal` evaluator and other helper calls.
- Not: complex multi-file engineering or nuanced judgment (Sonnet/Opus).

## Notes
- Keep prompts under 100K tokens to stay in the cheap tier. Thinking blocks only valid in the producing account.
- Successor to Haiku 4.5 (still active). Retirement not sooner than 2027-10-07.

## vs alternatives
- model-claude-sonnet-5-6: smarter, ~20x input price (Sonnet 5.5 is legacy since 2026-12-21).

## Sources
- https://platform.claude.com/docs/en/models/haiku-5-5/overview
