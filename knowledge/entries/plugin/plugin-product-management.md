---
id: plugin-product-management
type: plugin
title: product-management plugin (knowledge-work-plugins)
summary: "Installed Anthropic role plugin: PRD+user stories (write-spec), roadmap, sprints, competitor brief, metrics, stakeholder update, brainstorm"
keywords: [prd, feature spec, acceptance criteria, prioritization, brainstorming, write spec, user stories, roadmap, sprint planning, competitive brief, stakeholder update, metrics review, product manager tasks, kpi review, requirements doc]
tags:
  activity: [planning, research]
  object: [claude-code, claude-app]
  technique: []
status: active
alternatives: [skill-pm-skills-phuryn, skill-product-manager-skills-deanpeters]
related: [strat-interview-driven-spec, strat-meeting-notes-action-items]
superseded_by: none
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/product-management
install: "/plugin install product-management@knowledge-work-plugins"
signals: {stars: 37839, last_commit: 2026-12-09, official: yes}
last_verified: 2026-12-11
---
## What
Skills (`product-management:<name>`):
write-spec (PRD from a problem statement: goals, non-goals, user stories by persona, P0/P1/P2 requirements with
acceptance criteria, metrics), roadmap-update
(Now/Next/Later, reprioritize), sprint-planning (capacity, P0 vs stretch), competitive-brief, metrics-review,
stakeholder-update (exec / engineering / customer versions), synthesize-research (interviews, surveys, tickets ->
ranked themes), product-brainstorming and brainstorm (sparring partner).
Bundled connectors: Linear, Notion, Slack, Atlassian, Asana, Amplitude, Figma, etc. (OAuth each via `/mcp`).

## When to use / not
- Use: PM documents and rituals; it is already installed, so try it before adding a third-party PM pack.
- Not: deep discovery frameworks with 100+ commands (skill-pm-skills-phuryn) unless the official set falls short.

## vs alternatives
- skill-pm-skills-phuryn: much larger third-party catalogue (discovery, SQL, cohorts).
- skill-product-manager-skills-deanpeters: frameworks-heavy PM skills; no connectors.

## Sources
- https://github.com/anthropics/knowledge-work-plugins ; session skill listing 2026-12-11.
