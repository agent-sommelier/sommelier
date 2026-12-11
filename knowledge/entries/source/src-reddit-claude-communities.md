---
id: src-reddit-claude-communities
type: source
title: Reddit r/ClaudeAI and r/ClaudeCode top posts
summary: Largest practitioner forums for Claude Code tips and workflows; check weekly top posts for new patterns and broken practices.
keywords: [reddit, community, claude code tips, user reviews, trends, claudeai subreddit, claudecode subreddit, claude subreddit, community tips, user experiences, claude forum, what others use, popular workflows]
tags:
  activity: [meta, research]
  object: [claude-code]
  technique: [prompting, subagent]
status: active
alternatives: [src-ykdojo-claude-code-tips, src-youtube-boss-only-talks]
superseded_by: none
source_url: https://www.reddit.com/r/ClaudeCode/top/?t=week
signals: {official: no}
last_verified: 2026-12-11
---
## What
- r/ClaudeCode (Claude Code-specific) and r/ClaudeAI (all Claude products) - where tips like "/clear between
  tasks", "CLAUDE.md < 200 lines", interview-spec and Ralph loops spread and get stress-tested.
- Creator/staff posts (Boris Cherny, Thariq) occasionally appear and get thousands of upvotes.

## How to re-check
- Weekly: `top/?t=week` on both subs; flair "Tips"/"Workflow"/"Showcase". Note repeated tips (>=2 independent
  posts) as evidence upgrades; complaints about a practice breaking -> candidate `deprecated`.
- Reddit blocks many bots; use old.reddit.com or the `.json` endpoints, or a reddit-fetch skill (ykdojo `/dx:reddit-fetch`).

## Trust
- High volume, mixed quality; screenshots of "10x" claims are common. Corroborate with a blog/repo before `active`.

## Sources
- https://www.reddit.com/r/ClaudeCode/
- https://www.reddit.com/r/ClaudeAI/
- https://www.morphllm.com/claude-code-reddit (2026 digest of what Reddit converged on)
