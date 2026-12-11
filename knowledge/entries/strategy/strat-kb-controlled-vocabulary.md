---
id: strat-kb-controlled-vocabulary
type: strategy
title: Faceted tags with synonym rings and tag gardening
summary: "Open facet tags stay useful only with preferred/alt labels per concept, no ambiguous short aliases, and weekly gardening from miss logs."
keywords: [tags, taxonomy, synonyms, folksonomy, tag cleanup, classification scheme, controlled vocabulary, tag gardening, messy tags, duplicate tags, tag synonyms, naming consistency]
tags:
  activity: [ai-engineering, meta]
  object: [knowledge-base]
  technique: [tagging, retrieval]
status: active
alternatives: []
superseded_by: none
source_url: https://en.wikipedia.org/wiki/Simple_Knowledge_Organization_System
signals: {official: no}
applies_when: "designing or maintaining tags, aliases or synonyms for an agent-searched knowledge base"
last_verified: 2026-12-11
---
## What
Treat each tag as a concept with one preferred label and alt labels (SKOS prefLabel/altLabel/hiddenLabel). Free
tagging (folksonomy) drifts: near-duplicates, singletons, and tags that match everything. A small controlled
vocabulary plus synonym expansion keeps lexical search working without embeddings.

## Rules of thumb
- 2-4 facets max; each entry 1-3 tags per facet; a tag should cover 3-30% of entries (wider = noise, narrower =
  merge into a parent or keep only as an alias).
- Aliases: >=4 chars or word-bounded; never two tags sharing one alias; no alias equal to another tag's name.
- Korean labels: noun stems without particles (the bare word for "design", not the form with an attached object
  particle); include common loanword spellings.
- Ubiquitous tags (e.g. the platform itself) should not be expanded into every index line.
- New tags are allowed but enter a "pending" list; the weekly lint merges or registers them.

## Gardening loop (weekly)
1. Read the miss/awkward log and usage logs.
2. For each miss: add an alias, add a tag, or write the missing entry; turn the query into an eval line.
3. Lint: singleton tags, unused tags, alias collisions, tags on >30% of entries, stale entries.
4. Re-run the retrieval eval; accept only changes that do not lower recall.

## Pros / Cons
- Pros: precise, explainable, grep-friendly; agent can browse facets.
- Cons: needs a curator (an LLM job works); over-specific tags fragment the space.

## Sources
- https://en.wikipedia.org/wiki/Simple_Knowledge_Organization_System
- https://www.w3.org/TR/skos-reference/
- https://www.cambridge.org/core/journals/knowledge-engineering-review/article/abs/qualityprotected-folksonomy-maintenance-approaches-a-brief-survey/4720AE6AE085E816FA1E3026752B6384
- https://arxiv.org/abs/2502.12110
