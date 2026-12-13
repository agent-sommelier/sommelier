---
id: skill-youtube-watch
type: skill
title: youtube-watch (local custom skill)
summary: "Reads a YouTube video or live stream completely without API key: captions or local GPU Whisper transcript plus scene-change screenshots."
keywords: [youtube, watch video, video summary, no captions, podcast, live stream, screenshots, youtube-watch, youtube link, scene screenshots, whisper transcript, summarize this video, video transcript, what video says, youtube summary]
tags:
  activity: [video-parsing, research]
  object: [youtube]
  technique: []
status: watch
alternatives: [tool-yt-dlp]
implements: [strat-video-to-notes-transcript-frames]
superseded_by: none
signals: {official: no}
last_verified: 2026-12-11
---
## What
`yt_watch.py <URL>`: yt-dlp download, transcript from uploaded captions or faster-whisper (large-v3 on a local
GPU if available), ffmpeg scene detection -> frames + 3x3 contact sheets, and an `index.md` timeline interleaving
transcript lines with frame markers. Handles live streams from start to now (`--live-record` fallback).

## Local status
Installs to `~/.claude/skills/youtube-watch`, with a separate tooling folder (Python venv + ffmpeg).
No public upstream found: appears to be a locally authored skill (hard-coded local paths).

## When to use / not
- Use: summarizing/analysing one video where slides, code or demos on screen matter; videos with no captions; Korean audio.
- Not: searching YouTube or browsing channels -> youtube-full.

## vs alternatives
- tool-yt-dlp: the downloader this skill wraps; use directly for raw downloads.
- mcp-youtube-transcript: captions-only via MCP; fails on videos without captions.
- skill-youtube-full: API-based search + transcripts, fast, no GPU; prefer for discovery and bulk transcripts.
- skill-video-fetcher-to-markdown: similar captions/Whisper/frames pipeline, portable, multi-platform, Obsidian output.

## Notes
Takes minutes per video (download + Whisper); run in background. Reading every frame/contact sheet is image-token heavy.
Members-only videos need `--cookies`.

`watch`: no independent source found; locally authored, no public upstream (December 2026). Its parts are public.

## Sources
- ~/.claude/skills/youtube-watch/SKILL.md (local install)
- https://github.com/yt-dlp/yt-dlp (downloader it wraps; maintained, pushed 2026-12-13)
- https://github.com/SYSTRAN/faster-whisper (speech-to-text it uses; states up to 4x faster than openai/whisper, NVIDIA GPU needs CUDA 12 + cuDNN 9, CPU works)
