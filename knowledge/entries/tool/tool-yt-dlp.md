---
id: tool-yt-dlp
type: tool
title: yt-dlp - video/audio/subtitle downloader
summary: "De-facto CLI to download video, audio, subtitles and metadata from YouTube and 1000+ sites; base layer for video parsing pipelines."
keywords: [youtube download, download video, extract subtitles, extract audio, yt-dlp, download youtube, download subtitles, mp3 from youtube, video with subtitles, download this video, save video, save offline, video downloader, rip audio]
tags:
  activity: [video-parsing, research]
  object: [youtube, instagram]
  technique: [cli]
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/yt-dlp/yt-dlp
install: "winget install yt-dlp.yt-dlp (or pip install -U yt-dlp)"
signals: {stars: 214455, last_commit: 2026-12-09, official: no}
last_verified: 2026-12-13
---
## What
`yt-dlp --write-auto-subs --skip-download URL` for captions, `-x --audio-format mp3` for audio, `--dump-json` for
metadata; supports playlists, channels, Instagram/TikTok public posts; needs ffmpeg for merging.

## When to use / not
- Use as the fetch step: subtitles first, audio -> Whisper when no captions, frames via ffmpeg for visual content.
- Skills such as skill-youtube-watch and skill-youtube-full already wrap this kind of pipeline - check them first.

## Pros / Cons
- + Robust, frequently updated against site changes, free, local.
- - Downloading may violate platform ToS/copyright; YouTube may require cookies/PO tokens and, since late 2025, an external JavaScript runtime (Deno recommended); update often.

## vs alternatives
- mcp-youtube-transcript: captions only via MCP; prefer for quick text when captions exist.
- tool-faster-whisper: transcribes the audio yt-dlp fetches; complementary.

## Sources
- https://github.com/yt-dlp/yt-dlp
- https://gigazine.net/gsc_news/en/20250925-yt-dlp-deno-javascript-runtime (GIGAZINE, 2025-09-25; YouTube downloads move to a JavaScript-based extractor that needs Deno, Node.js or Bun)
