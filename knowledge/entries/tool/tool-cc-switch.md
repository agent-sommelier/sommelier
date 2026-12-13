---
id: tool-cc-switch
type: tool
title: CC Switch - provider/config manager for Claude Code and other CLIs
summary: "Cross-platform desktop app to switch API providers and manage MCP servers, skills and prompts for Claude Code, Codex, OpenCode."
keywords: [cc switch, switch provider, switch api, mcp management, config management, provider switcher, codex config, manage mcp servers, shared prompts, third party api, custom endpoint, alternative provider]
tags:
  activity: [meta]
  object: [claude-code]
  technique: [mcp, skill, model-selection]
status: active
alternatives: []
related: [tool-t3-code]
superseded_by: none
source_url: https://github.com/farion1231/cc-switch
install: "download release from https://github.com/farion1231/cc-switch/releases (official site ccswitch.io)"
signals: {stars: 160354, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-13
---
## What
Tauri desktop app (Windows/macOS/Linux): one-click switching of API endpoints/keys (Anthropic, relays, other model
vendors), plus GUI management of MCP servers, skills and system prompts across agent CLIs.

## When to use / not
- Use if you juggle several API providers/keys or many CLIs' configs.
- Not needed on a single Claude subscription; switching to third-party "relay" providers routes your code through unknown servers.

## Pros / Cons
- + Avoids hand-editing JSON/TOML; popular in the Chinese dev community.
- - Stores API keys; sponsored relay promos in README - be cautious with relay providers (data exposure, ToS).

## Notes
- Non-first-party base URLs disable some features (e.g. MCP tool search defaults).
- claude-code-router (musistudio, 38k) is the CLI proxy alternative for routing requests to other models.

## Sources
- https://github.com/farion1231/cc-switch
- https://docs.siliconflow.cn/en/usercases/use-siliconcloud-in-ccswitch (SiliconFlow docs, undated; third-party setup guide: provider presets, one model mapped to all Claude slots by default, usage tracking needs the local proxy turned on)
