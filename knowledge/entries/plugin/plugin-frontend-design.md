---
id: plugin-frontend-design
type: plugin
title: frontend-design (Anthropic official)
summary: "Official marketplace plugin that packages the frontend-design skill (skill-anthropic-frontend-design). Compare there."
keywords: [frontend design, design plugin, frontend plugin, ui design, frontend-design plugin, install frontend-design, official design plugin, beautiful ui, web page styling, polished website, nicer web page]
tags:
  activity: [design, frontend]
  object: [web-ui]
  technique: []
status: active
alternatives: []
related: [plugin-knowledge-work-plugins]
superseded_by: none
source_url: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design
install: "/plugin install frontend-design@claude-plugins-official"
signals: {stars: 49572, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
Packaging only. Skills: skill-anthropic-frontend-design (`frontend-design`), giving aesthetic direction for new UI: commit to a bold style, real typography,
cohesive palettes, motion, avoid "AI slop" defaults (purple gradients, Inter everywhere). #2 in the plugin directory.

## When to use / not
- Use when building or restyling web UI, landing pages, dashboards from scratch.
- Not a design-review/critique tool (use design plugin from knowledge-work) and not a component library.

## Pros / Cons
- + Tiny context cost, official.
- - Guidance only; no visual verification loop (pair with mcp-playwright / mcp-chrome-devtools screenshots).

## Related
- Skill comparisons (impeccable, taste, hallmark, ui-ux-pro-max) and the A/B result (4 -> 2 AI tells, 2.1x time /
  2.6x cost): skill-anthropic-frontend-design.
- plugin-design (knowledge-work): critique, design-system, handoff, a11y audits; for reviewing rather than generating.

## Sources
- https://github.com/anthropics/claude-plugins-official
