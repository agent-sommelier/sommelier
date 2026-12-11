---
id: feat-computer-use
type: feature
title: Computer use (desktop control) in Claude Code and Desktop
summary: "Claude screenshots and clicks/types in native apps you approve; CLI on macOS 14+, Desktop on macOS + Windows; background mode on macOS 15+."
keywords: [computer use, desktop control, screen control, control desktop apps, click buttons, operate apps, control my mac, native apps, mouse and keyboard, desktop applications, screenshot and click, use my computer, automate gui, apps without api]
tags:
  activity: [automation, testing]
  object: [claude-code, mobile-app, claude-app]
  technique: [browser-automation, mcp, human-gate]
status: active
stage: beta
alternatives: []
related: [skill-anthropic-app-provided-skills, feat-settings-what-claude-can-change]
superseded_by: none
source_url: https://code.claude.com/docs/en/computer-use.md
signals: {official: yes}
os: [macos, windows]
last_verified: 2026-12-11
---
## What
Built-in `computer-use` MCP server. CLI: `/mcp` > computer-use > Enable (grant Accessibility + Screen Recording on
macOS). Desktop: Settings > Capabilities (macOS and Windows). Per-session app approval; apps get tiers (browsers
read-only, terminals/IDEs click-only, others full). Pro/Max/Ultra; Team/Enterprise public beta with admin enable.

## When to use / not
- Use: native apps without an API/MCP (simulators, design tools, system settings), cross-app flows, visual QA.
- Not: websites (use browser tools), anything with a dedicated MCP/connector (faster, more precise), `claude -p`.

## Notes
- Acts on your real desktop (no sandbox); one session at a time; Esc stops the turn.
- Approvals expire after 2 h unused (30 min for clipboard/system keys), always after 24 h (v2.1.335).
- v2.1.340: works in the background on macOS 15+ (configure in `/config`).
- Opus 5.5 is Anthropic's recommended model for computer use; screenshots are token-heavy.

## vs alternatives
- feat-browser-chrome: DOM-level control of web pages, cheaper and more reliable for sites.

## Sources
- https://code.claude.com/docs/en/computer-use.md
- https://code.claude.com/docs/en/desktop.md
- https://platform.claude.com/docs/en/models/opus-5-5/overview
