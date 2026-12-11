---
id: skill-pm-skills-phuryn
type: skill
title: PM Skills Marketplace (Pawel Huryn)
summary: "100+ product-management skills and commands: discovery, strategy, PRD, market research, metrics, SQL, cohort and A/B analysis."
keywords: [product planning, prd, product management, product manager, market research, metrics analysis, pm skills, product discovery, product strategy, cohort analysis, a/b analysis, user interviews, product roadmap, feature prioritization, go to market]
tags:
  activity: [planning, research, data-analysis]
  object: [spreadsheet]
  technique: [plugin]
status: active
alternatives: [skill-product-manager-skills-deanpeters, skill-pocock-to-spec]
superseded_by: none
source_url: https://github.com/phuryn/pm-skills
install: "claude plugin install pm-toolkit@pm-skills"
signals: {stars: 28681, last_commit: 2026-11-08, official: no}
last_verified: 2026-12-11
---
## What
From "The Product Compass" newsletter. Plugins per area: pm-toolkit, pm-product-strategy, pm-product-discovery,
pm-market-research, plus analytics skills (sql-queries, cohort-analysis, ab-test-analysis). create-prd uses an 8-section template.

## When to use / not
- Use: PRDs, opportunity trees, competitive/market research, product metrics.
- Not: engineering specs tied to code (Pocock to-spec fits better).

## vs alternatives
- skill-product-manager-skills-deanpeters: lifecycle-structured (Determine/Discover/Define/Deliver) with coaching; prefer for teaching PM method.
- skill-pocock-to-spec: engineering-ticket output; prefer when the deliverable is tracker issues.
- plugin-product-management: official PM plugin (write-spec, roadmap, sprint, metrics); try it first.

## Notes
Overlaps with Anthropic's product-management plugin (write-spec, roadmap-update) already available in this environment.

## Sources
- https://github.com/phuryn/pm-skills ; https://github.com/VoltAgent/awesome-agent-skills
