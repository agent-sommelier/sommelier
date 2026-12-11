---
id: strat-layout-contract-file-ownership
type: strategy
title: Layout contract file plus one-file-per-subagent ownership
summary: Main agent writes one layout/spec contract and blocks out the whole; each subagent edits only its own file and reads numbers from it.
keywords: [subagent division, layout file, file ownership, parallel work, multiple agents, multiple subagents, manager agent, preview render, layout contract, file per subagent, subagents conflict, spec contract, parallel subagents editing, agents overwrite each other, merge conflicts]
tags:
  activity: [architecture, creative-coding, coding]
  object: [codebase]
  technique: [subagent, prompting]
status: active
alternatives: [strat-parallel-sessions-worktrees]
related: [strat-multi-vendor-orchestration]
superseded_by: none
source_url: https://youtu.be/5xOdW1uoqLg
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Fan-out without merge chaos (video #42, a city built by 10 agents that "fit on the first try"):
1. Main agent writes a single contract file (layout.json / SPEC.md): coordinates, sizes, sun, camera, interfaces.
2. It blocks out the whole thing crudely first (grey boxes / stub modules) and verifies the skeleton.
3. Subagents each get a complete brief and own exactly one file (skyscrapers.js, vehicles.js...). Shared files are
   marked "do not edit"; all numbers come from the contract.
   #42 diagram adds two rules: each subagent renders a preview through the shooting camera and compares it with
   the plan (a 30-second preview render tool exists for this), and builds no detail smaller than 2 px on screen.
4. Manager-only main agent (#14): it builds nothing itself, only briefs and inspects results.
Fill-in templates from the video:
- "First fix every dimension and position in metres in one layout file. Subagents load that file and edit only their
  own file." (template 1-2, #42)
- "You are the manager. Don't build it yourself; hand ONE subagent a complete brief. Have it compare against the
  target image at least three times before the final render." (template 4-1, #14) - key reason: subagents cannot see
  your original instructions, so copy every rule they need into the brief verbatim.
- #14 numbers (creator claims): 3 agents, headless Blender + ffmpeg, 7 h 41 min, $138.82; plan approved first;
  sequel with an Opus 5.5 split cost $118.66.
Also seen: Fable 5.2 directing Opus 5.5 subagents with shared files marked do-not-edit (#27), agents reusing each other's work via a shared bulletin file (#18).

## When to use / not
- Use: work that decomposes into independent files/assets; big scenes, multi-module features, doc sets.
- Not: tightly coupled logic, small tasks, or when one coherent voice matters - a creator in the video (#23)
  recommends one agent seeing it through and locking style first instead. Splitting is a cost decision: Anthropic
  measured multi-agent runs at ~15x chat tokens and calls tasks that need shared context a poor fit
  (https://www.anthropic.com/engineering/multi-agent-research-system); check strat-one-agent-many-skills first.

## Pros / Cons
- Pros: parallel speed; no overwrites; main context stays clean; numbers consistent across parts.
- Cons: contract must be right up front; more tokens; integration bugs show only at the end.

## vs alternatives
- Built-in dynamic workflows (`ultracode`) can script dozens of subagents for you (see feat-dynamic-workflows).
- strat-agent-teams-adversarial-review: teammates talk to each other; heavier, for work needing debate.
- strat-parallel-sessions-worktrees: separate human-driven sessions on separate branches.

## Notes
- #42 is a promo by Higgsfield; its prompt is a company-blog summary, not the real conversation, and the clip
  labels the model "Fable 5.5" (the post says 5.2). #23 is the opposite data point (one agent end-to-end).

## Sources
- research/videos/5xOdW1uoqLg-cases.md (per-case audit, 2026-12-11: #42 full diagram and rules, #27, #14, #18, #23)
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16: 50 top X works made with Fable 5.2, prompts and repos analysed;
  #42 [03:29], template 1-2 [04:30], #27 [10:46], #14 [15:57]-[16:05], template 4-1 [17:45])
- https://addyosmani.com/blog/claude-code-agent-teams/ (assign each worker its own set of files)
