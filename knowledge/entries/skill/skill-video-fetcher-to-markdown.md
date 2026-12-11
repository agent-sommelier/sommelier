---
id: skill-video-fetcher-to-markdown
type: skill
title: video-fetcher-to-markdown (JimmySadek)
summary: "Turns YouTube, Instagram, TikTok and X video links into Obsidian-ready Markdown notes: captions or local Whisper, frames, timestamps."
keywords: [video notes, youtube summary, instagram reels, tiktok, obsidian, extract subtitles, video to markdown, tiktok video, instagram reel notes, x video, video to obsidian, transcribe video, notes from video, reel transcript]
tags:
  activity: [video-parsing, writing]
  object: [youtube, instagram, social-media, obsidian]
  technique: []
status: watch
alternatives: [skill-youtube-watch, skill-youtube-full]
superseded_by: none
source_url: https://github.com/JimmySadek/video-fetcher-to-markdown
install: "npx skills add JimmySadek/video-fetcher-to-markdown"
signals: {stars: 552, last_commit: 2026-12-07, official: no}
last_verified: 2026-12-11
---
## What
Portable skill using yt-dlp + optional local Whisper + frame grabs; writes one markdown note per video with
metadata and timestamped transcript.

## When to use / not
- Use: Instagram Reels / TikTok / X videos (youtube-watch and youtube-full are YouTube-only); building a notes vault.
- Not: when skill-youtube-watch is available for YouTube.

## vs alternatives
- skill-youtube-watch: deeper (scene-change frames, contact sheets, live streams), local-only; prefer for YouTube.
- skill-youtube-full: API search and channel browsing; prefer for discovery.

## Notes
`watch`: small but active and the only credible multi-platform option found. Uses a Python venv; respects platform ToS at your risk.

## Sources
- https://github.com/JimmySadek/video-fetcher-to-markdown ; https://github.com/VoltAgent/awesome-agent-skills
