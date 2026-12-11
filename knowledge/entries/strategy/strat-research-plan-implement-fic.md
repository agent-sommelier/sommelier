---
id: strat-research-plan-implement-fic
type: strategy
title: Research-Plan-Implement with frequent intentional compaction
summary: "Research doc -> plan file -> phased implementation, each in fresh context at 40-60% use; humans review research and plan, not every line."
keywords: [research plan implement, context engineering, compaction, staged implementation, plan file, large codebase, research questions, design discussion, intentional compaction, fresh context phases, large codebase change, research doc, context filling up, big change safely, lost in big repo]
tags:
  activity: [coding, planning, architecture]
  object: [codebase]
  technique: [context-management, planning-mode, subagent]
status: active
alternatives: [strat-spec-driven-development-files, strat-small-to-large-staged-build]
related: [strat-task-start-playbook]
superseded_by: none
source_url: https://www.humanlayer.com/blog/advanced-context-engineering
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
HumanLayer's (Dex Horthy) context-engineering workflow for brownfield codebases:
1. Research: subagents explore; output a compact `research.md` (how the system works, which files matter).
   Human reads and steers - a wrong research doc cascades into thousands of bad lines.
2. Plan: `plan.md` with exact files, edits, snippets and per-phase test/verification steps. Human reviews closely.
3. Implement phase by phase in a fresh session; after each verified phase compact status back into the plan file.
- Keep context utilisation ~40-60%; each phase starts from the artefact, not the old chat.
- 2025 prompts: `research_codebase.md`, `create_plan.md`, `implement_plan.md` slash commands.

## 2026 version (HumanLayer `rpi` skill, skill-humanlayer-rpi)
research QUESTIONS (neutral, current-state; the desired change saved separately so research stays objective) ->
research -> one flow: design discussion | PRD -> TDD | TDD only | research only -> structure outline (vertical-slice
phases with automated + manual checks) -> implement one phase at a time. Docs in `.agents/artifacts/<branch>/`;
precedence outline > TDD > PRD > design > research > request; each phase suggests the next command for a fresh
context. Dex now runs it inside an orchestrator: docs in a shared folder, a long-lived PRD agent absorbs surprises
found during implementation (strat-orchestrator-workstream-delegation).

## When to use / not
- Use: large or unfamiliar codebases, multi-day features, bugs whose cause is unclear.
- Not: small fixes (plan mode or a direct prompt is faster); greenfield toys.

## Pros / Cons
- Pros: highest human leverage (review ~200 lines of plan instead of 2,000 of code); survives context resets.
- Cons: ceremony; needs an expert to judge research depth (their parquet-java attempt failed on shallow research).

## vs alternatives
- strat-spec-driven-development-files: heavier, spec-as-source-of-truth tooling (Spec Kit) for teams.
- strat-interview-driven-spec: better when the *requirements* (not the codebase) are the unknown.
- strat-compound-engineering-loop: adds a "compound" step that stores learnings after each cycle.

## Sources
- https://www.humanlayer.com/blog/advanced-context-engineering (2025-08; still the reference write-up in 2026)
- https://ai.engineer/talks/rmvDxxNubIg-context-engineering-for-complex-codebases
- https://github.com/humanlayer/skills (rpi skill, 2026)
- https://www.youtube.com/watch?v=OU0iA4Xo3Xw (Factory/Dex Horthy 2026-11-10; RPI in workstreams [26:19]-[30:13])
