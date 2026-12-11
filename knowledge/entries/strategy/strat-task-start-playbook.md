---
id: strat-task-start-playbook
type: strategy
title: "Task-start playbook: pick approach, model, effort and delegation by task size"
summary: "Before a task, size it (XS-L, creative build, fan-out, research, unclear WHAT) and follow that row: plan, check, subagents, model, effort."
keywords: [task start, long task, save tokens, model selection, effort level, task size, task plan, how to start, which approach, before starting, playbook, plan first, where to begin, big job, first step]
tags:
  activity: [planning, meta, coding, research]
  object: [claude-code, codebase]
  technique: [context-management, subagent, model-selection, effort, prompt-caching]
status: active
alternatives: []
superseded_by: none
source_url: https://code.claude.com/docs/en/costs
signals: {official: yes}
last_verified: 2026-12-11
---
## What
A router over existing entries: classify the task in one line before starting, say it to the user (e.g. "Task size:
M -> research subagent -> plan.md -> step-by-step build"), then follow the row. Compiled from official docs (costs,
agents, workflows, prompt caching, long-running harness, unhobbling post); the rows only point to entries.

| Size / type | Signal | Default approach | Check (before calling it done) | Entries |
|---|---|---|---|---|
| XS | Q&A, one small edit | No lookup, no subagents, current model/effort | Re-read the change; run the one relevant test if there is one | - |
| S | One feature/bug or one component, clear scope, < ~1 h | Complete brief in chat (goal, constraints, done condition, verification target); `/clear` after | One check Claude can run that returns pass/fail: a test, or a screenshot next to the target for visual work | feat-effort-levels, strat-verification-feedback-loop-browser |
| M | Multi-file or unfamiliar code, 1-3 h | Existing codebase: cheap search subagents -> short plan (chat or plan.md); greenfield: short plan, no search subagents (nothing to search). Implement in checkpoints; high effort only for bug hunts in existing code; handoff before context gets long | Tests at each checkpoint; the full suite (or a browser run) at the end | strat-research-plan-implement-fic, feat-subagents, strat-handoff-doc-fresh-session |
| L | Multi-session, overnight, many milestones | Progress file + feature list + one feature per session; fixed model for the session; Fable lead only if the user chooses | Each feature in the list marked pass/fail by an end-to-end test, every session | strat-anthropic-long-running-harness, skill-planning-with-files, strat-prompt-cache-friendly-sessions |
| Greenfield visual/creative build | Game, 3D scene, video, web toy, animation, simulation ("build me this" with a look in mind) | One brief with a visual target (reference image or mockup) and a done condition -> build -> screenshot check by default -> staged small-to-large only when the scope is beyond one component -> blind critic subagent only for multi-hour unattended runs. Real places, history, science: ground in real data and label departures. Assets code cannot draw well: Claude directs specialist generators | Screenshot beside the target each iteration; measurement scripts for motion, audio, performance (fps) and dimensions; human eyes/ears for taste; human gate before spend or hardware | strat-verification-feedback-loop-browser, strat-reference-image-first-build, strat-small-to-large-staged-build, strat-instrument-unperceivable-quality, strat-blind-critic-subagent, strat-ground-in-real-data, strat-claude-director-specialist-generators, strat-human-gate-irreversible-actions |
| Fan-out | Same step over > ~10 items, audits, migrations | Offer a dynamic workflow (the user opts in), run a small slice first, mind the size guideline | The small slice is reviewed before the rest runs | feat-dynamic-workflows |
| Research | "Find out / compare" | Today: ask before researching (ontology SKILL gap step). Deep multi-source research: state cost in the question, then `/deep-research` or the deep-research skill. Quick inline check without asking only if the research-tiers proposal is adopted | Every claim has a source that was opened; unverified ones are marked | skill-anthropic-deep-research, feat-web-search-fetch |
| Unknown WHAT | Requirements unclear | Interview -> spec file -> fresh session | The user confirms the spec before building | strat-interview-driven-spec |

## Cross-cutting defaults (each already in an entry)
- Pick model and fast mode before the first message; never switch the main model mid-task (cache rebuild). Raise
  effort before switching model (strat-prompt-cache-friendly-sessions, feat-effort-levels).
- Verbose output (logs, test runs, doc fetches, wide searches) goes to subagents; search/read/extract subagents on a
  cheaper model (feat-subagents). Do not delegate by rule: forced delegation cost +55% with no accuracy gain.
- Give goals, reasons, done conditions and the real budget instead of booster text or verification rituals.
- One topic per session; `/clear` between unrelated tasks; `/compact` is itself a large request
  (feat-context-compaction). Check `/usage` when a session feels expensive (strat-cost-reduction-checklist).
- Split build vs polish across models only when the user picked it (strat-model-split-build-vs-polish);
  orchestrator patterns for multi-workstream jobs: strat-orchestrator-workstream-delegation.

## What Claude may decide alone vs needs the user
- Alone: the row it follows, a plan in chat or a plan/progress file in the repo, cheaper-or-equal subagent models.
- Needs the user: starting a dynamic workflow / ultracode / `/deep-research` (harness opt-in), switching its own
  model or effort, costlier subagent models or subagent `effort` (harness rule; see feat-subagents), cloud sessions,
  installing planning skills, settings changes (feat-settings-what-claude-can-change).

## Pending proposals that overlap (they stay authoritative)
- Making this playbook a default SKILL step: proposals/2026-12-11-task-start-and-setup-advisor.md.
- "Unknown WHAT" row and plan mode: proposals/2026-12-11-plan-mode-guidance.md (until decided, entries keep "plan
  mode for unfamiliar or multi-file changes"). Handoff vs Projects: proposals/2026-12-11-out-of-the-loop-workflow.md.
- Research row tiers: proposals/2026-12-11-gap-research-tiers.md (until decided: ask before any research).
- Subagent model/effort table: proposals/2026-12-11-subagent-model-effort-rule.md.

## Sources
- https://code.claude.com/docs/en/costs (Work efficiently on complex tasks; Why usage climbs in a long session)
- https://code.claude.com/docs/en/agents.md (choose subagents / agent view / teams / workflows)
- https://code.claude.com/docs/en/workflows.md (opt-in, small slice first, size guideline, Large workflow warning)
- https://code.claude.com/docs/en/prompt-caching.md
- https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- https://claude.dev/blog/unhobbling-agent-harnesses/
- feedback/meta-research-2026-12-11-autonomy.md (Q3; compiled 2026-12-11)
