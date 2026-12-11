---
id: src-claude-code-docs-index
type: source
title: Claude Code docs index (llms.txt)
summary: "Machine-readable list of every Claude Code doc page (~223); diff it weekly to spot new features (e.g. mods, workflows, goal, advisor)."
keywords: [official docs, docs index, claude code docs, detect new features, docs reference, llms.txt, official documentation, docs pages, new doc pages, list of docs, feature discovery, where are the docs]
tags:
  activity: [research, meta]
  object: [claude-code]
  technique: [release-tracking]
status: active
alternatives: []
superseded_by: none
source_url: https://code.claude.com/docs/llms.txt
signals: {official: yes}
last_verified: 2026-12-11
---
## What
`https://code.claude.com/docs/llms.txt` lists all English doc pages with `.md` URLs (fetchable as clean markdown),
grouped: Getting started, Cloud, Desktop, Code review (Code Review, PR Steward, Approvals, /ship), Agents & parallel
work, Plugins & Mods, Administration, Configuration, Reference, Agent SDK. Korean index: `/docs/_llms/ko.txt`.

## How the weekly job should use it
- Diff page titles against last week; any new page = candidate new `feat-*` entry or update.
- Re-read pages behind `feat-*` entries whose status is `watch` (agent view, agent teams, advisor) for GA changes.
- Pages are long (50-280 KB); fetch with a targeted question.

## Notes
- 2026-12-11 snapshot had 223 pages incl. new areas: mods, dynamic workflows, `/goal`, advisor, Code Mode,
  channels, Projects, cross-session messaging, self-hosted environments, Claude apps gateway.

## Sources
- https://code.claude.com/docs/llms.txt
