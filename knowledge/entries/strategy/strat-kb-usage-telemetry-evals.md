---
id: strat-kb-usage-telemetry-evals
type: strategy
title: Measure KB adoption and retrieval quality with logs and evals
summary: "Log every KB touch and skill call via hooks, compute consult rate per session, and keep a recall@k eval built from real user queries."
keywords: [measure, usage logs, evaluation, recall, adoption rate, telemetry, recall at k, retrieval eval, consult rate, measure retrieval, search quality, retrieval quality, track lookups]
tags:
  activity: [ai-engineering, testing]
  object: [knowledge-base, claude-code]
  technique: [hooks, verification, retrieval]
status: active
alternatives: []
related: [strat-review-system-eval-metrics, strat-llm-app-evals]
superseded_by: none
source_url: https://www.anthropic.com/engineering/writing-tools-for-agents
signals: {official: yes}
applies_when: "checking whether sessions actually use a knowledge base, skill or rule, or whether lookups find the right notes"
last_verified: 2026-12-11
---
## What
Two separate questions: (1) adoption - do sessions consult the KB when they should? (2) retrieval - when they do,
does the right note come up? Measure both; improving (2) is useless if (1) is near zero.

## Adoption log (lightweight)
- SessionStart hook: append `ts, session_id, host, cwd` (denominator).
- PostToolUse hook, matcher `Grep|Read|Glob|Bash|Skill`: if the path/command contains the KB dir, or the skill
  name is the KB skill, append `ts, session_id, tool, target`. JSONL, one line, no prompt text (privacy).
- Write logs outside the git repo (per host) and let the weekly job summarize into the repo, to avoid merge conflicts.
- Metrics: consult rate (sessions with >=1 KB touch / sessions with >=3 prompts), skill activation rate,
  entries read per lookup (target <=5), never-read entries, miss rate from the miss log.

## Retrieval eval
- Lines `natural request words => expected-id`. Report recall@3, recall@8 and MRR; add negative queries that
  should return nothing to catch false positives.
- Seed from real misses (the miss log), not invented queries; keep a held-out set to avoid overfitting aliases.
- Periodically run an end-to-end check: fresh `claude -p` sessions on sample prompts, parse stream-json for KB
  reads or Skill calls (sandboxed-eval method). Read full transcripts, not just summaries.

## Pros / Cons
- Pros: turns "sessions might not use it" into a number; drives the weekly gardening loop.
- Cons: hook upkeep; small samples are noisy, so compare trends over weeks.

## Sources
- https://www.anthropic.com/engineering/writing-tools-for-agents
- https://code.claude.com/docs/en/hooks
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- https://scottspence.com/posts/measuring-claude-code-skill-activation-with-sandboxed-evals
