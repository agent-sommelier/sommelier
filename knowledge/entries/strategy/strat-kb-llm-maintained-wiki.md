---
id: strat-kb-llm-maintained-wiki
type: strategy
title: LLM-maintained markdown wiki (Karpathy pattern)
summary: "Raw sources + LLM-owned markdown pages + a schema file; the agent ingests, answers via the index, files answers back and lints."
keywords: [wiki, knowledge management, karpathy, zettelkasten, memory, notes, llm wiki, karpathy wiki, maintained wiki, wiki pages, markdown wiki, second brain, personal knowledge base, ai notebook, self updating notes]
tags:
  activity: [ai-engineering, research, writing]
  object: [knowledge-base]
  technique: [memory, retrieval]
status: active
alternatives: [strat-obsidian-llm-wiki]
superseded_by: none
source_url: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
signals: {official: no}
applies_when: building a personal or team knowledge base that an agent keeps up to date
last_verified: 2026-12-11
---
## What
Three layers: immutable raw sources; a wiki of LLM-written markdown pages (summaries, entity/concept pages);
a schema file (CLAUDE.md/AGENTS.md) with conventions. Special files: `index.md` (catalog, one line per page)
and `log.md` (append-only, greppable `## [date] op | title` lines). Operations: ingest, query, lint.

## When to use / not
- Use: knowledge that accumulates and must stay consistent across many sessions; bookkeeping is the bottleneck.
- Not: one-off research; data that needs exact structured queries (use a DB).

## Pros / Cons
- Pros: explorations compound (good answers are filed back as pages); plain files work with git/Obsidian.
- Cons: LLM edits can drift or contradict; needs lint passes and human review for behavior-changing edits.

## vs alternatives
- strat-kb-grep-first-catalog-index: the retrieval half of this pattern, without ingest/lint.
- Basic Memory (MCP): same markdown-first idea with parsed observations/relations and SQLite search.
- A-MEM (NeurIPS 2025): Zettelkasten-style notes whose links and attributes evolve when new notes arrive.
- feat-managed-agents-dreams: Anthropic's API version of the lint/consolidate pass (memory store + session logs -> new reviewed store).

## Notes
- Lint checklist: contradictions, stale claims, orphan pages, missing cross-links, data gaps.
- Scale: index-only works to ~hundreds of pages; then add a local search tool (BM25/hybrid).

## Sources
- https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- https://www.youtube.com/watch?v=8Aoq6mJeAXI (Claude Platform team 2026-11-24: greedy memory writes become incoherent; consolidate offline from logs [12:27]-[16:17])
- https://github.com/basicmachines-co/basic-memory
- https://arxiv.org/abs/2502.12110
