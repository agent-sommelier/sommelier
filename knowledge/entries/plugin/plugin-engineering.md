---
id: plugin-engineering
type: plugin
title: engineering plugin (knowledge-work-plugins)
summary: "Installed Anthropic role plugin: ADR, system design, code review, debug, test strategy, tech debt, deploy checklist, incident, standup, docs"
keywords_ko: [시스템설계, ADR, 아키텍처결정, 테스트전략, 커버리지, 기술부채, 포스트모템, CI로그]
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
Skills (invoke as `engineering:<name>`), installed on the user's machine as of 2026-12-11:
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
- Use: structured engineering deliverables (ADR, postmortem, test plan, checklist) where a template helps.
- Not: a full implementation methodology (plugin-superpowers / plugin-feature-dev) or automatic PR review (feat-code-review).

## Sources
- https://github.com/anthropics/knowledge-work-plugins ; session skill listing 2026-12-11.
