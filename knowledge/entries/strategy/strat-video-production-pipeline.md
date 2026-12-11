---
id: strat-video-production-pipeline
type: strategy
title: "Video production after the edit: Korean captions, narration, thumbnail, upload"
summary: "Gated: whisper SRT -> Claude fixes terms via glossary -> human check -> burn/upload captions; TTS narration; HTML thumbnail; private upload."
keywords: [video production, subtitles, burn in subtitles, korean subtitles, narration, youtube upload, narration script, youtube thumbnail, youtube shorts, srt captions, subtitle file, add captions, auto subtitles, finish my video, video glossary]
tags:
  activity: [video-production, sns-management, translation]
  object: [youtube, instagram, audio, korean]
  technique: [verification, human-gate, cli]
status: active
alternatives: []
related: [strat-video-to-notes-transcript-frames]
superseded_by: none
source_url: https://ffmpeg.org/ffmpeg-filters.html#subtitles-1
signals: {official: no}
last_verified: 2026-12-11
---
## What
Steps after the cut (strat-staged-claude-video-edit covers the edit itself); each ends with a check before the next.
1. Captions (Korean): tool-faster-whisper `large-v3`, `language="ko"`, word timestamps -> SRT. Claude corrects only
   text (terms from a `glossary.md`, spacing, numbers), never timecodes; a script diffs cue count/times before vs after.
   Human skims the SRT. YouTube: upload as soft captions (`captions.insert` or Studio; searchable, toggleable).
   Shorts/Reels: burn in with tool-ffmpeg (`subtitles=` + Korean font) or Remotion captions for styled word-by-word.
2. Narration (optional): script -> mcp-elevenlabs TTS -> ffmpeg `loudnorm` to about -14 LUFS -> listen once.
3. Thumbnail: 1280x720 HTML/CSS template (big Korean text, face/frame from `ffmpeg -ss`), render PNG with a Playwright
   screenshot, or design in mcp-canva; 16:9, min width 640 px (YouTube recommends up to 3840x2160; file limit 50 MB as of 2026-12); compare 2-3 variants side by side.
4. Upload: tool-youtube-data-api as `private`/`publishAt` with title, description, chapters, captions, thumbnail; a
   human flips it public (or tool-postiz for multi-network).

## When to use / not
- Use: recurring YouTube/Shorts/Reels output where captions and upload are the repetitive part.
- Not: one video a month - YouTube Studio auto-captions + manual upload may be cheaper than setting up OAuth.

## Pros / Cons
- + Each step is checkable (cue diff, LUFS number, image preview); Korean term errors fixed once in the glossary.
- - Setup cost (Google Cloud OAuth, ElevenLabs credits, fonts on Windows).

## vs alternatives
- strat-staged-claude-video-edit: the edit stage (rough cut, review players); run it first, then this.

## Sources
- https://ffmpeg.org/ffmpeg-filters.html ; https://developers.google.com/youtube/v3/docs ; https://elevenlabs.io/docs/eleven-agents/operate/hosted-mcp
- https://support.google.com/youtube/answer/72431 (custom thumbnail: min width 640 px, up to 3840x2160, 50 MB; checked 2026-12-11)
