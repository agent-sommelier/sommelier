---
id: skill-vercel-react-best-practices
type: skill
title: react-best-practices (Vercel official)
summary: "Vercel Engineering's 40+ prioritized React/Next.js performance rules (waterfalls, bundle size, RSC, re-renders) for writing and review."
keywords: [react, next.js, performance optimization, frontend, react performance, next.js performance, bundle size, re-renders, react server components, waterfalls, react best practices, slow react app, nextjs, page load speed]
tags:
  activity: [coding, frontend, code-review]
  object: [web-ui, codebase]
  technique: []
status: active
alternatives: [skill-vercel-web-design-guidelines]
superseded_by: none
source_url: https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices
install: "npx skills add vercel-labs/agent-skills --skill vercel-react-best-practices"
signals: {stars: 35773, last_commit: 2026-11-20, installs: 978600, official: yes}
last_verified: 2026-12-11
---
## What
Rule files ranked by impact (eliminate async waterfalls, bundle splitting, server components, rendering).
Same repo has composition-patterns, react-native-skills, react-view-transitions, deploy-to-vercel.

## When to use / not
- Use: React/Next.js code generation and refactors, perf reviews.
- Not: non-React stacks.

## vs alternatives
- skill-addyosmani-agent-skills: stack-agnostic performance/accessibility/SDLC skills; prefer outside React.
- skill-vercel-web-design-guidelines: UI/UX rules rather than code perf.

## Sources
- https://github.com/vercel-labs/agent-skills
