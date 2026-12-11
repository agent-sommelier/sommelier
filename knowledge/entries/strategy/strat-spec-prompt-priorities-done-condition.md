---
id: strat-spec-prompt-priorities-done-condition
type: strategy
title: Spec-style prompt with ranked priorities numeric targets and a done condition
summary: Structure big prompts as GOAL / PRIORITIES / CONSTRAINTS / numeric TARGET / VERIFICATION / DONE WHEN so the model knows when to stop.
keywords: [prompt structure, prompt template, prompt priorities, done condition, completion criteria, numeric targets, one shot, work order, done when, ranked priorities, big prompt, when to stop, success criteria, clear goal, vague prompt]
tags:
  activity: [planning, coding, creative-coding]
  object: [claude-code]
  technique: [prompting, verification]
status: active
alternatives: []
superseded_by: none
source_url: https://youtu.be/5xOdW1uoqLg
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
The best one-shot works in the video shared prompts with the same skeleton (prompt anatomy of #39, 97 KB undersea scene):
```
GOAL         Build a real-time underwater scene in the browser; must look beautiful, free-fly camera.
PRIORITIES   1. visual quality  2. stable frame pacing  3. small bundle   (tie-break order on conflict)
CONSTRAINTS  no three.js/engines, WebGPU, procedural only, single index.html
TARGET       RTX 5070 Ti, 2560x1440, GPU frame time <= 11 ms average
VERIFICATION separate critic subagent that sees ONLY renders; iterate until nothing above "minor"
DONE WHEN    both verification gates pass
```
- Lock scope before starting (a jet project lost an hour changing length/part count midway).
- Give numbers for anything checkable (sizes, ms, frequencies, ratios); #35 was a ~6,000-char spec -> 10 min, $8.43.
- With a precise spec, low/medium effort is usually enough (voxel-engine creator's tip).
- Fill-in template (video template 2-2): "Priorities: 1 quality 2 frame rate 3 size / Target: average [N] ms on
  [device] / Done: when [verification] passes" - numbers instead of "fast" let the model measure itself and stop.
- Long-spec anatomy (#35 volume slider, ~6,000 chars -> 10 min, $8.43): name + series framing ("No. 062 in a series
  of web material studies") / tech limits (no libraries; raw WebGL2 + Web Audio) / width + accessibility (phone
  width, role="slider") / materials and sound as numbers (~1.28x magnify, 100 BPM, Fmaj7-Am7-Dm7-Bbmaj7) / one
  backbone idea (knob position = time of day = story).
- Short final prompt that beat a sloppy first one (bonus, same model/effort): sections STYLE / LAYOUT / LIFE /
  CAMERA & OUTPUT, identifying features spelled as numbers (the crown's seven rays), plus an output hook
  (`window.renderAt(t)`, see strat-agent-readable-artifact-formats).
- Technique counts across the 50 works (tags per work, creator claims): upfront design 19, other AI tools 15,
  visual feedback loop 12, references 11, driving external tools 10, decomposition 10, one-shot 9, long autonomous
  run 9, iterative refinement 7, cost management 6.

- Coding brief (Maddy Zhang, Dec 2026): one full brief beats tiny steps on Opus 5.5/Fable - goal / constraints /
  definition of done / context Claude can't infer (why, decisions made, what failed before). Example: "Add per-user
  rate limiting to the public API. Use the existing cache client in lib/cache. Don't touch the auth middleware and
  keep every response shape. Done = a new test proves a user gets a 429 after 100 requests in a minute, full suite
  and type check pass. Context: a global limit last quarter throttled our internal jobs, so scope it per user."
- SOP vs goal (Eric Tech): exact ordered steps when you already know how (invoices, releases); otherwise a goal brief
  that also grants freedom to change the plan, permission to find more tools, where the result goes, and restates
  the goal in one line. Don't type it all - have Claude interview you, then show a plan before starting.

- Visual match bar (Leon Lin via AI Labs): "match the references 99.9%" - unreachable on purpose so the agent doesn't
  stop when the page first works. Agents overrate themselves: tell it your score ("you say 90, I say 60-70"); Cook
  stores this as a calibration offset (skill-cook). AI Labs' single test: a 99% request reached ~66% (a mouse-following
  3D head was not reproduced).

## When to use / not
- Use: long autonomous runs, one-shot builds, anything you will not babysit.
- Not: exploratory work where you don't yet know the goal - interview or prototype first.
- Anti-pattern: open "show off what you can do" requests (#50, #11, #20) - same request, very different results;
  the more open the request, the bigger the variance.

## Pros / Cons
- Pros: model knows tie-breaks and when to stop; fewer runaway loops; cheaper effort level works.
- Cons: writing the spec is the real work; wrong numbers get faithfully optimised.

## vs alternatives
- strat-interview-driven-spec: let Claude ask you questions to produce the spec; use when requirements are fuzzy.
- strat-reference-image-first-build: an image replaces most visual spec text.

## Notes
- Enforce DONE WHEN mechanically with `/goal <condition>` (feat-loop-goal) instead of trusting the model to stop.
- A creator's claim "the age of prompt engineering is basically over" (#4) is contradicted by the counts above, and
  that one-paragraph FPS continued an earlier conversation.
- Website variant (Metics Media): what you're building + location / business + audience / sections in order + a
  "we don't need" line / mood + 3 named colours / the one goal (which button matters) / assets you have and don't /
  "simple static HTML and CSS" / "ask me questions first" (renders as choice cards in Desktop).

## Sources
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16: 50 top X works made with Fable 5.2, prompts and repos analysed;
  template 2-2 [09:02], technique ranking [23:50], prompt anatomy #39/#35 [25:12]-[25:43], bonus [25:43], limits [26:14])
- https://www.youtube.com/watch?v=dSBMdZtIsnk (Metics Media, 2026-11-20; [06:00]-[10:05])
- https://www.youtube.com/watch?v=O7DN7V65F4k (Maddy Zhang 2026-12-06, Anthropic paid partnership; brief [03:24]-[04:45])
- https://www.youtube.com/watch?v=Jz4QT0vH-MU (Eric Tech 2026-11-22; SOP vs goal, 7-part brief [02:28]-[03:25])
- https://www.youtube.com/watch?v=-bv2xKQzZio (AI LABS 2026-11-12; numeric bar + calibration [04:58]-[06:33])
