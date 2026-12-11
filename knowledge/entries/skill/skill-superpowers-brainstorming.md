---
id: skill-superpowers-brainstorming
type: skill
title: brainstorming + writing-plans (obra/superpowers)
summary: "Auto-triggered Socratic design session before any new work, saved as a design doc, then a bite-sized implementation plan."
keywords: [brainstorming, architecture planning, write a plan, planning, superpowers, brainstorm, design doc, writing-plans, socratic, bite-sized plan, rough idea, flesh out idea, turn idea into plan]
tags:
  activity: [planning, architecture]
  object: [codebase]
  technique: [planning-mode]
status: active
alternatives: [tool-spec-kit, tool-bmad-method]
part_of: plugin-superpowers
superseded_by: none
source_url: https://github.com/obra/superpowers/tree/main/skills/brainstorming
install: "/plugin install superpowers@claude-plugins-official"
signals: {stars: 335899, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
brainstorming ("MUST use before any creative work") asks questions, proposes 2-3 approaches, writes a design doc.
writing-plans turns it into tasks with exact files, tests and commands; executing-plans / subagent-driven-development run it.

## When to use / not
- Use: you want an opinionated end-to-end methodology (design -> plan -> TDD -> review).
- Not: you want control over each step; Superpowers' auto-triggers fire often and add context.

## vs alternatives
- plugin-superpowers: the bundle this skill ships in.
- tool-spec-kit: GitHub's spec-driven CLI with templates; prefer for formal spec artifacts in-repo.
- tool-bmad-method: full agile persona framework; prefer for heavy process.
- skill-pocock-grill-me: user-invoked, composable, no enforced pipeline; prefer for lighter control.
- skill-planning-with-files: persistence of plan/progress across sessions; complementary.

## Notes
Distributed as one plugin (15 skills, 2026-12); Shareuhack warns against adopting everything wholesale.

## Sources
- https://github.com/obra/superpowers ; https://claude.com/plugins/superpowers
