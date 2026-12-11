---
id: tool-google-workspace-cli
type: tool
title: "Google Workspace CLI: official gwscli and community gws"
summary: "Agent CLIs for Gmail, Drive, Docs, Sheets, Slides, Calendar via Google login; official gwscli has admin approvals, gws covers any API."
keywords: [google, sheets, google sheets, google workspace, google drive, gmail, google calendar, gws, gwscli, workspace cli, google api, gmail cli, drive command line, google login cli, calendar cli]
tags:
  activity: [automation, data-analysis, document-processing]
  object: [google-workspace, spreadsheet]
  technique: [cli, skill]
status: active
alternatives: []
implements: [strat-email-triage-draft-replies]
superseded_by: none
source_url: https://developers.google.com/workspace/guides/workspace-cli
install: "gwscli skills install --dir ~/.claude/skills (after installing the gwscli binary); community: npm install -g @googleworkspace/cli"
signals: {stars: 32718, last_commit: 2026-12-05, official: yes}
last_verified: 2026-12-11
---
## What
- `gwscli` (Google, official): terminal client for agents (Claude Code, Codex, Antigravity) over Calendar, Chat, Docs,
  Drive, Gmail, People, Sheets, Slides, Tasks. OAuth desktop client marked "for an AI-powered agent"; least-privilege
  `gwscli auth login --bundle=readonly`; sensitive actions prompt Allow once / Always / Don't allow, and Workspace admins
  set rules in Admin console (Agents > Agent access management). Ships agent skills. Telemetry on by default.
- `gws` (googleworkspace/cli, community, Apache-2.0, 32.7k stars): builds commands at runtime from Google's Discovery
  Service, so it covers any Workspace API; JSON output; 40+ skills (`npx skills add https://github.com/googleworkspace/cli`).
  Its README now points to gwscli and has a migration table.
- Typical use: an agent appends one tracker row per post/run to a Sheet, reads Drive files, drafts Gmail.

## When to use / not
- Use: Workspace data in scripts/skills without an MCP; scheduled jobs that log to Sheets.
- Prefer gwscli for Google support and admin-controlled approvals; gws only for APIs gwscli lacks or service-account keys.
- Not: one-off edits inside an open Doc/Sheet (feat-claude-in-office-apps).
- Interactive edits from Claude apps: the installed google-workspace skill + Google Drive connector (skill-anthropic-google-workspace).

## vs alternatives
- mcp-google-workspace-connectors: official claude.ai Gmail/Calendar/Drive, no setup; not for headless jobs.
- skill-anthropic-google-workspace / feat-claude-in-office-apps: in-app Doc/Sheet editing, not scripting.

## Notes
- Sign-in and Cloud project setup are yours to run; keep scopes minimal. Requests count toward Workspace API quotas.
- Sending mail or Chat messages is a public action - keep the confirmation prompts on.

## Sources
- https://developers.google.com/workspace/guides/workspace-cli ; https://github.com/googleworkspace/cli (README, 2026-12-11)
- https://www.youtube.com/watch?v=9gZXj1dqp40 (Nate Herk, 2026-11-27; tracker sheet via gws [10:50]-[11:00])
