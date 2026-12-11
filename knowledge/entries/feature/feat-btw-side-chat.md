---
id: feat-btw-side-chat
type: feature
title: "/btw side questions: ask about the session without adding to its context"
summary: "/btw <question> answers from the conversation so far without adding anything back; no tools, runs while Claude works, cheap on a warm cache."
keywords: [side chat, side question, quick question, btw, context pollution, tangent, ask while working, off topic question, ask without interrupting, quick aside, while claude works, dont derail]
tags:
  activity: [meta, coding]
  object: [claude-code]
  technique: [context-management]
status: active
alternatives: []
related: [feat-subagents, feat-context-compaction, feat-claude-desktop-code-tab]
superseded_by: none
source_url: https://code.claude.com/docs/en/interactive-mode.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
`/btw why did we skip the cache in sync.ts?` opens an overlay that answers from what is already in the conversation
(messages, replies, tool results) and adds nothing to the history. Works while Claude is mid-turn without interrupting.
- No tool access, single answer per question; later `/btw`s see the newest 20 side exchanges (`x` clears them).
- `f` forks the question into a background subagent when you need tools. `/btw` with no text reopens the last answer.
- With a subagent transcript open, `/btw` answers from that transcript (v2.1.314+).
- Surfaces: CLI, VS Code (side-question panel with follow-ups, v2.1.227+), desktop app Code tab, Remote Control.

## When to use / not
- Use: "what was that file/decision again?", checking Claude's reasoning mid-run, quick recaps - keeps the main
  context clean (an alternative to asking in the main thread and paying context for it).
- Not: anything needing new reads or commands (fork/subagent); work you want recorded in the session.

## Notes
- Low cost while the prompt cache is warm; after a long break it follows `promptCacheTtl` (fixed v2.1.339).

## vs alternatives
- feat-subagents / fork: have tools and start from a prompt or a copy of the conversation.

## Sources
- https://code.claude.com/docs/en/interactive-mode.md (Side questions with /btw)
- https://www.youtube.com/watch?v=EuOg5f_Egns (Claude, "Everything new in Claude this month" 2026-11-23; /btw [03:22]-[03:36])
