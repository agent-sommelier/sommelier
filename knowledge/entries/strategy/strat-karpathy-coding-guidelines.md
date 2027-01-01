---
id: strat-karpathy-coding-guidelines
type: strategy
title: Karpathy-style coding guidelines (andrej-karpathy-skills CLAUDE.md)
summary: "Popular 4-rule CLAUDE.md from Karpathy's LLM coding notes: think first, simplicity, surgical changes, goal-driven verification."
keywords: [karpathy, coding guidelines, claude.md, coding rules, minimal changes, keep it simple, guidelines, karpathy guidelines, surgical changes, simplicity first, overengineering, unwanted changes, rewrites too much, simple code rules]
tags:
  activity: [coding, code-review]
  object: [claude-code, codebase]
  technique: [memory, prompting, plugin]
status: watch
alternatives: [strat-lean-claude-md-agents-import]
superseded_by: none
source_url: https://github.com/multica-ai/andrej-karpathy-skills
install: "/plugin marketplace add forrestchang/andrej-karpathy-skills then /plugin install andrej-karpathy-skills@karpathy-skills"
signals: {stars: 239962, last_commit: 2026-04-20, official: no}
last_verified: 2026-12-11
---
## What
One CLAUDE.md (also a plugin and a Cursor rule), MIT, derived from Andrej Karpathy's X post on common LLM coding
mistakes - he is not an author. Four principles: Think Before Coding (state assumptions, surface ambiguity, ask);
Simplicity First (minimum code, no speculative abstractions); Surgical Changes (touch only what the request needs,
match style); Goal-Driven Execution (define verifiable success, loop until tests pass).

## When to use / not
- Use: as a checklist to copy 2-4 lines from into a lean CLAUDE.md if you see over-engineering or drive-by edits.
- Not: installed wholesale on top of other rule sets - overlaps Claude Code defaults and Anthropic's best practices.

## Pros / Cons
- + Short, sensible, widely shared. - No measured effect on current models; repo inactive since Apr 2026; moved to multica-ai/.

## vs alternatives
- skill-ponytail: reuse-before-write ladder with an A/B result (much smaller diffs).
- strat-code-wins-over-stale-instructions: one line about trusting code over old instructions.
- strat-lean-claude-md-agents-import: how to keep any such rules small.

## Notes
- Fake look-alike forks of andrej-karpathy-skills carried the TrojanPony Windows malware (AIR Security, 2026-11-26);
  install only from the repo above (strat-vet-third-party-skills).
- watch: measure before adopting (feat-plugin-eval / strat-ab-test-skill-before-adoption).

## Sources
- https://github.com/multica-ai/andrej-karpathy-skills (README; gh api 2026-12-11) ; shareuhack ranking #6
