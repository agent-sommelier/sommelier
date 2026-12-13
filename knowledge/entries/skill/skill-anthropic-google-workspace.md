---
id: skill-anthropic-google-workspace
type: skill
title: google-workspace (Anthropic skill for Google Drive/Docs/Sheets/Slides connectors)
summary: "Installed official skill read before the first Google connector call that creates or changes a Doc, Sheet or Slides file in the user's Drive"
keywords: [google, google docs, google sheets, google slides, google drive, edit sheet, edit google doc, create google sheet, google drive file, make google slides, new google doc, save to google drive]
tags:
  activity: [document-processing, writing, data-analysis]
  object: [google-workspace]
  technique: []
status: active
alternatives: [tool-google-workspace-cli]
superseded_by: none
source_url: https://claude.ai
signals: {official: yes}
last_verified: 2026-12-13
---
## What
`anthropic-skills:google-workspace`: guidance for the Google Drive/Docs/Sheets/Slides connectors when a task makes,
edits, formats, copies, renames, moves or trashes a Google file, including a docs.google.com link with a one-line fix.
Needs the Google Drive connector authorized in Claude.

## When to use / not
- Use: the deliverable must live in the user's Google Drive.
- Not: read-only lookups (the connector alone), or scripted/scheduled Workspace jobs (tool-google-workspace-cli).

## vs alternatives
- tool-google-workspace-cli: gwscli/gws CLIs for scripts, cron jobs and Gmail/Calendar; connector+skill is better for
  interactive edits in Claude apps.

## Notes
- Trashing/moving files and sharing changes are user-visible actions; confirm before doing them.
- Per the help center: Claude creates a local file unless you name Google or paste a link; it cannot add
  charts to Google Slides; for Drive it can share, move or trash only files it created.

## Sources
- https://support.claude.com/en/articles/10166901-use-google-workspace-connectors (official help center: live editing of Docs/Sheets/Slides, approvals, limits)
- Session skill listing (Claude desktop, 2026-12-11): description of `anthropic-skills:google-workspace`.
