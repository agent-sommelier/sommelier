---
id: tool-youtube-data-api
type: tool
title: YouTube Data API v3 (official upload, metadata, captions, thumbnails)
summary: "Google's official API to upload videos, set titles/descriptions, captions and custom thumbnails on your own channel; OAuth, quota-limited."
keywords: [youtube upload, youtube api, upload video, auto upload, set thumbnail, upload captions, youtube, youtube data api, video title description, publish to youtube, update video title, private upload, my youtube channel]
tags:
  activity: [video-production, automation, sns-management]
  object: [youtube]
  technique: [cli, human-gate]
status: active
alternatives: []
implements: [strat-video-production-pipeline]
superseded_by: none
source_url: https://developers.google.com/youtube/v3/docs/videos/insert
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- `videos.insert` (resumable upload; scope `youtube.upload`): 1 unit from a dedicated Video Uploads quota bucket,
  default 100 uploads/day and 100/minute per project (page checked 2026-12-11).
- `captions.insert` uploads SRT/VTT tracks (soft captions per language); `thumbnails.set` sets a custom thumbnail
  (channel must be allowed custom thumbnails); `videos.update` edits title/description/tags/privacy/publishAt.
- Own-channel stats come from the separate YouTube Analytics API.
- Claude writes a small Python script (google-api-python-client + OAuth desktop client); you create the Cloud
  project, consent screen and sign in yourself.

## When to use / not
- Use: scripted uploads from a production pipeline, bulk caption/thumbnail updates, scheduled publishing (`publishAt`).
- Not: cross-posting one asset to many networks - tool-postiz.

## vs alternatives
- tool-postiz: self-hosted multi-network scheduler with an MCP; prefer when YouTube is one of several targets.

## Notes
- Upload as `private` (or `publishAt`) and publish after a human look - public posting is a human-gate action.
- Check Google's API Services audit/compliance requirements for your project before relying on public uploads.
- Keep the OAuth client secret and token files out of the repo (strat-secrets-handling).

## Sources
- https://developers.google.com/youtube/v3/docs/videos/insert ; https://developers.google.com/youtube/v3/docs/captions/insert ; https://developers.google.com/youtube/v3/docs/thumbnails/set
