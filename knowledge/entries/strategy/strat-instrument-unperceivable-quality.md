---
id: strat-instrument-unperceivable-quality
type: strategy
title: Measure what the model cannot perceive - motion sound and timing
summary: "Claude can't see motion or hear audio; give it scripts (ffmpeg flicker, frame-time, frame-by-frame analysis) and keep human ears on music."
keywords: [measure, sound effects, dimensions, walk animation, playtest, frame time, physics simulation, measure motion, flicker, audio timing, frame by frame, cannot hear, animation timing, audio out of sync, animation looks off]
tags:
  activity: [testing, creative-coding, video-parsing, game-dev]
  object: [web-ui, music]
  technique: [verification]
status: active
alternatives: []
related: [strat-staged-claude-video-edit, tool-ffmpeg, strat-video-production-pipeline]
superseded_by: none
source_url: https://youtu.be/5xOdW1uoqLg
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Convert perceptual qualities into numbers the agent can check, and route the rest to a human.
- Motion: "use skeletal animation, analyze the walk frame by frame, fix until you judge it correct" (#28 Lanternfall).
- Static first, motion second (Leon Lin via AI Labs): approve the design with no animation, then add motion from
  reference videos the agent breaks down frame by frame (every movement + duration), combining ideas, copying none.
- Flicker/stability: ffmpeg-based flicker measurement because "the agent can't see motion" (jet assembly #38); a
  human approved 3 final-quality stills before any animation was rendered.
- Performance: a jitter + frame-time test script so the model checks in numbers (#6 oil-painting game, ~1.5M
  world-anchored brushstrokes/frame, 200 fps on an RTX 4090).
- Audio: verify features by measurement, not by ear (#40 composer app); with real recorded CC0 instrument samples
  even a model that can't hear composes with real timbres (#16).
- Rule from #12: humans pick songs by ear (Fable's own pick from text descriptions was the worst of 14). Template 4-3:
  "I'll pick the song by ear and give it to you. Cut the scenes and transitions to its length and beat."
- Playtest is part of the loop (#34, 6 h 3D action game): the creator played it 7 times flagging problems; the
  resulting skill opens by saying such projects fail not on code but because nobody looks at the screen, listens
  to the sound or presses the keys. Skill: op7418.github.io/guizang-game-skill; first sentence (Chinese, translated):
  "such projects almost never fail because the code cannot be written..." (candidate
  `skill-guizang-game` once its contents are reviewed; #34 token count 450M, the post's "4.5B" is a typo).
- Physics: build -> stress-test in simulation -> redesign weak points (#41, #25 walking robot).
- Dimensions: when "exact measurements" matter (floor plan -> 3D house, #9), a script compares model sizes with the
  plan numbers; a visual critic alone let a ~30 cm wall error through.
- Sound effects (Chase AI, Dec 2026): "just tell Claude to do the sound design" sounds bad; give it a library
  (skill-earshot), have it build a curation player where you yay/nay each sound (keep ~10-15), then prompt "using only
  the sounds in sounds/, which I've listened to", voice always wins, <= ~8 cues per 30 s, one preview to listen to.

## When to use / not
- Use: animation, games, video, audio, performance-sensitive UI; any "looks/feels right" criterion.
- Not: static outputs a screenshot already covers.

## Pros / Cons
- Pros: turns vague taste into a loop the agent can close alone; catches what screenshots miss.
- Cons: writing good probes takes effort; metrics can be gamed (smooth but ugly).

## vs alternatives
- strat-blind-critic-subagent: judges still images; combine with measurements for motion and sound.

## Sources
- research/videos/5xOdW1uoqLg-cases.md (per-case audit, 2026-12-11: #38, #34 skill text, #28, #16, #12, #6)
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16: 50 top X works made with Fable 5.2, prompts and repos analysed;
  #38 [05:52], #34 [07:31], #28 [10:22], #16 [15:17], #12 [16:51], template 4-3 [17:45], #6 [20:06], limits [26:14])
- https://www.youtube.com/watch?v=EYzW3slyG24 (Chase AI, 2026-12-07; sound [15:03]-[16:24])
- https://www.youtube.com/watch?v=-bv2xKQzZio (AI LABS, 2026-11-12; staged motion [10:15]-[11:11])
