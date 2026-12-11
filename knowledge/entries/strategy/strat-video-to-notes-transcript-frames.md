---
id: strat-video-to-notes-transcript-frames
type: strategy
title: Read videos completely - transcript plus scene-change frames
summary: "Read a video as transcript + scene-change screenshots so slides, code and on-screen numbers are not missed; then summarise or extract."
keywords: [read video, youtube summary, subtitles, screenshots, parse video, video notes, lecture notes, notes from video, slides in video, scene change frames, on-screen text, summarize lecture, video to notes, understand video]
tags:
  activity: [video-parsing, research]
  object: [youtube, knowledge-base]
  technique: [skill]
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/ykdojo/claude-code-tips
signals: {evidence: low, official: no}
last_verified: 2026-12-11
---
## What
Transcript-only summaries miss what is shown but not said (prompts on screen, charts, prices, code).
1. Get the transcript: uploaded captions (yt-dlp), YouTube "Show transcript" + select-all paste (ykdojo tip 10), or
   local Whisper when there are none (tip 29).
2. Grab frames at scene changes (ffmpeg scene detection) plus a floor of one per ~30 s; make 3x3 contact sheets.
3. Claude reads transcript + contact sheets, opens individual frames where the screen carries extra info, cites times.
4. Output: notes, strategy entries, quotes with timestamps, or repurposed content.
- Locally packaged as the `youtube-watch` skill (yt-dlp + faster-whisper + ffmpeg); used to build this ontology's
  video-derived entries from https://youtu.be/5xOdW1uoqLg (on-screen prompt anatomy only visible in frames).

## When to use / not
- Use: tutorials, talks, slide-heavy videos, product demos, non-captioned videos.
- Not: when a transcript is enough (cheaper); copyrighted content you intend to republish verbatim.

## Pros / Cons
- Pros: complete capture incl. on-screen text; works without captions; timestamps for verification.
- Cons: frames cost image tokens; Whisper misspells names; sub-second screens can be missed.

## Notes
- Scene detection misses fade-in slides: reading 5xOdW1uoqLg, 3 of 5 template slides landed on black fade frames.
  Fix: also sample a frame a few seconds after each chapter/slide start plus the floor interval, and check
  frames for near-black. Re-grab an exact moment without downloading:
  `ffmpeg -ss <t> -i "$(yt-dlp -g -f bestvideo <url>)" -frames:v 1 t.jpg`.

## Sources
- https://github.com/ykdojo/claude-code-tips (tips 10, 29)
- https://youtu.be/5xOdW1uoqLg (worked example; fade-in template slides at [04:30], [13:13], [17:45] needed re-grabs)
