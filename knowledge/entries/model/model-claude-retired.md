---
id: model-claude-retired
type: model
title: "Deprecated and retired Claude models (do not use these ids)"
summary: "Opus 4.5 retires 2027-01-22; Sonnet 4.5, Opus 4.1, Opus 4, Sonnet 4, all Claude 3.x/2/1 ids already retired (404); use listed replacements."
keywords: [retired model, deprecated model, old model id, 404 error, model not found, replace model id, opus 4.5, sonnet 4.5, claude-3, returns 404, claude 3 opus, model shutdown, model stopped working, retirement date, upgrade old model]
tags:
  activity: [ai-engineering]
  object: [claude-api, claude-code]
  technique: [model-selection]
status: deprecated
alternatives: []
related: [src-claude-model-deprecations]
superseded_by: [model-claude-opus-5-5, model-claude-sonnet-5-5, model-claude-haiku-5-5]
source_url: https://platform.claude.com/docs/en/about-claude/model-deprecations
models: [claude-opus-4-5-20251101, claude-sonnet-4-5-20250929, claude-opus-4-1-20250805, claude-opus-4-20250514, claude-sonnet-4-20250514, claude-3-7-sonnet-20250219, claude-3-5-haiku-20241022, claude-3-haiku-20240307, claude-3-5-sonnet-20241022, claude-3-opus-20240229, claude-mythos-preview]
signals: {official: yes}
last_verified: 2026-12-11
---
## Deprecated (still works until retirement)
| id | deprecated | retires | replacement |
|---|---|---|---|
| claude-opus-4-5-20251101 (and `claude-opus-4-5`) | 2026-11-23 | 2027-01-22 | claude-opus-5-5 |
| claude-mythos-preview | 2026-06-09 | TBA | claude-mythos-5-2 / claude-fable-5-2 |

## Retired on Anthropic platforms (requests return 404 not_found_error)
| id | retired | replacement |
|---|---|---|
| claude-sonnet-4-5-20250929 (`claude-sonnet-4-5`) | 2026-11-30 (Bedrock runtime still serves) | claude-sonnet-5-5 |
| claude-opus-4-1-20250805 | 2026-08-05 (Vertex 2026-09-14; Bedrock retires 2027-01-08) | claude-opus-4-8 -> prefer claude-opus-5-5 |
| claude-opus-4-20250514, claude-sonnet-4-20250514 | 2026-06-15 | claude-opus-5-5 / claude-sonnet-5-5 |
| claude-3-haiku-20240307 | 2026-04-20 | claude-haiku-5-5 |
| claude-3-5-haiku-20241022, claude-3-7-sonnet-20250219 | 2026-02-19 | claude-haiku-5-5 / claude-sonnet-5-5 |
| claude-3-opus-20240229 | 2026-01-05 | claude-opus-5-5 |
| claude-3-5-sonnet-* | 2025-10-28 | claude-sonnet-5-5 |
| claude-2.x, claude-3-sonnet, claude-1.x, claude-instant | 2024-2025 | current lineup |

## When to use / not
- Never write these ids into new code, skills, agents or settings. Replace on sight in old scripts/SDK samples.
- Some Bedrock/Google-managed endpoints keep serving retired models on their own schedules - still migrate.

## Notes
- Anthropic gives >=60 days notice; audit usage via Console Usage > Export CSV.
- Migration guides: platform.claude.com model migration guides (e.g. Opus 5.5 guide "Migrating from Opus 4.5").

## Sources
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (2.1.353: Opus 4.1 on Bedrock and Vertex)
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/about-claude/models/overview
