---
id: src-claude-code-changelog
type: source
title: Claude Code CHANGELOG (GitHub) and docs changelog
summary: "Authoritative per-version list of Claude Code features, renames and removals (v2.1.341 as of 2026-12-11); check weekly."
keywords: [changelog, release notes, updates, new features, claude code version, whats new, new version, recent changes, latest update, what changed, feature removed, renamed command]
tags:
  activity: [research, meta]
  object: [claude-code]
  technique: [release-tracking]
status: active
alternatives: [src-claude-code-docs-index, src-claude-youtube-official]
superseded_by: none
source_url: https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
signals: {official: yes}
last_verified: 2026-12-18
---
## What
- Raw file: https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md (newest first; ~1.6 MB, so
  read only the top ~100 KB). Docs mirror: https://code.claude.com/docs/en/changelog.md.
- Versions ship several times a week (2.1.345 -> 2.1.353 between 2026-12-10 and 2026-12-18, per npm dates).

## How the weekly job should use it
- Read entries newer than the last checked version; note new commands, settings, renames ("routines" -> "cloud
  scheduled tasks"), removals ("Removed:"), and model additions; update matching `feat-*` entries' facts/version notes.
- Watch for features moving research preview -> GA (status watch -> active) and removals (-> deprecated).

## Notes
- Last read: v2.1.358 (2026-12-26 run; 2.1.354 = Opus 5.6 / Sonnet 5.6 defaults, connector file transfer). In-app: `/changelog`
  (renamed from `/release-notes` in 2.1.345).

## Sources
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
