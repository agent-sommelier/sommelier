---
id: skill-youtube-full
type: skill
title: youtube-full (TranscriptAPI / ZeroPointRepo)
summary: "YouTube toolkit via TranscriptAPI.com: transcripts, video/channel search, channel browsing, playlists; needs API key."
keywords: [youtube, youtube transcript, extract transcript, youtube search, channel analysis, video summary, youtube-full, transcriptapi, search youtube, youtube channel, playlist, creator lookup, what a video says, find youtube videos, video captions]
tags:
  activity: [video-parsing, research]
  object: [youtube]
  technique: []
status: active
alternatives: [skill-youtube-watch]
implements: [strat-video-to-notes-transcript-frames]
superseded_by: none
source_url: https://github.com/ZeroPointRepo/youtube-skills
install: "npx skills add ZeroPointRepo/youtube-skills --skill youtube-full"
signals: {stars: 1265, last_commit: 2026-11-03, official: no}
last_verified: 2026-12-11
---
## What
Plain HTTP calls to transcriptapi.com (v2): transcript (1 credit), search videos/channels, channel latest
uploads, playlist items, search within a channel. No local dependencies. Same repo has narrower skills
(transcript, youtube-search, youtube-channels, youtube-playlist...).

## Local status
Installs to `~/.claude/skills/youtube-full` (v1.6.2 checked).

## When to use / not
- Use: discovery (search, channels, playlists) and fast text-only transcripts of many videos.
- Not: videos without captions, or when on-screen content (slides, code) matters -> youtube-watch.

## vs alternatives
- mcp-youtube-transcript: MCP server for transcripts only; prefer if you want a connector instead of a skill.
- skill-youtube-watch: local yt-dlp + Whisper + scene screenshots, no key, reads one video completely; prefer for deep single-video analysis.
- skill-video-fetcher-to-markdown: multi-platform (Instagram, TikTok, X) to Obsidian notes; prefer for note-taking.

## Notes
Requires `TRANSCRIPT_API_KEY` (free 100 credits, then paid). Requests go to a third-party service. Vendor-made
skill (TranscriptAPI), so it promotes its own API.

## Sources
- https://github.com/ZeroPointRepo/youtube-skills ; https://transcriptapi.com
