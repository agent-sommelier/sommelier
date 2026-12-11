---
id: plugin-gstack
type: plugin
title: gstack (Garry Tan) - ship/QA harness
summary: "Skills for shipping agent-written code: review, QA, destructive-command guard, PRs carrying their own evidence. Fast-growing, new."
keywords: [gstack, deploy, qa, verification, code review, garry tan, ship code, destructive command guard, pr evidence, qa pass, ship with evidence, release checks, test before release, block dangerous commands]
tags:
  activity: [code-review, testing, devops]
  object: [github, codebase]
  technique: [skill, verification, hooks]
status: watch
alternatives: [plugin-superpowers, plugin-pr-review-toolkit]
superseded_by: none
source_url: https://github.com/garrytan/gstack
install: "see README (skills install for Claude Code)"
signals: {stars: 143342, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
Created 2026-03. Role-style skills (plan review, eng review, QA with browser, ship, retro) plus a guard against
destructive commands and PRs that attach evidence (test output, screenshots).

## When to use / not
- Watch: evaluate for solo-founder style ship loops where QA evidence on PRs matters.
- Do not layer on top of another methodology plugin.

## Pros / Cons
- + Strong verification emphasis; destructive-command guard is a useful safety net.
- - Very young, star growth faster than track record; opinionated workflow.

## vs alternatives
- plugin-superpowers: mature plan/TDD discipline; prefer by default.
- plugin-pr-review-toolkit: official review agents only; prefer for review without workflow change.

## Sources
- https://github.com/garrytan/gstack
