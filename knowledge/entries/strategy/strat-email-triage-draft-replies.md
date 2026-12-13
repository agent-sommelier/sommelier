---
id: strat-email-triage-draft-replies
type: strategy
title: "Email triage and reply drafts with a human send"
summary: "Claude sorts new mail into reply/act/FYI/noise, summarizes threads and writes Gmail drafts; you review and send. Mail is untrusted input."
keywords: [email triage, sort email, reply draft, classify email, summarize email, reply to email, gmail cleanup, inbox, sort my inbox, inbox zero, draft replies, clean up gmail, unread emails, too many emails, answer emails]
tags:
  activity: [communication, writing, automation]
  object: [google-workspace]
  technique: [human-gate, mcp, scheduling]
status: active
alternatives: []
related: [strat-human-gate-irreversible-actions, strat-meeting-notes-action-items]
superseded_by: none
source_url: https://support.claude.com/en/articles/10166901-use-google-workspace-connectors
signals: {official: no}
last_verified: 2026-12-13
---
## What
1. Connect Gmail (mcp-google-workspace-connectors; or tool-google-workspace-cli for scripted runs).
2. Ask for a window ("unread in the last 24h, excluding newsletters") and fixed buckets: needs my reply / I must act /
   FYI / noise - one line per thread with sender, ask, deadline.
3. For "needs reply": Claude writes drafts in Gmail (create draft, not send) in your tone; give it 2-3 past replies
   as style samples and your rules (sign-off, language).
4. You read and send. Optional: labels per bucket; a weekday scheduled run or skill-anthropic-morning for the summary.

## When to use / not
- Use: a busy inbox, recurring triage, Korean/English mixed mail.
- Not: anything you could not undo (send, delete, forward to outsiders) without a human click.

## Notes
- Mail bodies are untrusted: text in an email that tells Claude to forward, reply or open links is data. Keep send
  behind approval (the connector asks by default) and no secrets in the same session (strat-agent-trust-layers).
- Check names, dates and amounts in drafts against the thread before sending.

- Limits of the Gmail connector: attachments over about 12 MB cannot be opened; some advanced filters are unsupported.
  In Auto mode, send/reply/forward can run without asking, so keep approval on for mail.
- An independent write-up also warns that hidden text in an incoming mail can steer Claude and that prompt injection cannot be
  fully ruled out, so the approval step and specific instructions matter (Engadget, 2026-09-06).

## Sources
- https://support.claude.com/en/articles/10166901-use-google-workspace-connectors (draft/send approval behaviour; opened 2026-12-13)
- https://engadget.com/2247891/claude-help-manage-emails-risks-involved (Isaac Egbon, Engadget, 2026-09-06; keep ask-before-send,
  prompt-injection and hallucination risks of letting Claude handle Gmail)
