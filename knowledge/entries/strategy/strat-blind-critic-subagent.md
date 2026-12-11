---
id: strat-blind-critic-subagent
type: strategy
title: Blind critic subagent - the builder never grades its own work
summary: A fresh subagent that sees only outputs (screenshots/renders + reference) returns numeric fixes until only minor issues remain.
keywords: [critic, screenshot verification, blind review, spot the fake, look real, gauntlet, blind critic, critic subagent, grade own work, fresh eyes, numeric fixes, compare to reference, second opinion, unbiased review, self grading bias]
tags:
  activity: [testing, design, creative-coding]
  object: [web-ui]
  technique: [subagent, verification]
status: active
alternatives: [strat-cross-model-review-codex, strat-writer-reviewer-simplify-pass, strat-verification-feedback-loop-browser, strat-custom-review-ui-batched-notes]
related: [strat-instrument-unperceivable-quality, strat-ground-in-real-data, strat-staged-claude-video-edit, strat-sns-card-news-pipeline, strat-korean-translation-localization]
superseded_by: none
source_url: https://youtu.be/5xOdW1uoqLg
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Self-review is biased: the agent that wrote the code "knows" what it meant. Use a critic with no shared context.
1. Prompt: "Send me screenshots while you build. Use a subagent to critique them." (the two core sentences of #37).
2. Critic brief: sees ONLY the rendered output (and a real reference photo if any), never code or reasoning.
3. Critic returns concrete numeric fixes ("window 30 cm too wide", "sun 10 deg too high"); builder applies them.
4. End condition: loop until the critic reports nothing above "minor". Spawn a fresh critic each round.
In #37 (1950s house, 1,674 objects) the model itself chose one critic subagent per room: build -> screenshot ->
critique -> fix.
Fill-in templates from the video:
- "Take screenshots while you build. Have a subagent that does not see the code critique only the screen, and fix
  until only minor issues remain." (template 2-1, from #37/#39)
- "After each room, send the render and real photos to a fresh critic that has never seen the work. Fixes as
  numbers, at most five." (template 5-1, #9 floor plan -> 3D house; its prompt: "the builder never grades its own work")
Variant "gauntlet / spot the real" (#8 NYC open world, one-line key instruction "use a gauntlet loop"):
1. build a few blocks  2. place the render beside a real photo  3. a blindfolded subagent picks which is real
4. fix whatever gave the fake away first, repeat. Ask "is it indistinguishable from real", not "does it look good".
Creator tips: if the loop stalls, start a fresh run; start from a few blocks, not the whole city; after release an
in-game feedback key (B) fed 5 updates in one day.
Video example (Chase AI, Dec 2026): "Have a fresh subagent that didn't build it check the rendered frames" - one frame
per beat (overlapping text, misplaced underlines); failures show as CHECKS in the review player and block Approve
(strat-staged-claude-video-edit, strat-custom-review-ui-batched-notes).
Score-bar variant (Leon Lin via AI Labs): "the agent that built a design is the worst judge of it" - fresh-context
judges with a pass score (e.g. 9.2/10, or Cook's >=9 per axis with references rated ~8.5), loop until reached;
optionally a different vendor as judge (GPT judging Opus 5.5 via Codex or a separate terminal session,
strat-cross-model-review-codex). Packaged as skill-cook.

## When to use / not
- Use: visual/3D/UI work, documents, anything judged by look or feel; long unattended runs.
- Not: things a script can check exactly (use tests/measurements instead - cheaper and deterministic).

## Pros / Cons
- Pros: removes self-grading bias; converts taste into actionable deltas; clear stop condition.
- Cons: extra tokens per round; critic can nitpick forever without a "minor" threshold; still can't hear audio.

## vs alternatives
- strat-cross-model-review-codex: different model as reviewer; best for code diffs.
- strat-writer-reviewer-simplify-pass: same-model code review in fresh context.
- strat-verification-feedback-loop-browser: the builder itself checks in a browser; cheaper, less objective.

## Notes
- Cap fixes per round (max 5) so the critic does not drown the builder; the critic still misses factual errors
  (viewers spotted ~30 cm wall errors in #9) - pair with real data (strat-ground-in-real-data).

## Sources
- research/videos/5xOdW1uoqLg-cases.md (per-case audit of the same video, 2026-12-11: #37, #39, #9, #8 card details)
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16: 50 top X works made with Fable 5.2, prompts and repos analysed;
  #37 [06:06], template 2-1 [09:02], #9 and #8 [18:47]-[19:41], template 5 [22:50])
- https://www.youtube.com/watch?v=EYzW3slyG24 (Chase AI, 2026-12-07; builder/checker [11:58]-[12:23])
- https://www.youtube.com/watch?v=-bv2xKQzZio (AI LABS, 2026-11-12; score-bar judges [11:50]-[12:51])
