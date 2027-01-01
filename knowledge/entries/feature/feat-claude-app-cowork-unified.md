---
id: feat-claude-app-cowork-unified
type: feature
title: "claude.ai: Cowork and chat are one Claude"
summary: "Since Sep 16 2026 claude.ai chat and Cowork share one box; Claude picks when to use Cowork tools; /docs or Output > Docs fixes output shape."
keywords: [cowork, claude chat, claude.ai, single window, deliverable format, delegate a task, cowork vs chat, cowork mode, chat and cowork, output format, cowork gone, cowork merged, output as doc]
tags:
  activity: [meta, writing]
  object: [claude-app]
  technique: [artifact, prompting, human-gate]
status: active
alternatives: []
related: [feat-cowork-scheduled-tasks, feat-claude-app-unconfirmed-claims, feat-claude-app-research, strat-claude-surface-by-delegation-level]
superseded_by: none
source_url: https://claude.com/changelog/cowork-and-chat-are-one-claude
signals: {official: yes}
stage: ga
last_verified: 2027-01-02
---
## What
GA Sep 16 2026: no separate "chat vs Cowork" choice; a short question and "build a deck from last week's numbers" go
in the same message box and Claude decides which tools to use. Web, desktop and mobile.
- Plans: rolling out to Pro, Max, Ultra (no switching back once enabled); Team and Free follow; on Team/Enterprise
  an admin setting "Chat and Cowork unified" turns it on; Enterprise admins are told at least 30 days before a change.
- Output shape: `/docs` prefix or Output > Docs in the message box. `/slides` and `/design` are documented for
  Claude Desktop / Claude Code, not as claude.ai prefixes.

## When to use / not
- Use: non-code work that ends in documents, web pages or connected apps (see strat-claude-surface-by-delegation-level).
- Not: work on local files/repos - use Claude Code.

## Notes
- The old advice "choose chat or Cowork first" is outdated.
- Composer (Nov 2026 walkthrough): model menu Fable 5.2 (uses limits faster) / Opus 5.5 (default) / Sonnet 5.5 /
  Haiku 5.5 + Effort (dated: Opus 5.6 and Sonnet 5.6 reached paid plans on Dec 21 2026, Sonnet 5.6 also Free); permission mode Manual (asks before new tools/sites) vs Auto (stops only on unsafe-looking
  steps) - start with Manual; ghost icon = incognito (not saved to history, memory or search). Research: feat-claude-app-research.
- Ontology note: this ontology is Claude-Code-centric; claude.ai entries use object `claude-code` (alias claude-app).

## Sources
- https://claude.com/changelog/cowork-and-chat-are-one-claude
- https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude
- https://claude.com/changelog/claude-opus-5-6-and-sonnet-5-6
- https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude
- https://youtu.be/FXmf7Du3564 (Honjaps, 2026-11-20; map zone 1 [00:45]-[01:20])
- https://www.youtube.com/watch?v=Z2alL7ve3bg (Greenkokki AI, 2026-11-14; composer basics [00:31]-[02:27])
