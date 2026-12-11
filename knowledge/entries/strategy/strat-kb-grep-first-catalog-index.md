---
id: strat-kb-grep-first-catalog-index
type: strategy
title: Grep-first catalog index instead of a vector DB
summary: "For agent KBs under ~1-2k notes, keep a generated one-line-per-note catalog and let the agent grep it; add BM25 before embeddings."
keywords: [knowledge base, index, keyword search, grep, vector db, embeddings, catalog, catalog index, grep index, bm25, no vector db, note catalog, keyword index, search my notes, rag alternative]
tags:
  activity: [ai-engineering, meta]
  object: [knowledge-base, claude-code]
  technique: [retrieval, context-management]
status: active
alternatives: [strat-kb-llm-maintained-wiki, strat-product-rag-retrieval]
superseded_by: none
source_url: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
signals: {official: yes}
applies_when: "designing a knowledge base, docs set or memory store that Claude sessions search"
last_verified: 2026-12-11
---
## What
Just-in-time retrieval: the agent holds lightweight identifiers (paths, ids) and loads content with grep/glob/read
only when needed. A generated catalog (one line per note: id, type, status, tags, one-line summary, synonyms) is
the entry point, like Karpathy's `index.md` or an `llms.txt` file list. Claude Code itself uses glob+grep, not RAG.

## When to use / not
- Use: personal/team KBs up to roughly 1-2k notes; content changes often (no stale embeddings); no infra wanted.
- Not: very large corpora, purely conceptual queries with no shared vocabulary, or many-language corpora without
  a synonym layer. Next step up is lexical BM25 (e.g. SQLite FTS5 with trigram tokenizer), then embeddings.
- Scope: agents' own notes/KBs (like this ontology). Retrieval inside a product you ship (support bot, docs Q&A over thousands of documents) is a different problem - see strat-product-rag-retrieval.

## Pros / Cons
- Pros: zero infra, always fresh, transparent, cheap; Claude Code is tuned for inline grep results.
- Cons: vocabulary mismatch (needs alias/synonym expansion); broad terms return too many lines; substring
  matching gives false positives for short tokens (`pr`, `ci`, `ai`, `ui`).

## vs alternatives
- strat-kb-llm-maintained-wiki: same retrieval idea plus an LLM that ingests, cross-links and lints pages.

## Notes
- Teach the exact grep call: regex alternation (`design|<Korean term>|landing`), case-insensitive, with a result cap.
  A space-separated pattern is matched literally and silently returns nothing.
- Keep lines short (<=300 chars) and do not expand ubiquitous tags into every line, or every grep matches all.
- Results inlined in the conversation beat results written to files (arXiv 2605.15184).

## Sources
- https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
- https://llmstxt.org/
- https://arxiv.org/abs/2605.15184
- https://labuladong.online/en/interview/agent/coding-agent-rag/
