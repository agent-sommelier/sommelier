---
id: feat-managed-agents-dreams
type: feature
title: "Dreams (Managed Agents research preview): offline memory consolidation from session logs"
summary: "Dream API reads a memory store plus 1-100 past sessions and writes a new deduplicated, corrected store; input untouched; research preview."
keywords: [dreaming, dreams, memory consolidation, agent memory, memory conflicts, clean up memory, dedupe memory, memory store, agent memory cleanup, past sessions, memory gets messy, contradicting memories, agent learns over time]
tags:
  activity: [ai-engineering, meta]
  object: [claude-api, knowledge-base]
  technique: [memory, scheduling]
status: watch
alternatives: [strat-kb-llm-maintained-wiki]
related: [feat-memory-claude-md]
superseded_by: none
source_url: https://platform.claude.com/docs/en/managed-agents/dreams
signals: {official: yes}
stage: preview
last_verified: 2026-12-11
---
## What
Agents write memory greedily while working; over many sessions a store collects duplicates, contradictions and stale
entries. A dream is an async job (`POST /v1/dreams`, headers `managed-agents-2026-04-01,dreaming-2026-04-21`, access by
request form) with inputs `memory_store` + `sessions` (1-100 transcripts), a model (Fable 5.x, Opus 5.5/5, Sonnet
5.5/5, Opus 4.7/4.8, Sonnet 4.6) and optional `instructions` ("focus on coding-style preferences"). Output = a new
memory store; the input is never modified, so you review and then attach or discard it. Minutes to hours; billed at
normal token rates, roughly linear in transcript volume.

## When to use / not
- Use: Managed Agents with memory stores that run for weeks; schedule after every N sessions.
- Not: line-level edits (use the Memory Stores API); small stores you can read yourself.
- The pattern carries over to any agent memory (Claude Code auto memory, this ontology): encode in the hot path,
  consolidate offline against what actually happened (logs), keep versions so changes are reviewable.

## Pros / Cons
- Pros: fixes wrong memories that otherwise trap agents (Claude Plays Pokemon anecdote); reviewable output.
- Cons: research preview; anecdotal eval only; cost grows with transcripts.

## vs alternatives
- strat-kb-llm-maintained-wiki: same consolidate-from-evidence loop for a human/LLM wiki.
- Cookbook "Dreaming with a dynamic workflow": build your own dream with chosen prompts/models.

## Sources
- https://platform.claude.com/docs/en/managed-agents/dreams
- https://claude.com/blog/new-in-claude-managed-agents
- https://www.youtube.com/watch?v=8Aoq6mJeAXI (Claude, 2026-11-24; dreaming [12:27]-[16:17])
