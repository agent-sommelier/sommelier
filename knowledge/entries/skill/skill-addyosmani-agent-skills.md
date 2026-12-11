---
id: skill-addyosmani-agent-skills
type: skill
title: agent-skills (Addy Osmani) production-engineering set
summary: "26 SDLC skills: spec-driven dev, interview-me, TDD, code review, performance, accessibility, security, ADRs, shipping."
keywords_ko: [개발프로세스, 스펙주도개발, 코드리뷰, 성능, 접근성, 아키텍처]
tags:
  activity: [coding, planning, architecture, code-review, testing]
  object: [codebase, web-ui]
  technique: [planning-mode]
status: active
alternatives: [skill-pocock-grill-me, skill-superpowers-tdd, skill-superpowers-code-review, skill-pocock-improve-codebase-architecture, skill-humanlayer-rpi, skill-pocock-code-review, skill-pocock-diagnosing-bugs, skill-pocock-tdd, skill-superpowers-systematic-debugging, skill-trailofbits-skills, skill-vercel-react-best-practices]
superseded_by: none
source_url: https://github.com/addyosmani/agent-skills
install: "npx skills add addyosmani/agent-skills --list"
signals: {stars: 123955, last_commit: 2026-12-03, official: no}
last_verified: 2026-12-11
---
## What
By Addy Osmani (Google Chrome). Skills include spec-driven-development, interview-me, idea-refine,
planning-and-task-breakdown, test-driven-development, code-review-and-quality (five-axis review),
debugging-and-error-recovery, performance-optimization, accessibility-engineering, security-and-hardening,
api-and-interface-design, documentation-and-adrs, ci-cd-and-automation, shipping-and-launch, context-engineering.

## When to use / not
- Use: pick individual skills (`--skill <name>`) for web performance, accessibility, API design, ADRs.
- Not: install all 26 if you already run Superpowers or Pocock skills (overlapping triggers).

## vs alternatives
- skill-pocock-grill-me: sharper interviewing + shared glossary; prefer for alignment.
- skill-superpowers-tdd: stricter TDD enforcement; prefer when tests-first must be mandatory.
- skill-pocock-improve-codebase-architecture: deep-module refactors; prefer for existing messy code.

## Sources
- https://github.com/addyosmani/agent-skills ; https://www.shareuhack.com/en/tools/claude-skills-ranking
