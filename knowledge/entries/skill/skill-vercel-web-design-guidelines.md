---
id: skill-vercel-web-design-guidelines
type: skill
title: web-design-guidelines (Vercel official)
summary: "Vercel's rule set for reviewing UI code against web interface guidelines: accessibility, forms, focus, motion, performance."
keywords: [web design guidelines, ui review, accessibility, web standards, web interface guidelines, ui guidelines, accessibility check, focus states, form ux, ui code review, keyboard navigation, ui best practices, check my ui, a11y]
tags:
  activity: [design, code-review, frontend]
  object: [web-ui]
  technique: []
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines
install: "npx skills add vercel-labs/agent-skills --skill web-design-guidelines"
signals: {stars: 35773, last_commit: 2026-11-20, installs: 967200, official: yes}
last_verified: 2026-12-11
---
## What
Audits UI files against Vercel's Web Interface Guidelines (fetched live) and reports violations file:line.

## When to use / not
- Use: pre-merge UI review, accessibility/interaction checklist.
- Not: generating new visual design.

## vs alternatives
- skill-impeccable: taste-driven critique and redesign; prefer when the look itself is the problem.
- skill-vercel-react-best-practices: React/Next performance rules; prefer for code-level perf review.

## Sources
- https://github.com/vercel-labs/agent-skills ; https://skills.sh/
