---
id: strat-meeting-notes-action-items
type: strategy
title: "Meeting notes: transcript -> decisions, action items, open questions"
summary: "Get a transcript (connector or local Whisper), extract decisions, owners+due dates, open questions with timestamps; check, then share."
keywords: [meeting notes, meeting summary, action items, decisions, todo list, meeting recording, minutes, meeting minutes, follow-ups, todo from meeting, summarize a meeting, who does what, call transcript, zoom recording]
tags:
  activity: [communication, writing]
  object: [audio]
  technique: [prompting, verification, human-gate]
status: active
alternatives: []
superseded_by: none
source_url: https://claude.com/connectors/fireflies
signals: {official: no}
last_verified: 2026-12-11
---
## What
1. Transcript: from mcp-meeting-notes-connectors, or record and transcribe locally with tool-faster-whisper
   (large-v3 handles Korean), or paste the platform's own transcript.
2. One fixed template: summary (5 lines), decisions, action items (owner, due date, source timestamp), open
   questions, risks. Ask Claude to quote the transcript line for every decision and action item.
3. Verify: names, numbers and dates against the quoted lines; mark anything inferred as "(estimated)".
4. Share after a human read: Slack/email draft or the product-management plugin's stakeholder-update.

## When to use / not
- Use: recurring team meetings, interviews, client calls (with consent to record).
- Not: sensitive HR/legal calls through a third-party recorder without approval.

## Notes
- Long meetings: chunk by agenda item and merge; keep the transcript file, not just the summary.

## Sources
- https://claude.com/connectors/fireflies ; https://claude.com/connectors/granola (connector listings)
