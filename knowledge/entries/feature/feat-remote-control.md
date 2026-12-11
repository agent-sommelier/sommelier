---
id: feat-remote-control
type: feature
title: Remote Control and channels
summary: "Drive a local Claude Code session from claude.ai or mobile app (/rc); channels push Telegram/Discord/iMessage events into a running session."
keywords: [remote control, control from phone, mobile, channels, telegram, discord, from my phone, mobile app, imessage, control my session, desktop from phone, away from desk, continue on phone, telegram bot, message claude]
tags:
  activity: [meta, automation]
  object: [claude-code, mobile-app]
  technique: [cloud-session, mcp]
status: active
stage: preview
alternatives: []
implements: [strat-local-cloud-handoff-teleport]
superseded_by: none
source_url: https://code.claude.com/docs/en/remote-control.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- Remote Control: `/remote-control` (`/rc`) in CLI/Desktop/VS Code, `claude --rc`, or server mode `claude remote-control`
  (`--spawn same-dir|worktree|session`, `--capacity`). Continue the session from claude.ai/code or phone; it still
  runs on your machine with local files/tools. Pro, Max, Ultra, Team, Enterprise (admin toggle). `remoteControlAtStartup`.
- Channels (research preview): an MCP server pushes events into an open session. Official plugins (need Bun):
  telegram, discord, imessage. `/plugin install telegram@claude-plugins-official` then `claude --channels plugin:telegram@claude-plugins-official`.

## When to use / not
- Use: approve prompts / steer a long local task while away; chat with your session from a messenger.
- Not: work that must continue with the PC off (cloud sessions / scheduled tasks).

## Notes
- Machine must stay awake and the process running; one remote session per interactive process.
- Not on Bedrock/Vertex/Foundry, custom base URLs, ZDR/HIPAA orgs. Mods and workflows still run locally.

## vs alternatives
- feat-cloud-sessions-projects: runs on Anthropic VMs, no local machine needed.

## Sources
- https://code.claude.com/docs/en/remote-control.md
- https://code.claude.com/docs/en/channels.md
