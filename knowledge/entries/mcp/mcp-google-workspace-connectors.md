---
id: mcp-google-workspace-connectors
type: mcp
title: "Gmail, Google Calendar and Google Drive connectors (official claude.ai)"
summary: "Official claude.ai/Desktop connectors: Gmail search/read/draft (send asks approval), Calendar events and availability, Drive files."
keywords: [gmail, google calendar, email, calendar, mail connector, inbox, google drive, my inbox, my emails, calendar events, my schedule, availability, find free time, check my calendar]
tags:
  activity: [communication, automation]
  object: [google-workspace, claude-app]
  technique: [human-gate]
status: active
alternatives: [tool-google-workspace-cli]
related: [skill-anthropic-google-workspace, skill-anthropic-morning]
implements: [strat-email-triage-draft-replies]
superseded_by: none
source_url: https://support.claude.com/en/articles/10166901-use-google-workspace-connectors
signals: {official: yes}
last_verified: 2026-12-11
---
## What
Anthropic's Google Workspace connectors, enabled under Settings > Connectors in claude.ai / Claude Desktop (all users;
on Team/Enterprise an Owner may have to enable them first). In Claude Code they appear via claude.ai login (feat-mcp-connectors).
- Gmail: search, read threads, labels, attachments (~12 MB), create drafts; send/reply/forward ask for approval
  before each action by default (outside Auto mode).
- Calendar: view, create, update, delete events; find availability; attendees; respond to invites; recurring meetings.
- Drive: search and read files, upload, folders, share/move/trash (changes only files Claude created).

## When to use / not
- Use: inbox triage and reply drafts (strat-email-triage-draft-replies), daily brief (skill-anthropic-morning),
  scheduling. Before creating/changing a Doc/Sheet/Slides file read skill-anthropic-google-workspace.
- Not: bulk/admin automation or headless jobs without claude.ai login -> tool-google-workspace-cli.

## vs alternatives
- tool-google-workspace-cli: CLI with Google login, scriptable in Claude Code/CI, covers more APIs; more setup.

## Notes
- Mail and invites are untrusted input (prompt injection): keep send behind approval and keep secrets out of the same
  session (strat-agent-trust-layers).

## Sources
- https://support.claude.com/en/articles/10166901-use-google-workspace-connectors (checked 2026-12-11)
