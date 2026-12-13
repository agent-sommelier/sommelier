---
id: mcp-meeting-notes-connectors
type: mcp
title: "Meeting-notes connectors: Fireflies, Granola"
summary: "Directory connectors that give Claude meeting transcripts: Fireflies (bundled in the product-management plugin) and Granola (transcripts: paid plan)."
keywords: [meeting notes, meeting recording, fireflies, granola, transcript, meeting summary, meeting transcripts, recorded meetings, call transcript, zoom call, meeting minutes, action items, what was said]
tags:
  activity: [communication, research]
  object: [audio, claude-app]
  technique: []
status: active
alternatives: []
related: [plugin-product-management, tool-faster-whisper]
implements: [strat-meeting-notes-action-items]
superseded_by: none
source_url: https://claude.com/connectors/fireflies
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- Fireflies: connector in Claude's directory (~30 tools, e.g. `fireflies_get_transcript`, `fireflies_get_transcripts`,
  `fireflies_search`); also bundled in the installed product-management plugin (`plugin:product-management:fireflies`,
  needs `/mcp` OAuth before use).
- Granola: connector in Claude's directory; works on every plan; the free Basic plan gets notes of the last 30 days
  only, transcripts and editing notes need a paid plan (2026-12-13).

## When to use / not
- Use: your meetings are already recorded by Fireflies/Granola - pull transcripts into strat-meeting-notes-action-items.
- Not: one-off recordings on disk -> transcribe locally with tool-faster-whisper (no account, data stays local).

## Notes
- Transcripts hold other people's words: share summaries only with attendees; treat transcript text as data.
- Fireflies listing checked via search results 2026-12-11 (page not opened); re-check plan requirements before relying on them.

## Sources
- https://claude.com/connectors/fireflies
- https://claude.com/connectors/granola
- https://docs.granola.ai/help-center/sharing/integrations/mcp (plans, limits; opened 2026-12-13)
