---
id: strat-model-split-build-vs-polish
type: strategy
title: Split models by phase - cheaper model builds and frontier model designs or polishes
summary: Use the expensive/slow model only where it matters most (design or final polish) and a cheaper model for the bulk of implementation.
keywords: [model split, model selection, cut costs, cheaper model, polish pass, design then build, cheaper model builds, frontier model, cost by phase, model choice by cost, switching models, finishing pass, which model when, mix models, model cost vs quality]
tags:
  activity: [coding, creative-coding, meta]
  object: [claude-code]
  technique: [model-selection, subagent]
status: active
alternatives: [strat-multi-vendor-orchestration, strat-strong-model-for-delegated-agents]
related: [strat-prompt-cache-friendly-sessions, strat-task-start-playbook]
superseded_by: none
source_url: https://youtu.be/5xOdW1uoqLg
signals: {evidence: high, official: partial}
last_verified: 2026-12-11
---
## What
Two patterns reported repeatedly (video + Every):
- Build cheap, polish expensive (#31 3D diary): Opus 5.5 got every feature working; Fable 5.2 then polished only
  materials against video of the real object (the split was forced by usage limits). "Making it work" and "making
  it look real" are separate jobs. Template 2-3: "Stage 1 (cheap model): make every feature work / Stage 2
  (expensive model): polish only the materials against video of the real thing."
- Design expensive, implement cheap (#11 tip): Fable is slow, so hand it everything at once for the design/plan,
  then let Opus (or Codex) implement. Or Fable as director, Opus subagents as workers (#27).
- Every's compound engineering: fast model for brainstorming, top model for planning, another for implementation,
  a different one for review.
- Official endorsements (Nov 2026): (a) Claude channel - Fable leads a framework major-version migration from the
  main session and hands "upgrade package X, fix its tests" to background Sonnet subagents. Prompt: "Upgrade the shop
  to the new major version of the framework. Lead from this session. Use Sonnet subagents to upgrade each package and
  fix its tests." (b) Lydia Hallie - Claude Code Projects: Fable coordinator decides/judges, Opus 5.5 threads do the
  work (set separately). (c) Managed Agents team - let the coordinator pick each subagent's model by task shape.
How: set the subagent `model:` field, `/model` per session, or `opusplan`-style plan/execute split; give the
implementer a complete written plan so it does not need the bigger model's context.

## When to use / not
- Use: usage limits or API cost matter; long builds; clear split between functional and aesthetic work.
- Not: small tasks (switching cost > savings); when the cheap model's output needs heavy rework.

## Pros / Cons
- Pros: large cost/limit savings; the frontier model's time goes where it is uniquely better.
- Cons: hand-off documents needed; one sequel in the video only cut cost $138 -> $118 - savings are not guaranteed.

## Notes
- Prevalence: 48 of the video's top 50 works used Fable 5.2; only 2 of those also used Opus 5.5 - splitting is a
  cost/limit tactic, not yet the norm.
- Cache: each model has its own prompt cache, so switching the main session's model mid-task re-reads the whole
  context uncached. Split by subagent `model:` or by new session per phase (handoff file), not `/model` mid-task
  (strat-prompt-cache-friendly-sessions).

## Sources
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16: 50 top X works made with Fable 5.2, prompts and repos analysed;
  #31 [08:41], template 2-3 [09:02], #27 [10:46], #14 [15:57], #11 [17:22], numbers [23:21])
- https://every.to/guides/compound-engineering
- https://www.youtube.com/watch?v=C33hJGt-ySg (Claude, "Fable 5.2 or Opus?" 2026-11-11; lead + Sonnet subagents [02:19]-[02:58])
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, AIE 2026-11-12; orchestrator [15:10]-[16:29])
- https://www.youtube.com/watch?v=8Aoq6mJeAXI (Claude Platform team 2026-11-24; model per subagent [04:09]-[04:47])
- https://code.claude.com/docs/en/prompt-caching.md (Switching models)
