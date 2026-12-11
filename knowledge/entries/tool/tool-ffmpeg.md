---
id: tool-ffmpeg
type: tool
title: ffmpeg (+ auto-editor) - the video/audio CLI Claude drives
summary: "De-facto CLI for cut/concat, loudness normalize, subtitle burn-in, crop to 9:16, frame/thumbnail grabs; auto-editor adds silence cuts."
keywords: [ffmpeg, video editing, burn subtitles, merge subtitles, cut editing, remove silence, vertical video, volume, cut video, trim video, normalize audio, auto-editor, convert video, compress video, video to mp3]
tags:
  activity: [video-production, automation]
  object: [youtube, instagram, audio]
  technique: [cli]
status: active
related: [tool-yt-dlp]
implements: [strat-video-production-pipeline]
superseded_by: none
source_url: https://ffmpeg.org/documentation.html
install: "winget install Gyan.FFmpeg (Windows); pip install auto-editor"
signals: {stars: 69204, last_commit: 2026-12-11, official: yes}
last_verified: 2026-12-11
---
## What
Recipes Claude can run (ask it to print the command first, then run on a copy):
- Cut without re-encode: `ffmpeg -ss 00:01:00 -to 00:02:30 -i in.mp4 -c copy out.mp4` (cuts snap to keyframes; drop `-c copy` for frame-exact).
- Concat: list file of `file 'a.mp4'` lines -> `ffmpeg -f concat -safe 0 -i list.txt -c copy out.mp4`.
- Loudness: `-af loudnorm=I=-14:TP=-1.5:LRA=11` (streaming platforms normalize near -14 LUFS).
- Burn captions: `-vf "subtitles=subs.srt:fontsdir=fonts:force_style='FontName=Pretendard,FontSize=22,Outline=2'"`.
- 9:16 for Shorts/Reels: `-vf "crop=ih*9/16:ih,scale=1080:1920"`.
- Frames for review/thumbnails: `-vf fps=1 f/%04d.png`, scene changes `-vf "select='gt(scene,0.3)'" -vsync vfr`, one still `-ss 12 -frames:v 1 t.png`.
- auto-editor (WyattBlue, 6.4k stars, Unlicense): `auto-editor in.mp4 --margin 0.2sec` removes silent parts by loudness; can export an XML timeline for Premiere/Resolve/FCP.

## When to use / not
- Use: every local cut/encode/caption/audio step; checks Claude cannot do by eye (strat-instrument-unperceivable-quality).
- Not: animated graphics or templated edits from code - skill-remotion-best-practices / skill-hyperframes.

## Notes
- Windows: in `subtitles=` paths the drive colon must be escaped (`C\:/...`); simplest is to `cd` into the folder and
  use a relative path. Hangul captions need a Korean font installed or a `fontsdir` with Pretendard/Noto Sans KR.
- Keep originals; write outputs to a new file name (no in-place edits).

## Sources
- https://ffmpeg.org/ffmpeg-filters.html (subtitles, loudnorm, select) ; https://github.com/WyattBlue/auto-editor
