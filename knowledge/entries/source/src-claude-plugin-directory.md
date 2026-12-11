---
id: src-claude-plugin-directory
type: source
title: Claude plugin directory (claude-plugins-official + local directory cache)
summary: "Anthropic's plugin directory: ranked listings with Anthropic/partner review flags; best weekly signal for new Claude Code plugins."
keywords: [plugin directory, plugin ranking, new plugins, marketplace, trending plugins, popular plugins, best plugins, plugin catalog, official plugin list, browse plugins]
tags:
  activity: [meta, research]
  object: [claude-code, claude-app]
  technique: [plugin]
status: active
alternatives: []
superseded_by: none
source_url: https://claude.ai/customize/plugins
signals: {stars: 49572, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
- Web: claude.ai/customize/plugins and `/plugin` Discover tab in Claude Code.
- Repo: github.com/anthropics/claude-plugins-official (`.claude-plugin/marketplace.json`, ~316 plugins on 2026-12-10).
- Local cache: `~/.claude/plugins/plugin-directory-cache-v2.json` - 4,161 listings; `entryNames`
  order appears to be popularity rank; `checks.review.by.type` = anthropic (94) / partner (492) / none (3,575).

## How to re-check
- Parse the cache with Python (utf-8): rank, name, review type, repo URL, summary, release version.
- Diff top-150 week over week; new reviewed entries and fast risers -> candidates (`status: watch`).

## Notes
- Unreviewed listings are the majority: treat as noise unless vendor-made or uniquely filling a need.

## Sources
- Local cache fetchedAt 2026-12-10T17:33Z ; https://github.com/anthropics/claude-plugins-official
