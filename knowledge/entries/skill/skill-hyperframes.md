---
id: skill-hyperframes
type: skill
title: HyperFrames (HeyGen) video creation skills
summary: "Official HeyGen skills to create and edit videos with code: write HTML compositions, animate, add audio, render MP4 via the hyperframes CLI."
keywords: [video editing, short form, motion graphics, generate video, slide video, hyperframes, heygen, html video, video with code, animated video, render mp4, animate text, code based video, explainer video, promo video]
tags:
  activity: [video-production, sns-management]
  object: [youtube, instagram]
  technique: []
status: active
alternatives: [skill-remotion-best-practices]
related: [strat-video-production-pipeline]
implements: [strat-staged-claude-video-edit]
superseded_by: none
source_url: https://github.com/heygen-com/hyperframes
install: "npx skills add heygen-com/hyperframes"
signals: {stars: 98303, last_commit: 2026-12-10, installs: 1900000, official: yes}
last_verified: 2026-12-11
---
## What
Open-source "HTML in, MP4 out" video framework. Skills: hyperframes, hyperframes-cli, hyperframes-animation,
-keyframes, -audio, media-use, slideshow, figma import, remotion-to-hyperframes. Edits your own footage too.

## When to use / not
- Use: explainer videos, Reels/Shorts, product demos, slide-to-video, motion graphics from Claude Code.
- Not: generative AI footage (text-to-video models) - different tool class.

## vs alternatives
- skill-remotion-best-practices: React-based Remotion; prefer if you already know React/Remotion or need its ecosystem (Remotion has a commercial license for companies).

## Notes
Installs a CLI and headless Chrome renderer; some features push HeyGen cloud/Studio. Several skills.sh top-10 slots are HyperFrames sub-skills (bundle install inflates counts).
Practitioner recipe (Korean channel making all its Shorts/long-form motion graphics this way): paste the whole
script, "make motion graphics for this script with HyperFrames"; set reference style (colours, fonts) and ratio
(9:16 / 16:9) once; preview in the browser, fix by timestamp ("change 3:03-3:06"); cut between your own footage.
Downside: slow render to video file (data point: a 6-second intro with one refinement round took ~3.5 min to
render to MP4 - start with short clips).
- Catalog hyperframes.heygen.com/catalog: transitions, cursors, camera effects, textures, captions with live previews;
  each installs as `npx hyperframes add <component>` and has "Copy agent request"; use it as vocabulary for notes.
  HyperFrames Studio (browser) and a desktop app exist. Companions: faster-whisper (word timings), Playwright (frame
  checks), ffmpeg (cut/join).
- Better than "render all, then fix by timestamp": lock rough cut + storyboard first and render each beat as its own
  clip so notes re-render one beat (strat-staged-claude-video-edit; 16-min 4K ~34 min -> 8.7 min with slices + GPU, one machine).

## Sources
- https://github.com/heygen-com/hyperframes ; https://skills.sh/
- https://www.youtube.com/watch?v=4vMut4ZEUoY (Onkeuteuri, 2026-12-08; [07:42]-[09:12])
- https://www.youtube.com/watch?v=XJILzLeuAfg (Eralnam / Boston Builder, 2026-11-25; influencer; 6-s intro render time [19:22]-[21:00])
- https://www.youtube.com/watch?v=EYzW3slyG24 (Chase AI, 2026-12-07; catalog [13:41]-[14:39], setup [04:10])
