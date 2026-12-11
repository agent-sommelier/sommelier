---
id: tool-pi-coding-agent
type: tool
title: Pi - minimal, extensible multi-provider coding-agent CLI
summary: "Minimal agent harness (pi CLI, SDK, RPC), switchable tool sets, many model providers; used for harness ablations: bash-only vs default."
keywords: [pi, pi agent, minimal agent, harness experiments, coding agent, open source agent, pi cli, harness ablation study, multi-provider cli, bare bones harness, bash only, minimal harness, switch model provider, non claude models, lightweight cli agent]
tags:
  activity: [ai-engineering, coding]
  object: [codebase]
  technique: [cli, headless]
status: watch
alternatives: []
superseded_by: none
source_url: https://github.com/earendil-works/pi
install: "curl -fsSL https://pi.dev/install.sh | sh  (download and read install.sh first, or use the npm/release route from the README)"
signals: {stars: 126592, last_commit: 2026-12-10, license: MIT, official: no}
last_verified: 2026-12-11
---
## What
Monorepo (formerly badlogic/pi-mono): unified LLM API, agent loop, TUI and the `pi` coding agent. Skips sub-agents
and plan mode by design; extend with extensions, skills, prompt templates and themes packaged via npm/git. Print/JSON
mode, RPC and a TypeScript SDK. Used in Schmid's talk as `pi --model google/gemini-3.5-flash --thinking medium "..."`.

## When to use / not
- Use: cross-model harness experiments (same task, different tool sets/models); building a custom minimal agent.
- Not: day-to-day Claude work - Claude Code has deeper Claude integration (skills, hooks, permissions, Code Mode).

## vs alternatives
- feat-headless-agent-sdk: the Claude-native way to script or embed an agent.

## Sources
- https://github.com/earendil-works/pi (README, opened 2026-12-11)
- https://youtu.be/AnUH-wLTizU (AI Engineer, talk 2026-11-11; demo header "pi 1.5.0" [09:14])
