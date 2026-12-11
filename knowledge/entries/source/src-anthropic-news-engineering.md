---
id: src-anthropic-news-engineering
type: source
title: "Anthropic news, engineering blog and claude.dev blog"
summary: "Anthropic launch announcements (models, products) + engineering posts with measured agent/harness advice; check weekly for new strategies"
keywords: [anthropic news, engineering blog, official blog, announcement, new model news, anthropic blog, new model announcement, product launch, latest claude news, new claude features, anthropic research posts]
tags:
  activity: [research, ai-engineering, meta]
  object: [claude-code, claude-api]
  technique: [release-tracking, prompting]
status: active
alternatives: [src-claude-code-changelog, src-claude-youtube-official]
superseded_by: none
source_url: https://www.anthropic.com/engineering
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- https://www.anthropic.com/news - model and product launches (e.g. Opus 5.5 2026-09-22, Fable 5.2 2026-11-09).
- https://www.anthropic.com/engineering - agent/harness/context posts (article links may also appear under `/research/`).
- https://claude.dev/blog - Anthropic developer blog (e.g. "Unhobbling agent harnesses", 2026-12-08).
- https://claude.com/blog - product/feature articles (Claude Code, connectors, Skills).
- Key claude.com/blog posts (redirect to claude.dev/blog): "Lessons from building Claude Code: Prompt caching is
  everything" (Thariq Shihipar, 2026-04-30); "The new rules of context engineering for Claude 5 generation models"
  (Thariq Shihipar, 2026-07-24).

## How the weekly job should use it
- New engineering post with concrete advice -> new or updated `strat-anthropic-*` entry.
- New model/product launch -> update `model-*` / `feat-*` entries; cross-check with changelog and docs.

## Notes
- Official Claude Code "What's new" weekly digest stopped at week 37 (Sep 2026); rely on changelog + llms.txt diff.

## Sources
- https://www.anthropic.com/engineering
- https://www.anthropic.com/claude-opus-5-5
- https://www.anthropic.com/claude-fable-and-mythos-5-2
- https://claude.dev/blog/unhobbling-agent-harnesses/
