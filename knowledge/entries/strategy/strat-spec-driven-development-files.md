---
id: strat-spec-driven-development-files
type: strategy
title: Spec-driven development with persisted spec plan and task files
summary: Persist spec -> plan -> tasks as reviewed markdown files (Spec Kit / cc-sdd / BMAD) instead of an ephemeral plan-mode plan.
keywords: [spec-driven development, sdd, spec kit, task breakdown, plan file, superpowers, spec plan tasks, cc-sdd, persisted plan, plan before coding, bmad, requirements document, saved plan]
tags:
  activity: [planning, coding, architecture]
  object: [codebase, github]
  technique: [planning-mode, skill, plugin]
status: active
alternatives: []
superseded_by: none
source_url: https://dev.to/truongpx396/spec-kit-vs-superpowers-a-comprehensive-comparison-practical-guide-to-combining-both-52jj
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
Plan mode's plan lives in one chat and disappears; SDD persists it, reviews it, and survives sessions.
- GitHub Spec Kit: `/speckit.constitution` -> `.specify` -> `.clarify` -> `.plan` -> `.tasks` -> `.implement`
  (artefacts under `.specify/`). Spec = source of truth.
- Superpowers (obra): auto-triggered skills - brainstorm -> worktree -> plan -> subagent-per-task -> TDD -> review
  -> finish branch. Process = source of truth.
- Combine: "Spec Kit plans WHAT, Superpowers controls HOW"; hand-off at `tasks.md`; tell the agent not to re-plan;
  never run both `/speckit.implement` and Superpowers execution.
- Sizing rule of thumb (same article): <30 min & <3 files -> prompt directly; 30 min-2 h -> Superpowers only;
  >2 h / multi-component / regulated -> both.

## When to use / not
- Use: team projects, features spanning days, audited/regulated work, when specs must be reviewed in PRs.
- Not: quick fixes, spikes, solo exploration (ceremony outweighs value).

## Pros / Cons
- Pros: traceability; reviewable artefacts; resumable across sessions/agents/models.
- Cons: heavy; specs drift from code unless updated; tool churn (commands renamed across versions).

## vs alternatives
- strat-research-plan-implement-fic: lighter, three prompt files, focused on context hygiene.
- strat-interview-driven-spec: just the spec step, interactive.

## Sources
- https://dev.to/truongpx396/spec-kit-vs-superpowers-a-comprehensive-comparison-practical-guide-to-combining-both-52jj (2026-04)
- https://www.datacamp.com/tutorial/spec-driven-development-with-claude-code
- https://github.com/obra/superpowers
