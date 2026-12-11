---
id: mcp-youtube-transcript
type: mcp
title: YouTube Transcript MCP (jkawamoto and similar)
summary: "Lightweight MCP that fetches YouTube captions/transcripts (with timestamps) by URL so Claude can summarize or quote videos."
keywords: [youtube, subtitles, transcript, video summary, captions, youtube transcript, youtube captions, get transcript, transcript from url, summarize youtube video, transcript timestamps, video text, quote video, youtube link summary]
tags:
  activity: [video-parsing, research]
  object: [youtube]
  technique: []
status: active
alternatives: [tool-yt-dlp, tool-faster-whisper, skill-youtube-full, skill-youtube-watch]
superseded_by: none
source_url: https://github.com/jkawamoto/mcp-youtube-transcript
install: "claude mcp add youtube-transcript -- uvx --from git+https://github.com/jkawamoto/mcp-youtube-transcript mcp-youtube-transcript"
signals: {stars: 508, last_commit: 2026-12-05, official: no}
last_verified: 2026-12-11
---
## What
Single-purpose servers that read existing captions (manual or auto) via YouTube's timedtext endpoints. Peers:
kimtaeyoon83/mcp-server-youtube-transcript (612 stars), anaisbetts/mcp-youtube (uses yt-dlp).

## When to use / not
- Use for quick summaries/quotes of videos that have captions.
- Fails on videos without captions and misses on-screen content; then use yt-dlp + Whisper (local skills such as skill-youtube-watch do that).

## Pros / Cons
- + Tiny tool surface, no API key.
- - Unofficial endpoints break when YouTube changes; IP rate-limits/blocks; long transcripts are big context.

## vs alternatives
- tool-yt-dlp: downloads subs/audio/video robustly; prefer for batch or no-caption cases.
- tool-faster-whisper: local speech-to-text; prefer when captions are missing or wrong.

## Notes
- Downloading content may violate YouTube ToS; personal analysis use only.

## Sources
- https://github.com/jkawamoto/mcp-youtube-transcript ; https://github.com/kimtaeyoon83/mcp-server-youtube-transcript
