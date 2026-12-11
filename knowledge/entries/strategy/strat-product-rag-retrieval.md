---
id: strat-product-rag-retrieval
type: strategy
title: Retrieval (RAG) for a Claude-powered product
summary: "Product docs RAG: hybrid BM25 + embeddings, contextual chunks, rerank, pass results as search_result blocks for citations; eval it."
keywords: [rag, embeddings, document search, internal docs, chatbot, reranking, retrieval augmented generation, vector database, hybrid search, internal docs chatbot, answer from our docs, knowledge base search, semantic search, cite sources]
tags:
  activity: [ai-engineering, architecture]
  object: [claude-api, database]
  technique: [retrieval]
status: active
alternatives: []
superseded_by: none
source_url: https://www.anthropic.com/news/contextual-retrieval
signals: {official: yes}
last_verified: 2026-12-11
---
## What
Scope: retrieval inside an app you ship (support bot, internal docs Q&A). Agent-side notes and small KBs that Claude
Code itself reads use strat-kb-grep-first-catalog-index instead.
1. Small corpus (fits ~200k tokens / a few hundred pages): skip retrieval - put it in the prompt with prompt caching.
2. Otherwise chunk by structure; prepend a short Claude-written context line per chunk (Anthropic "Contextual
   Retrieval": fewer failed retrievals, more with reranking).
3. Hybrid search: BM25 (e.g. Postgres full-text / SQLite FTS5) + embeddings (Anthropic has none; docs point to Voyage
   AI) in pgvector or similar; rerank top-k.
4. Pass hits as `search_result` content blocks (or documents with citations on) so answers cite sources.
5. Alternative: agentic search - give Claude a search tool and let it iterate (tool runner / Agent SDK).
6. Measure recall@k on a labeled question set and answer quality with strat-llm-app-evals.

## When to use / not
- Use: thousands of documents, multi-user product, need citations.
- Not: a personal agent knowledge base (grep-first) or a corpus that fits in the cached prompt.

## vs alternatives
- strat-kb-grep-first-catalog-index: for agents' own notes/KB under ~1-2k files; no infra.

## Sources
- https://www.anthropic.com/news/contextual-retrieval
- https://platform.claude.com/docs/en/build-with-claude/search-results ; .../build-with-claude/embeddings ; .../build-with-claude/citations
