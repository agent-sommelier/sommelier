---
id: model-claude-previous-gen
type: model
title: "Older still-active Claude models (Fable 5/5.1, Opus 5, Opus 4.6-4.8, Sonnet 5, Sonnet 4.6, Haiku 4.5, Mythos)"
summary: "Still callable but superseded by the 5.5/5.2 lineup; pin only for reproducibility, and plan migration before their retirement dates."
keywords: [older models, previous model, legacy model, model migration, mythos, sonnet 4.6, opus 4.8, pin model version, opus 5, haiku 4.5, fable 5, superseded model, outdated model]
tags:
  activity: [ai-engineering]
  object: [claude-api, claude-code]
  technique: [model-selection]
status: superseded
alternatives: []
related: [model-claude-retired]
superseded_by: [model-claude-opus-5-5, model-claude-sonnet-5-5, model-claude-haiku-5-5, model-claude-fable-5-2]
source_url: https://platform.claude.com/docs/en/about-claude/model-deprecations
models: [claude-fable-5-1, claude-fable-5, claude-opus-5, claude-opus-4-8, claude-opus-4-7, claude-opus-4-6, claude-sonnet-5, claude-sonnet-4-6, claude-haiku-4-5-20251001, claude-mythos-5-2, claude-mythos-5-1, claude-mythos-5]
signals: {official: yes}
last_verified: 2026-12-11
---
## Status (Anthropic platforms, as of 2026-12-11)
| id | price in/out per MTok | retirement not sooner than | use instead |
|---|---|---|---|
| claude-fable-5-1 | $10/$50 | 2027-09-01 | claude-fable-5-2 |
| claude-fable-5 | $10/$50 | 2027-06-09 | claude-fable-5-2 |
| claude-opus-5 | $5/$25 | 2027-07-24 | claude-opus-5-5 |
| claude-opus-4-8 / 4-7 / 4-6 | $5/$25 | 2027-05-28 / 04-16 / 02-05 | claude-opus-5-5 |
| claude-sonnet-5 | $2/$10 | 2027-06-30 | claude-sonnet-5-5 |
| claude-sonnet-4-6 | $3/$15 | 2027-02-17 | claude-sonnet-5-5 |
| claude-haiku-4-5-20251001 | $1/$5, 200K ctx | 2026-10-15 (passed, still active) | claude-haiku-5-5 |
| claude-mythos-5 / 5-1 / 5-2 | limited access | 2027-06 / 2027-09 / 2027-11 | verified orgs only |

## When to use / not
- Default to the current lineup (Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5): newer models are cheaper and stronger
  (e.g. Opus 5.5 is $4/$20 vs Opus 5 $5/$25 and Fable 5.1 $10/$50).
- Keep an older id only for eval reproducibility or a validated production pipeline; schedule migration.
- Opus 4.8 is still where Anthropic routes most cybersecurity tasks from Opus 5.5.

## Notes
- From 4.6 on, dateless ids are pinned snapshots. Extended thinking (`budget_tokens`) deprecated on Opus/Sonnet 4.6
  and rejected on later models; temperature/top_p/top_k removed in API version 2026-10-21.
- Fast mode on Opus 4.7 (removed 2026-07-24) and Opus 4.8 (removed 2026-11-30) is gone.
- Bedrock/Google-managed Vertex set their own lifecycle dates.

## Sources
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/about-claude/models/overview
- https://code.claude.com/docs/en/fast-mode.md
