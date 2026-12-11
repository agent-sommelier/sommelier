---
id: plugin-knowledge-work-plugins
type: plugin
title: Knowledge-work plugins (engineering, design, product-management, data, marketing...)
summary: "Anthropic role plugins for Claude Code/Cowork: engineering, design, product-management, data, marketing, legal, finance, sales + connectors."
keywords: [product planning, design plugin, engineering, data analysis, marketing, role plugins, cowork, knowledge work plugins, marketing plugin, legal plugin, finance plugin, sales plugin, data plugin, plugins by job role, plugins for my job]
tags:
  activity: [planning, design, architecture, data-analysis, writing, sns-management]
  object: [claude-code, claude-app]
  technique: [skill, mcp]
status: active
alternatives: []
related: [plugin-superpowers, plugin-product-management]
superseded_by: none
source_url: https://github.com/anthropics/knowledge-work-plugins
install: "/plugin marketplace add anthropics/knowledge-work-plugins then /plugin install engineering@knowledge-work-plugins"
signals: {stars: 37839, last_commit: 2026-12-09, official: yes}
last_verified: 2026-12-11
---
## What
Anthropic marketplace `knowledge-work-plugins`: role bundles of skills + slash commands + pre-wired MCP connectors.
- engineering: architecture (ADR), system-design, code-review, debug, testing-strategy, tech-debt, deploy-checklist, incident-response, standup, documentation (+ GitHub, PagerDuty, Datadog connectors).
- design: design-critique, design-system, design-handoff, accessibility-review, ux-copy, user-research, research-synthesis (+ Figma).
- product-management: write-spec (PRD), roadmap-update, sprint-planning, competitive-brief, metrics-review, stakeholder-update, synthesize-research, brainstorm (+ Linear, Notion, Slack, Atlassian, Amplitude...).
- also: data, marketing, sales, legal, finance, productivity, customer-support, human-resources, operations, small-business, bio-research, enterprise-search, brand-voice, pdf-viewer, cowork-plugin-management.
- Per-plugin entries for the installed ones: plugin-engineering, plugin-product-management, plugin-design.

## When to use / not
- Use for structured non-coding deliverables (PRDs, ADRs, critiques, postmortems) and role workflows.
- Not a coding methodology; pair with plugin-superpowers or plugin-feature-dev for implementation.

## Pros / Cons
- + Official, well-scoped skills; connectors pre-declared. Several ship as separate plugins (engineering, design, product-management, bio-research); check what is installed (`, local`).
- - Bundled connectors need OAuth each (`/mcp`); unauthenticated ones just sit idle.

## vs alternatives
- plugin-claude-plugins-official: dev-centric marketplace; knowledge-work is role-centric. Many partner plugins appear in both.

## Notes
- Connectors expose company data (Slack, Notion, Linear...); authorize only what the task needs.

## Sources
- https://github.com/anthropics/knowledge-work-plugins (marketplace.json, 2026-12-09)
