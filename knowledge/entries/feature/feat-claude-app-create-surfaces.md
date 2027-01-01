---
id: feat-claude-app-create-surfaces
type: feature
title: "claude.ai create surfaces: Docs, Slides, Design, Sheets, Whiteboards, Claude Data"
summary: "claude.ai makes Docs, Slides, Designs (Oct 8 2026), Sheets/Whiteboards (all plans Dec 17), Claude Data (Nov 10); viewer/commenter/editor."
keywords: [claude docs, claude slides, claude design, claude sheets, whiteboard, claude data, dashboard, sharing permissions, claude.ai slides, collaborative sheet, editor permissions, spreadsheet in claude, online whiteboard, share for comments]
tags:
  activity: [writing, presentation, design, data-analysis]
  object: [claude-app, slides, spreadsheet, diagram]
  technique: [artifact]
status: active
stage: ga
alternatives: [skill-anthropic-pptx, skill-anthropic-xlsx, feat-claude-in-office-apps, skill-anthropic-docs, mcp-canva, skill-anthropic-theme-brand, skill-open-design]
related: [strat-claude-app-context-layers, strat-claude-surface-by-delegation-level, strat-sns-card-news-pipeline, strat-data-analysis-compute-verify]
superseded_by: none
source_url: https://claude.com/changelog/docs-slides-design-out-of-beta
signals: {official: yes}
last_verified: 2027-01-02
---
## What
- Docs, Slides, Design: paid beta from Sep 16 2026; out of beta on every plan incl. Free since Oct 8 2026.
- Sheets and Whiteboards: beta on paid plans Nov 10 2026; generally available on all plans incl. Free since Dec 17 2026.
  Claude Data (GA, formerly Claude Dashboards, Nov 10 2026) needs a data connector. On Enterprise, Docs/Slides/Design are on by default from Oct 15.
- Collaboration: in Docs select text, comment and @mention Claude to have it edit; "Edit with Claude" on a
  highlighted passage edits only that spot. Share by link with Viewer / Commenter / Editor roles.
- Claude Design moved into Claude (Dec 1 2026) as an artifact type on every plan; standalone claude.ai/design closes
  Dec 14 2026 (move projects or download ZIP; chats/comments don't carry over).
- Design System (Nov 2026 walkthrough): Design > Design system, drop a brand guide (logo, colours, fonts), ask "make a
  design system" -> Overview, Colors, Typography, Spacing, Radius, Shadows, Components, Assets + copy-tone do/don't;
  then pick it when creating a design so every variant carries the brand (e.g. 3 Instagram 4:5 variants, text
  editable on canvas, per-variant download). See strat-claude-app-context-layers.
- Editing paths: Docs - chat box in the editor changes only the part asked; Slides - comment tool, click a spot and
  type the change; Share > Export for formats; the Artifacts sidebar keeps every output. Data: Artifacts > Data, drop
  an xlsx, choose Dashboard -> KPI tiles, monthly trend, breakdowns and next-month to-dos.

## When to use / not
- Use: deliverables meant to be read, edited and shared in the browser (decks, docs, sheets, boards, dashboards).
- Not: files that must live in a repo or Office format pipeline - use Claude Code + docx/pptx/xlsx skills.

## vs alternatives
- feat-artifacts: Claude Code's path to publish pages into the same claude.ai artifact space.
- skill-anthropic-pptx / skill-anthropic-xlsx: local Office files instead of claude.ai pages.

## Sources
- https://claude.com/changelog/docs-slides-design-out-of-beta
- https://claude.com/resources/articles/sheets-whiteboards-data
- https://support.claude.com/en/articles/9547008-share-artifacts
- https://claude.com/changelog/claude-design-has-moved-into-claude
- https://youtu.be/FXmf7Du3564 (Honjaps, 2026-11-20; map zone 2 [02:12]-[03:06])
- https://www.youtube.com/watch?v=EuOg5f_Egns (Claude monthly 2026-11-23; Whiteboards/Sheets [01:58]-[02:27], Claude Data GA [02:27]-[02:42])
- https://www.youtube.com/watch?v=Z2alL7ve3bg (Greenkokki AI, 2026-11-14; Docs/Slides/Data [06:43]-[12:20], Design System [17:35]-[19:06])
