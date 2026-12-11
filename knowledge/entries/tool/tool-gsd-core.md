---
id: tool-gsd-core
type: tool
title: GSD Core (Get Shit Done, moved to open-gsd)
summary: "Meta-prompting and context-engineering workflow (phases, plans, fresh-context subagents); original gsd-build repo archived, now open-gsd."
keywords: [gsd, get shit done, context engineering, spec-driven, phased development, open-gsd, meta prompting, meta prompting framework, fresh context subagents, phases, context rot, stay on track, build big features]
tags:
  activity: [planning, coding]
  object: [codebase]
  technique: [planning-mode, subagent, context-management]
status: active
alternatives: [tool-spec-kit]
superseded_by: none
source_url: https://github.com/open-gsd/gsd-core
install: "npx @opengsd/gsd-core@latest"
signals: {stars: 12179, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
Project -> milestones -> phases; each phase researched, planned and executed by subagents with fresh context to avoid
context rot; state kept in planning files. Original gsd-build/get-shit-done (64k stars) archived 2026-05-31 and points here.

## When to use / not
- Use for solo projects where you want structure but less ceremony than BMAD/Spec Kit.
- Make sure to install from open-gsd, not the archived repo.

## Pros / Cons
- + Context-rot-aware design; multi-runtime installer.
- - Project moved once already (continuity risk); smaller new community.

## vs alternatives
- tool-spec-kit: spec artifacts, GitHub-backed; prefer for team review.
- plugin-superpowers: skills-only discipline; prefer if you dislike planning file trees.

## Sources
- https://github.com/open-gsd/gsd-core ; https://github.com/gsd-build/get-shit-done (archived notice)
