---
id: mcp-windows
type: mcp
title: Windows-MCP - Windows desktop computer use
summary: "MCP server letting Claude operate Windows apps via UI Automation: launch apps, click, type, read UI trees, PowerShell."
keywords: [windows, desktop automation, computer use, control apps, windows-mcp, windows desktop, control windows apps, windows apps, ui automation, windows pc, automate windows, click windows apps, powershell automation, control my pc]
tags:
  activity: [automation]
  object: [desktop]
  technique: [browser-automation]
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/CursorTouch/Windows-MCP
install: "claude mcp add windows-mcp -- uvx windows-mcp serve"
signals: {stars: 12744, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-13
---
## What
Uses Windows accessibility/UI Automation (not just screenshots) for app control, window management, clipboard,
shell. Relevant on Windows 11 hosts.

## When to use / not
- Use for native Windows app automation when no API/MCP exists for the app.
- Prefer the Claude desktop app's built-in computer use (tiered app permissions) when available; use dedicated MCPs/browser tools first.

## Pros / Cons
- + Fast (UI tree, not vision-only), no extra model.
- - Full desktop control with no per-app tiering = high risk; can click anything incl. sensitive apps.
- - Before 0.7.5 the HTTP transports had no authentication and exposed the PowerShell tool (CVE-2026-48989); stdio, the default, was not affected.

## Notes
- Peekaboo (openclaw/Peekaboo) is the macOS counterpart.

## Sources
- https://github.com/CursorTouch/Windows-MCP
- https://advisories.gitlab.com/pypi/windows-mcp/GHSA-vrxg-gm77-7q5g/ (GitLab Advisory Database, 2026-05-21, updated 2026-07-09; versions before 0.7.5 on SSE/HTTP ran commands without authentication, fixed in 0.7.5)
