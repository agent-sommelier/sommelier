---
id: feat-browser-chrome
type: feature
title: "Browser access: Claude in Chrome and the Desktop Browser pane"
summary: "Claude in Chrome drives your real Chrome + logins (claude --chrome); Desktop Browser pane runs dev-server previews from .claude/launch.json."
keywords: [browser, chrome, claude in chrome, browser testing, browser automation, chrome extension, real browser, browser pane, dev server preview, open website, logged in sites, click on website, use my logins, fill web form, see my localhost]
tags:
  activity: [testing, frontend, research]
  object: [browser, web-ui, claude-code, claude-app]
  technique: [browser-automation, verification, human-gate]
status: active
alternatives: [feat-computer-use, tool-ego-lite]
related: [feat-claude-desktop-code-tab, feat-claude-in-office-apps, skill-anthropic-app-provided-skills, feat-settings-what-claude-can-change]
implements: [strat-verification-feedback-loop-browser]
superseded_by: none
source_url: https://code.claude.com/docs/en/chrome.md
signals: {official: yes}
stage: ga
last_verified: 2026-12-11
---
## What
- Claude in Chrome (GA since Jul 2026): extension v1.0.36+ in Chrome/Edge/Chromium; `claude --chrome`, `--no-chrome`,
  `/chrome` (status, reconnect, choose browser, enable by default). Acts in your real browser with your sign-ins:
  navigate, click, fill, read console/network, record GIFs. Tools `mcp__claude-in-chrome__*`.
- Desktop Browser pane: built-in browser in the Code tab; Claude starts dev servers from `.claude/launch.json`
  (`runtimeExecutable`, `runtimeArgs`, `port`; auto-created) and verifies UI changes with screenshots. Tools
  `mcp__Claude_Browser__*` (preview_start, navigate, read_page...). Not in SSH sessions.

## When to use / not
- Use: verify frontend changes end-to-end (Anthropic best practice: give Claude a visual check), debug console errors,
  test logged-in flows (Chrome), research sites that need your session.
- Not: native desktop apps (computer use); bulk scraping; payments/credentials entry (blocked by safety rules).

## Notes
- Needs direct Anthropic plan login; not on Bedrock/Vertex/Foundry, WSL, or ZDR orgs.
- "Enabled by default" adds tool context every session - enable per session if rarely used.
- JS dialogs (alert/confirm) block commands. Uploads capped at 10 MB; secrets files refused.

## vs alternatives
- feat-computer-use: whole-desktop control for native apps; browsers are view-only there.

## Sources
- https://code.claude.com/docs/en/chrome.md
- https://code.claude.com/docs/en/desktop.md
