---
id: plugin-claude-mem
type: plugin
title: claude-mem (thedotmack) - persistent session memory
summary: "Captures tool activity during sessions, compresses it with AI and injects relevant context into future sessions; local DB + search."
keywords: [claude-mem, memory, long-term memory, session memory, remember context, remember previous sessions, persistent memory, past session context, claude forgets, capture session activity, next session, forgets everything, continue last session, lost context, recall past work]
tags:
  activity: [meta, coding]
  object: [claude-code]
  technique: [memory, hooks, context-management]
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/thedotmack/claude-mem
install: "/plugin marketplace add thedotmack/claude-mem then /plugin install claude-mem   (or: npx claude-mem install)"
signals: {stars: 122483, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
Hooks record what Claude does; a worker summarizes observations into a local SQLite/vector store; SessionStart injects
relevant prior context; search tools/web viewer to query history. Works with Claude Code, Codex, Gemini, OpenCode.

## When to use / not
- Use when you repeatedly re-explain project context across sessions and CLAUDE.md is not enough.
- Not for curated, human-approved knowledge (use explicit notes / this ontology) - auto memory can store wrong conclusions.

## Pros / Cons
- + Automatic, no manual note taking; big community.
- - Extra background process and AI summarization calls (cost); stores transcripts locally (sensitive data at rest); injected context can be stale.
- Setup wizard picks the summarizer: hosted "claude-mem observer" (recommended; 30-day free trial, then falls back to your
  own Anthropic plan unless you subscribe; session records go to a third party), your own Anthropic plan (no extra payment, uses your Claude usage), or your own
  API key (OpenRouter/Gemini). Prefer your own plan for private code; mark secrets so they are not stored.
- `npx claude-mem install` (README; covers all supported agents, `--ide` for one): browser sign-in by email magic
  link; choosing the observer trial opens a checkout page asking for a payment method - skip it and pick your own
  plan. `npm install -g claude-mem` installs only the SDK (no hooks). Anonymous telemetry on by default:
  `npx claude-mem telemetry disable`. `<private>` tags keep content out of memory.

## vs alternatives
- mcp-basic-memory: human-readable Markdown notes you control; prefer for curated knowledge.
- mcp-memory: tiny reference knowledge graph; prefer for minimal structured facts.
- Built-in auto memory / CLAUDE.md: zero install; try first.

## Sources
- https://github.com/thedotmack/claude-mem
- https://www.youtube.com/watch?v=4vMut4ZEUoY (Onkeuteuri, 2026-12-08; wizard [06:38]-[07:18], re-enacted screens)
- https://www.youtube.com/watch?v=XJILzLeuAfg (Eralnam / Boston Builder, 2026-11-25; influencer; npx installer + trial/payment screen [15:46]-[17:45])
