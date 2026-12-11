---
id: plugin-design
type: plugin
title: design plugin (knowledge-work-plugins)
summary: "Installed Anthropic role plugin: design critique, design system audit, dev handoff specs, WCAG accessibility review, UX copy, user research."
keywords: [design review, design system, accessibility, handoff, ux writing, user research, design critique, design system audit, accessibility review, wcag, dev handoff, ux copy, feedback on mockup, button text, contrast check]
tags:
  activity: [design]
  object: [figma]
  technique: []
status: active
related: [plugin-knowledge-work-plugins, skill-impeccable, strat-blind-critic-subagent, plugin-frontend-design]
superseded_by: none
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/design
install: "/plugin install design@knowledge-work-plugins"
signals: {stars: 37839, last_commit: 2026-12-09, official: yes}
last_verified: 2026-12-11
---
## What
Skills (`design:<name>`):
design-critique (usability, hierarchy, consistency from a screenshot/Figma link), design-system (audit naming and
hardcoded values, document variants), design-handoff (tokens, props, states, breakpoints, edge cases),
accessibility-review (WCAG 2.1 AA: contrast, keyboard, touch targets, screen readers), ux-copy (microcopy, errors,
empty states, CTAs), user-research (plans, interview guides, usability tests), research-synthesis.
Bundled connectors (upstream design/.mcp.json): Slack, Figma, Linear, Asana, Atlassian, Notion, Intercom, Google
Calendar, Gmail. Locally only those not already provided by another plugin appear (here none under `plugin:design:*`).

## When to use / not
- Use: reviewing, documenting or handing off a design; accessibility checks before shipping.
- Not: generating the UI itself - that is skill-impeccable / skill-anthropic-frontend-design territory.

## Sources
- https://github.com/anthropics/knowledge-work-plugins ; session skill listing 2026-12-11.
