---
id: feat-mcp-connectors
type: feature
title: MCP servers and claude.ai connectors in Claude Code
summary: "Connect external tools via MCP (claude mcp add, scopes local/project/user) or claude.ai connectors; tool search keeps many tools cheap."
keywords: [mcp, connector, connect external tools, add tools, integration, mcp server, tool audit, choose connectors, add mcp, claude mcp add, mcp scope, tool search, internal tool, connect apps, hook up service]
tags:
  activity: [automation, ai-engineering]
  object: [claude-code, claude-app]
  technique: [mcp, context-management]
status: active
alternatives: [feat-skills]
related: [mcp-google-workspace-connectors, strat-agent-trust-layers, feat-plugins-marketplaces, feat-settings-what-claude-can-change]
superseded_by: none
source_url: https://code.claude.com/docs/en/mcp.md
install: "claude mcp add --transport http <name> <url>"
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- Add: `claude mcp add --transport http <name> <url>`, `claude mcp add --transport stdio <name> -- <cmd>`,
  `claude mcp add-json`, `--scope local|project|user`, `--header`, `--env`. `claude mcp add --web <name> <url>` adds a
  remote server as a claude.ai connector (v2.1.335). SSE transport deprecated.
- Scopes: local (default, `~/.claude.json`, this project only), project (`.mcp.json`, needs approval), user (all
  projects). Precedence local > project > user > plugin > connector.
- Manage: `/mcp` (enable/disable, `all`), `claude mcp list|get|remove|login|logout`, `/mcp reconnect all`.
- claude.ai connectors (Gmail, Drive, Slack...; mcp-google-workspace-connectors) load with claude.ai login. Skills from MCP servers generally available (2.1.353);
  subscribing to events from MCP servers is an opt-in beta on Pro, Max and Ultra (2.1.349).
- File transfer with connectors (GA 2026-12-18, 2.1.354): Claude can send local files to connectors and save files
  they offer (to `connector-downloads` under `~/.claude/projects`); terminal, VS Code, desktop, not `-p`. On Team and
  Enterprise an owner must turn on "File transfers".

## When to use / not
- Use: Claude needs to reach an external system (DB, SaaS, internal API). Prefer an official connector when one exists.
- Not: instructions/procedures (skills); a CLI Claude can already call via Bash (often cheaper).
- Which to add: a "tool-audit day" - work a full day without leaving Claude and log every copy-paste in or tool
  switch; those are the missing connectors. Turn off the ones you don't use (official best-practices wording).

## Notes
- Tool search is on by default, so many servers don't bloat context; still disable unused servers.
- Third-party servers run with your privileges and can be prompt-injection vectors; review before adding.
- Timeouts `MCP_TIMEOUT`, `MCP_TOOL_TIMEOUT`; long calls auto-background after 2 min.
- Org-limited connectors ask before each tool use (v2.1.341).

## vs alternatives
- feat-plugins-marketplaces: ships MCP servers bundled with skills. feat-skills: knowledge, not connectivity.

## Sources
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (2.1.349, 2.1.353, 2.1.354)
- https://claude.com/changelog (2026-12-18 file transfer GA)
- https://www.youtube.com/watch?v=O7DN7V65F4k (Maddy Zhang 2026-12-06; tool-audit day [10:04]-[10:23])
- https://code.claude.com/docs/en/mcp.md
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
