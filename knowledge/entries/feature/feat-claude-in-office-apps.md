---
id: feat-claude-in-office-apps
type: feature
title: Claude inside existing apps (Google Workspace, Word, Adobe/Box, Chrome side panel)
summary: "Claude inside files you have: Google Docs/Sheets/Slides sidebar (beta), Word tracked changes, Adobe/Box in Claude, Chrome side panel."
keywords: [google docs, google sheets, google slides, microsoft word, track changes, adobe, box, existing files, google docs sidebar, claude in word, claude in sheets, chrome side panel, inside my files, edit word document, assistant in docs]
tags:
  activity: [document-processing, writing, data-analysis]
  object: [docx, spreadsheet, slides, browser, claude-app]
  technique: [mcp, human-gate]
status: active
stage: beta
alternatives: [skill-anthropic-docx, tool-google-workspace-cli]
related: [strat-human-gate-irreversible-actions, strat-claude-surface-by-delegation-level, skill-anthropic-google-workspace]
superseded_by: none
source_url: https://claude.com/changelog/claude-for-google-workspace-beta
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- Claude for Google Workspace (public beta Oct 6 2026, paid plans): sidebar in Docs, Sheets, Slides; default mode
  "Ask before edits".
- Claude for Word (GA on Pro, Max, Team, Enterprise): tracked-changes mode puts each edit as a revision you accept
  or reject in Word's review pane.
- Interactive connectors (Nov 10 2026, web + desktop, all plans, rolling out): apps open inside Claude, e.g. Adobe
  (photo retouch, PDF edit/redact) and Box (revisions, version comparison).
- Chrome side panel is Cowork (Aug 12 2026; GA on Ultra, Max, Team, rolling to Pro): start a task in a tab, finish
  it later in the desktop, web or mobile app.

## When to use / not
- Use: the file already exists in that app - edit it in place instead of recreating it in Claude.
- Not: payments, passwords, bank logins, final submit buttons - do those yourself (strat-human-gate-irreversible-actions).

## vs alternatives
- feat-browser-chrome: Claude Code's `--chrome` integration (same extension, coding workflows).
- skill-anthropic-docx: generate/edit .docx locally with scripts.

## Sources
- https://support.claude.com/en/articles/16951679-use-claude-in-google-docs-sheets-and-slides
- https://claude.com/docs/office-agents/word
- https://claude.com/resources/articles/interactive-connectors-full-tool
- https://www.youtube.com/watch?v=EuOg5f_Egns (Claude monthly 2026-11-23; interactive connectors [02:42]-[03:04])
- https://claude.com/changelog/chrome-side-panel-is-cowork
- https://youtu.be/FXmf7Du3564 (Honjaps, 2026-11-20; map zone 3 [03:21]-[04:24])
