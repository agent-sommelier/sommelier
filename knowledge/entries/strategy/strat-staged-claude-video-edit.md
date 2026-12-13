---
id: strat-staged-claude-video-edit
type: strategy
title: Staged Claude video edit - rough cut and storyboard approved before any render, per-beat clips
summary: "Gated video edit: audio rough cut + beat stills approved before render, one clip per beat so notes re-render one beat, sound last."
keywords: [video editing, video edit workflow, rough cut, cut editing, storyboard, rendering, motion graphics, claude video edit, beat sheet, re-render, edit my video, vlog edit, approve before render, too many revisions]
tags:
  activity: [video-production, sns-management]
  object: [youtube, instagram, audio]
  technique: [skill, verification, subagent]
status: active
alternatives: [strat-video-production-pipeline]
related: [tool-ffmpeg]
superseded_by: none
source_url: https://www.youtube.com/watch?v=EYzW3slyG24
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Never ask for "raw footage in, finished video out" in one go. Folder `raw/`, `references/`, `b-roll/`, `delivered/`.
0. Setup prompt: install Python, Node, ffmpeg, git, HyperFrames, Playwright, faster-whisper, "check that each one
   actually runs". Roles: HyperFrames motion graphics as code, faster-whisper word timings, Playwright frame
   screenshots, ffmpeg cut/crop/join.
1. Kickoff (one prompt): check the audio exists; rough cut removing dead air, retakes, filler, "checking each cut
   against the audio, not just the transcript"; open it in a player in the Browser pane; meanwhile storyboard
   motion graphics beat by beat tied to words; "Don't render anything until I've approved both."
2. Rough cut review: trim/split in a localhost cut page, check tight cuts and lip sync (clap test), Approve.
3. Storyboard: beats (~5 per minute) with timing, 2-3 stills, "you say / on screen"; notes per beat before rendering.
4. Build: "rendering every beat as its own clip so a change only re-renders that beat"; a fresh subagent "that
   didn't build it" checks rendered frames (strat-blind-critic-subagent); notes in a beat player
   (strat-custom-review-ui-batched-notes), applied on "go".
5. Sound last, from a library you listened to (skill-earshot, strat-instrument-unperceivable-quality).
6. Final render: ask Claude to check your hardware and research the render path (GPU encode, slices) first.
7. Save as a template ("template one", then "v2" after the next video's notes); keep several looks.

## When to use / not
- Use: talking-head YouTube/Shorts with motion graphics, any edit longer than a minute, repeated formats.
- Not: generative text-to-video; a 10-second clip where one render is cheap.

## Pros / Cons
- Pros: timing and look locked while cheap; per-beat clips make notes fast; 4K final = changed slices + join
  (creator: 16-min 4K render ~34 min -> 522 s after slices + GPU, one machine).
- Cons: more human checkpoints; the creator's `/claude-edit` skill and player are paid/closed - rebuild your own.

## vs alternatives
- skill-hyperframes / skill-remotion-best-practices: the rendering layer used inside this workflow.
- strat-small-to-large-staged-build: same gate-before-expensive-step principle in general form.
- strat-video-production-pipeline: the steps after the edit (Korean captions, narration, thumbnail, upload).

## Notes
- Without the hardware prompt Claude may render on CPU for hours despite a strong GPU.
- Variant posting (recolors/alt hooks as Instagram Trial Reels) is covered with its policy risk in
  strat-sns-self-improving-content-loop.

## Cases
- A different creator's short-form workflow also reviews the generated cut list (a TSV of start, end, shot size, label) before
  the final render, because fixing timestamps there is faster than re-editing; jump cuts can clip words and graphics can cover
  the speaker, so watch the full render (ChatPRD "How I AI" page; per-beat clips are not covered there).

## Sources
- https://www.chatprd.ai/how-i-ai/workflows/claude-code-short-form-video-editing (ChatPRD, workflow shown by Brooke Lacey; review the
  cut list before render, limits; undated page, publisher is a product company)
- https://www.youtube.com/watch?v=EYzW3slyG24 (Chase AI, 2026-12-07; sells the skill; workflow [01:32]-[03:53], setup
  [04:10], rough cut [06:16]-[08:30], storyboard [08:34]-[10:05], per-beat build [10:46]-[12:23], render numbers
  [11:17]-[11:58], sound [15:03]-[16:24], hardware [16:33]-[17:34], templates [17:41]-[18:27])
