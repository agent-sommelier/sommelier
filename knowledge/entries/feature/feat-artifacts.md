---
id: feat-artifacts
type: feature
title: Artifacts from Claude Code (shareable claude.ai pages)
summary: "Publish session output as private, shareable static HTML/Markdown pages on claude.ai (reports, dashboards, explainers); /artifacts to list."
keywords: [artifact, share page, share report, publish dashboard, publish webpage, share results, shareable page, share link, publish report, share html, claude.ai link, html page, send to my team, host a page]
tags:
  activity: [writing, data-analysis, presentation]
  object: [claude-code, web-ui, claude-app]
  technique: [artifact]
status: active
alternatives: [feat-claude-app-create-surfaces, skill-humanlayer-show-me]
related: [strat-custom-review-ui-batched-notes, skill-anthropic-docs]
superseded_by: none
source_url: https://code.claude.com/docs/en/artifacts.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
Claude publishes an `.html`/`.md` page as an artifact on claude.ai (private by default; you choose to share). Can call
MCP connectors from the page (v2.1.209+), keep data, and be installed as a desktop app. Reopen with `Ctrl+]`, list with `/artifacts`.
Plans: Pro, Max, Ultra, Team, Enterprise (on by default for Team/Ent; admin can disable). Needs `/login`.

## When to use / not
- Use: reports/analysis meant for other people, visual explainers, small dashboards, decision write-ups to share.
- Not: content that belongs in the repo (docs, code); dynamic apps needing a backend; sensitive data you won't share.

## Notes
- Static only, strict CSP, 16 MiB limit, UTF-8 html/htm/md sources.
- Off by default in `-p`, Agent SDK and GitHub Action. Disable: `"enableArtifact": false` or `CLAUDE_CODE_DISABLE_ARTIFACT=1`.
- Claude Design moved into Claude on Dec 1 2026 as an artifact type on every plan; the standalone claude.ai/design
  site closes Dec 14 2026 (move projects or download a ZIP). After that `/design-sync` can no longer read standalone
  projects but can publish your design system to Claude (Claude Code 2.1.329+); `/design` keeps working.
- claude.ai side of the same space (Docs, Slides, Design free since Oct 8; Sheets/Whiteboards/Data Nov 10):
  feat-claude-app-create-surfaces.

## Sources
- https://code.claude.com/docs/en/artifacts.md
- https://claude.com/changelog/claude-design-has-moved-into-claude ;
  https://support.claude.com/en/articles/17440474-move-from-standalone-claude-design-to-claude
