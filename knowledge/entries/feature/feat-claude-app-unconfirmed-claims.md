---
id: feat-claude-app-unconfirmed-claims
type: feature
title: Unconfirmed or inaccurate claims about claude.ai features (Nov 2026 video)
summary: "Fact-check log of a Nov 2026 video: claude.ai /slides and /design shortcuts, Opus 5.5 '25% more usage', chat auto-continue card unconfirmed."
keywords: [rumor, fact check, verify video claims, unfounded claims, unconfirmed, is this true, slides shortcut, design shortcut, auto continue, is that real, youtube claims, does it exist, fake feature, misleading video, does claude have]
tags:
  activity: [meta]
  object: [claude-app]
  technique: [release-tracking]
status: watch
alternatives: []
superseded_by: none
source_url: https://youtu.be/FXmf7Du3564
signals: {evidence: low, official: no}
last_verified: 2026-12-11
---
## What (checked against claude.com, support.claude.com, anthropic.com, code.claude.com on 2026-12-11)
- "/slides, /docs, /designs prefixes in claude.ai": only `/docs` (or Output > Docs) is documented for claude.ai;
  `/slides` and `/design` are documented in Claude Desktop / Claude Code.
- "Opus 5.5 gives ~25% more usage within the same limits": Anthropic says five-hour limits are "higher" on
  Pro/Max/Team and prices 20% lower than Opus 5; no percentage for usage.
- "Usage-limit card has 'continue automatically when the limit resets'": exists in Claude Code Desktop (Code tab
  session-limit card "Auto-continue when limits reset") and as a CLI setting (v2.1.234+); not found for claude.ai chat.
- "Cowork pushes only decisions to your phone": notifications come on completion and when input is needed.
- Confirmed by the same check (moved to proper entries): chat/Cowork merge, create surfaces, office apps, memory,
  Cowork scheduling, Duet/Finance/Meetings, Claude Code's account-email check (v2.1.317), session messaging.

## When to use / not
- Use: before repeating these claims to the user; re-check if Anthropic publishes them later.

## Sources
- https://youtu.be/FXmf7Du3564 (Honjaps, 2026-11-20; map [00:45], model slide [08:51], limit card [06:03])
- https://www.anthropic.com/claude-opus-5-5 ; https://code.claude.com/docs/en/errors
