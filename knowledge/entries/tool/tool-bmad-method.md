---
id: tool-bmad-method
type: tool
title: BMAD Method - agile AI-driven development framework
summary: "Persona-based agile framework (analyst, PM, architect, scrum master, dev, QA agents) with PRD/architecture/story workflow; v7."
keywords: [bmad, agile, prd, persona agents, user stories, bmad method, scrum master, agile framework, requirements document, ai dev team, architect agent, sprint stories]
tags:
  activity: [planning, architecture, coding]
  object: [codebase]
  technique: [planning-mode, subagent, prompting]
status: active
alternatives: [tool-spec-kit, tool-gsd-core]
superseded_by: none
source_url: https://github.com/bmad-code-org/BMAD-METHOD
install: "npx bmad-method install"
signals: {stars: 56479, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-13
---
## What
Installs agent personas and workflows into a project: brainstorm -> brief -> PRD -> architecture -> sharded epics/
stories -> dev/QA loop. v7 (2026) restructured modules (Toolsmith, Creative); v6.12 legacy via `npx bmad-method@6`.

## When to use / not
- Use for product-scale projects needing PM-style planning docs before coding.
- Overkill for small apps or bug fixes.

## Pros / Cons
- + Most complete planning chain; active community; works in Claude Code, Codex, Cursor.
- - Steep learning curve, many files, frequent major-version changes; specs and story files press on the context window in bigger projects.

## vs alternatives
- tool-spec-kit: lighter, GitHub-backed SDD; prefer for feature-level specs.
- tool-gsd-core: fast solo workflow; prefer when you want less ceremony.

## Cases
- Solo full-stack developer, several own projects: spec files kept across sessions -> features that took 2-3 sessions often finish in one; skips the full flow for changes under three files; Architect agent sometimes contradicts the PM spec (dev.to post, May 27, year not shown).

## Sources
- https://github.com/bmad-code-org/BMAD-METHOD
- https://dev.to/bspann/bmad-method-claude-code-how-i-actually-ship-projects-with-spec-driven-ai-development-1eei (Brian Spann, May 27, year not shown; own use on several projects: fewer sessions per feature, context pressure, overkill for small changes)
