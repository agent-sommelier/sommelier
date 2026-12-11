---
id: src-claude-model-deprecations
type: source
title: Claude models overview and model deprecations pages
summary: "Official lineup (ids, prices, context, retirement dates) and deprecation table; recheck weekly so sessions never use retired model ids."
keywords: [model list, model deprecation, model pricing, model id, retirement schedule, model ids, retirement date, deprecation schedule, models overview, latest claude model, model retired, available models, context window size]
tags:
  activity: [research, ai-engineering]
  object: [claude-api]
  technique: [model-selection, release-tracking]
status: active
alternatives: []
superseded_by: none
source_url: https://platform.claude.com/docs/en/about-claude/model-deprecations
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- Deprecations: https://platform.claude.com/docs/en/about-claude/model-deprecations (status table, deprecation
  history, API parameter deprecations).
- Overview: https://platform.claude.com/docs/en/about-claude/models/overview (latest lineup, prices, ids per platform).
- Per-model pages: `/docs/en/models/<model>/overview`; pricing: `/docs/en/about-claude/pricing`.

## How the weekly job should use it
- Compare the status table with `model-*` entries; move newly deprecated ids into `model-claude-retired`, add new
  models, update prices/defaults. Watch Haiku 4.5 (past its 2026-10-15 "not sooner than" date) and Opus 4.5 (retires 2027-01-22).

## Notes
- Dates apply to Anthropic-operated platforms; Bedrock and Google-managed Vertex set their own.

## Sources
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/about-claude/models/overview
