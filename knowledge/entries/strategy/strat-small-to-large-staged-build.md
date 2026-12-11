---
id: strat-small-to-large-staged-build
type: strategy
title: Grow from one unit to the whole with staged demos
summary: "Build one part, then a small group, then the whole; validate in a light prototype before the heavy engine and stop for a demo at each stage."
keywords: [step by step, prototype, start small, incremental build, checkpoint, open world, large scale, aaa, prototype first, staged demos, scale up, one piece at a time, mvp first, too big to build, minimum viable]
tags:
  activity: [coding, creative-coding, planning, game-dev]
  object: [codebase]
  technique: [planning-mode, verification]
status: active
alternatives: [strat-staged-claude-video-edit]
superseded_by: none
source_url: https://youtu.be/5xOdW1uoqLg
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
- Unit -> group -> whole: design one nanobot, then the room, then the 1.04M swarm (#26); build a cell organelle by
  organelle instead of all at once (#3, Anthropic's launch post).
- Light prototype first: walking/running finished in a light three.js prototype, ported to Unreal only once it
  looked right (#25).
- Fill-in template (video template 3-2): "First design only [one part]. If it is right, [a small group], and last
  [the whole]. Confirm in a light prototype, then move to [engine]."
- Staged demos (bonus pelican prompt, prompt in Chinese, translated):
  confirm the plan with me first, build in stages, stop at the end of each stage and show me a demo. That creator
  built shared tools and specs first, then wrote one art brief per panel for subagents (20 panels, 20 art eras).
- Plan approved, then >=3 comparisons of target image vs test render before the final (#14).
- Revision order: structure -> detail -> light & finish, one follow-up each (bonus "one prompt difference").
- Approve 3 final-quality stills before animating anything (#38).
- Start a city from a few blocks, not the whole map (#8).
- Video edit (Chase AI): approve an audio-only rough cut and per-beat storyboard stills before anything renders, then
  render one clip per beat (strat-staged-claude-video-edit); "one-shot raw footage -> finished video" is the anti-pattern.

## When to use / not
- Use: anything expensive to render/run, new territory, multi-hour autonomous builds.
- Not: trivial edits; when a full spec already exists and one-shot is cheaper; a single small component or toy
  (one brief + a screenshot check is enough).

## Pros / Cons
- Pros: errors caught while cheap; human checkpoints without micromanaging; easy rollback.
- Cons: more wall-clock time and interaction; needs discipline not to skip stages.

## vs alternatives
- strat-research-plan-implement-fic: same phase-gated idea applied to codebase changes.

## Sources
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16: 50 top X works made with Fable 5.2, prompts and repos analysed;
  #38 [05:52], #26/#25 [11:09]-[11:28], template 3-2 [13:13], bonus [25:43], pelican [26:50]-[27:10])
- https://www.youtube.com/watch?v=EYzW3slyG24 (Chase AI, 2026-12-07; [01:42]-[03:53])
