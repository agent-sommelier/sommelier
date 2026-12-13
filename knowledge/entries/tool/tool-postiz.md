---
id: tool-postiz
type: tool
title: Postiz - open-source social media scheduler with agent/MCP access
summary: "Self-hostable scheduler for Instagram, TikTok, YouTube, X, LinkedIn and more via official APIs; Claude Code integration and plugin."
keywords: [postiz, social scheduling, social media management, instagram scheduling, multi posting, upload posts, schedule posts, cross posting, social media calendar, social media scheduler, open source scheduler, buffer alternative, auto publish, post to all platforms]
tags:
  activity: [sns-management, automation, writing]
  object: [instagram, youtube]
  technique: [mcp, plugin, scheduling, human-gate]
status: watch
alternatives: [tool-sns-automation-apis, tool-youtube-data-api]
superseded_by: none
source_url: https://github.com/gitroomhq/postiz-app
install: "/plugin install postiz@claude-plugins-official (or self-host via Docker)"
signals: {stars: 43494, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-13
---
## What
"Agentic social media scheduling tool": calendar, multi-channel posting, analytics, team approval; exposes an
MCP/agent interface (postiz.com/claude-code). Listed in both official and knowledge-work marketplaces.

## When to use / not
- Use to draft, schedule and cross-post content to several platforms with Claude.
- For deep Instagram-only analytics, the Graph API MCP gives more detail.

## Pros / Cons
- + Uses official platform APIs (lower ban risk), open source, self-host for data control.
- - Each platform still needs app approval/OAuth; hosted plan costs; posting = public action, confirm each.

## vs alternatives
- mcp-instagram-graph: Instagram-only, finer API access; prefer for insights/comments.
- tool-instagrapi: private API; avoid for real accounts.
- Ayrshare plugin / PostEverywhere: hosted unified social APIs (paid).
- tool-sns-automation-apis: hosted Blotato (posting + IG/FB comment-to-DM + analytics API), plus X/social data APIs.
- tool-youtube-data-api: Google's official upload/captions/thumbnail API; prefer when YouTube is the only target.

## Notes
- `watch`: no independent source found (December 2026); Anthropic's official marketplace lists the postiz plugin, which only shows it is listed.
- Publisher: third party (gitroomhq) | Access: your social accounts via OAuth, posts in your name | Main risk: a wrong or unreviewed post goes public; AGPL-3.0 licence.

## Sources
- https://github.com/gitroomhq/postiz-app
