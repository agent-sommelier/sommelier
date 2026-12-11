---
id: skill-open-design
type: skill
title: OpenDesign (nexu-io/open-design) - local AI design workspace with skills and DESIGN.md systems
summary: "Local-first design agent workspace: 151 DESIGN.md design systems, 100+ skills, templates; drives your claude CLI; MCP for Claude Code. Watch"
keywords: [design tool, design system, prototype, open design, design agent, opendesign, design workspace, design.md, design prototype, local design tool, figma alternative, ui mockup, design templates, brand style guide]
tags:
  activity: [design, frontend]
  object: [web-ui]
  technique: [mcp]
status: watch
alternatives: [skill-ui-ux-pro-max]
superseded_by: none
source_url: https://github.com/nexu-io/open-design
install: "Desktop app (Windows/macOS) or docker compose; od mcp install claude"
signals: {stars: 111874, last_commit: 2026-12-11, official: no}
last_verified: 2026-12-11
---
## What
Apache-2.0 desktop/web app with a local daemon (127.0.0.1:7456) that spawns agent CLIs already on PATH (`claude`,
others) to make prototypes, sites, dashboards, decks, images and motion. Ships 151 `DESIGN.md` design-system
packages, 100+ SKILL.md skills and many plugins/templates. `od mcp install claude` connects Claude Code to its
projects (read-only by default).

## When to use / not
- Use: exploring many design-system looks quickly in a GUI around your existing Claude login.
- Not: a single in-repo frontend task - an installed design skill (skill-impeccable) is lighter.

## vs alternatives
- skill-impeccable: in-session design skill. feat-claude-app-create-surfaces: Claude Design in claude.ai.
- skill-ui-ux-pro-max: style/palette database skill without an app.

## Notes
- watch: huge, fast-moving (~1k open PRs (976 on 2026-12-11)); scrubbed reliability telemetry always on, analytics consent-gated;
  `curl | sh` installer - review first. On macOS `/usr/bin/od` shadows its CLI.

## Sources
- https://github.com/nexu-io/open-design (README 2026-12-11) ; shareuhack ranking #13
