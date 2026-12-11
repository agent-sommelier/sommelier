---
id: strat-obsidian-llm-wiki
type: strategy
title: Obsidian vault as an LLM-maintained second brain
summary: "Run Claude Code in a markdown vault with a root CLAUDE.md; it ingests sources, links notes, runs reviews and answers with citations."
keywords: [obsidian, second brain, knowledge management, note taking, pkm, llm wiki, obsidian vault, personal knowledge base, link notes, notes vault, ingest sources, organize notes, my notes, note app, personal wiki]
tags:
  activity: [research, writing]
  object: [obsidian, knowledge-base]
  technique: [memory, skill, scheduling]
status: active
alternatives: []
superseded_by: none
source_url: https://www.mindstudio.ai/blog/ai-second-brain-obsidian-claude-code-llm-wiki
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
Took off in early 2026 (Karpathy's "LLM Wiki" idea; many guides and scaffolds).
1. `cd` into the vault and run Claude Code there; root `CLAUDE.md` (or `_processing-instructions.md`) states the
   structure, note template, linking rules and "never invent facts - put unknowns under ## Open Questions".
2. Flat-ish folders (Daily/, Sources/, Concepts/, logs/); deep nesting wastes tokens.
3. Ingest: "Read the instructions, then process Daily/2026-12-11.md" -> extract concepts, update or create notes
   from the template, add [[links]], bump `updated`. Ask for a change preview first.
4. Maintenance: weekly gap analysis (notes that should link), monthly staleness check (>60 days).
5. Query: "I'm preparing for a meeting on X - search the vault and cite the notes you used."
6. Automate with `claude -p` on a schedule; skills for daily note / weekly review.

## When to use / not
- Use: research notes, reading logs, meeting notes, learning a field, personal CRM/journals.
- Not: if you need the vault to stay purely hand-written; sensitive notes on machines with broad tool permissions.

## Pros / Cons
- Pros: plain files (portable, git-able); knowledge compounds; Claude finds links you'd miss.
- Cons: LLM edits can drift/duplicate - version with git; token cost on big vaults; many guides are vendor promos.

## vs alternatives
- strat-kb-llm-maintained-wiki: the general Karpathy pattern (schema file, ingest/lint); this entry is the Obsidian recipe.

## Sources
- https://www.mindstudio.ai/blog/ai-second-brain-obsidian-claude-code-llm-wiki (2026-07-14)
- https://kennethreitz.org/essays/2026-03-06-obsidian_vaults_and_claude_code.pdf
- https://dev.to/starmorph/obsidian-claude-code-the-complete-integration-guide-8c7
