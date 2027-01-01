---
id: plugin-engineering
type: plugin
title: engineering plugin (knowledge-work-plugins)
summary: "Installed Anthropic role plugin: ADR, system design, code review, debug, test strategy, tech debt, deploy checklist, incident, standup, docs"
keywords: [system design, adr, architecture decision, testing strategy, test coverage, tech debt, review design document, deploy checklist, incident response, design system architecture, architecture review, service architecture, compare technologies, daily standup, architecture design]
tags:
  activity: [architecture, devops, debugging]
  object: []
  technique: []
status: active
related: [plugin-knowledge-work-plugins, plugin-superpowers, skill-pocock-improve-codebase-architecture]
superseded_by: none
source_url: https://github.com/anthropics/knowledge-work-plugins/tree/main/engineering
install: "/plugin install engineering@knowledge-work-plugins"
signals: {stars: 37839, last_commit: 2026-12-09, official: yes}
last_verified: 2026-12-11
---
## What
Skills (invoke as `engineering:<name>`):
- architecture: write/evaluate an ADR (Kafka vs SQS-style choices, trade-offs, consequences).
- system-design: design services, APIs, data models, service boundaries.
- code-review: security, performance, correctness review of a diff or PR.
- debug: reproduce -> isolate -> diagnose -> fix session.
- testing-strategy: test plans, coverage, test architecture.
- tech-debt: find, categorize and prioritize debt.
- deploy-checklist: pre-release checks (migrations, flags, CI, rollback triggers).
- incident-response: triage, comms, blameless postmortem.
- standup: yesterday/today/blockers from recent commits and PRs.
- documentation: READMEs, runbooks, API and architecture docs.
Bundled connectors (upstream engineering/.mcp.json): Slack, Linear, Asana, Atlassian, Notion, GitHub, PagerDuty,
Datadog, Google Calendar, Gmail; locally only GitHub, PagerDuty, Datadog appear (others come from other plugins). Each
needs `/mcp` OAuth; idle until authorized.

## When to use / not
- Use: structured engineering deliverables (ADR, review design document, test plan, checklist) where a template helps.
- Not: a full implementation methodology (plugin-superpowers / plugin-feature-dev) or automatic PR review (feat-code-review).

## Sources
- https://github.com/anthropics/knowledge-work-plugins ; session skill listing 2026-12-11.
