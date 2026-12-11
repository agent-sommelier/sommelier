---
id: strat-anthropic-context-engineering
type: strategy
title: "Anthropic: effective context engineering for agents"
summary: "Context is a scarce budget: right-altitude prompts, few distinct tools, just-in-time retrieval, compaction tuned for recall, external notes"
keywords: [context engineering, context management, save tokens, prompt design, agent architecture, context budget, just-in-time retrieval, right altitude, prompts for agents, context tokens, long session, agent loses focus, too much context, prompt too long, context rot]
tags:
  activity: [ai-engineering, meta]
  object: [claude-code, claude-api]
  technique: [context-management, prompting, memory, subagent]
status: active
alternatives: []
related: [strat-handoff-doc-fresh-session, strat-research-plan-implement-fic, strat-prompt-cache-friendly-sessions]
superseded_by: none
source_url: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
signals: {official: yes, published: 2025-09-29}
last_verified: 2026-12-11
---
## What (actionable rules)
1. System prompt at the "right altitude": neither brittle if-else rules nor vague vibes. Start minimal, add only for
   observed failures. Section with XML tags or Markdown headers.
2. Tools: few, distinct, token-efficient. If a human couldn't pick the right tool, the agent can't either.
3. Examples: a few diverse canonical examples beat long lists of edge-case rules.
4. Just-in-time retrieval: keep paths/queries/links, load data at runtime; preload only stable essentials (CLAUDE.md).
5. Long horizons: compaction tuned for recall first (clearing old tool results is the cheapest step); structured
   notes outside the window (progress files, MEMORY.md); subagents return condensed summaries.
6. Memory (Nov 2026 follow-up): say what memory is for, not rigid write rules; store only what can't be re-read from
   the environment; one writer per entity; keep the always-loaded index small; run consolidation passes.
7. Claude 5 generation (Thariq Shihipar, Jul 24 2026): Anthropic cut >80% of Claude Code's system prompt for Opus 5 /
   Fable 5 with no measurable eval loss. New rules: let Claude use judgement; design expressive interfaces instead of
   examples (TodoWrite's ~9,100 chars of examples became one short description); progressive disclosure; tool-usage
   guidance in tool descriptions; rely on auto memory; give rich references (an HTML mockup beats prose or a
   screenshot). CLAUDE.md: what the repo is for + gotchas; skills = lightweight opinionated guides; `/doctor` rightsizes.
8. Prompt caching shapes all of this: static first, dynamic last; updates as messages, not prompt edits
   (strat-prompt-cache-friendly-sessions).

## When to use / not
- Designing CLAUDE.md, skills, MCP tools, subagent briefs, or any custom agent harness.

## vs alternatives
- strat-handoff-doc-fresh-session: concrete Claude Code tactic for rule 5.
- strat-research-plan-implement-fic: phase-per-fresh-context workflow built on these ideas.

## Sources
- https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- https://www.anthropic.com/engineering/components-of-agent-memory
- https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models (Thariq Shihipar, 2026-07-24)
- https://www.youtube.com/watch?v=0RF9ml43ups (Nate Herk, 2026-11-22; Jul 24 post [08:17]-[08:56])
