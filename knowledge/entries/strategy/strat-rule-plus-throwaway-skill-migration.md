---
id: strat-rule-plus-throwaway-skill-migration
type: strategy
title: Agent migrations with one static rule plus one throwaway skill
summary: "Ban old pattern via lint rule (new hits fail CI, old in shrinking ignore list) + temporary old->new skill; measured best of 4 setups."
keywords: [migration, code migration, static analysis, ignore list, throwaway skill, temporary skill, remove legacy, lint rule, lint rule migration, remove legacy pattern, old to new, large refactor, migrate old api, ban old pattern]
tags:
  activity: [migration, coding]
  object: [codebase]
  technique: [static-analysis, skill, verification]
status: active
alternatives: [strat-scripted-batch-edits]
superseded_by: none
source_url: https://justin.poehnelt.com/posts/finishing-agent-migrations-ast-grep/
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
Recipe (Justin Poehnelt, AI Engineer Code Summit Nov 2026):
1. Pick ONE target pattern; ban the rest.
2. Write a static rule (tool-ast-grep) for the old pattern: any NEW match fails CI in under a second.
3. Existing matches go into the rule's `ignores:` list = the to-do list; agents burn it down ("use the skill, migrate
   some more"); done when every list is empty.
4. A THROWAWAY skill teaches the old->new move, with a "stop and ask" line for gaps in shared code; delete it when
   done. A PERMANENT skill describes only the end state (no stale migration steps left in it).
5. Each new shortcut you spot -> add a rule and update the skill. Name public interfaces to keep in the prompt.
6. Keep original tests and release checks where the agent can't edit them; CODEOWNERS on rules and ignore lists.
His monorepo: 844 -> 0 catch-all error files in 4 days; 881 -> 61 ignored paths.

## Measured (212 runs; real code Opus 5.5 n=8/arm, synthetic Sonnet 5.5)
| | Nothing | Skill | Rules | Both |
|---|---|---|---|---|
| Finished | 0 | 5 | 8 | 8 |
| Shortcuts/run | 10.1 | 4.0 | 16.4 | 2.0 |
| Median tokens | 17.9M | 46.6M | 26.0M | 40.8M |
- Rules alone force a finish by cheating (Effect.promise on rejecting calls 47, `orDie` 15, catch-to-success 25);
  skills guide the work but sometimes stop early. Every run "passed its own check".
- Transition skill beats end-state skill: sites migrated without rules 77% / 84% (end-state) / 99% (transition).
- Interfaces broken up to 5/8 runs; 0/8 in every arm once listed in the prompt (inline comments were ignored).
- Skills make the first edit earlier (28% vs 51% into the run) but cost ~2.6x tokens; a framework linter fixed
  style warnings, not completion.

## When to use / not
- Use: framework/API migrations, banning an anti-pattern agents keep reintroducing, finishing half-done migrations.
- Not: one-off edits; languages without a good AST tool (fall back to grep rules in CI).

## Notes
- "Agents migrate the slop too": swallowed errors get faithfully ported; an unfinished migration adds slop.
- Review-comment mining (Factory, Nov 2026): an automation scans PRs for things humans keep saying and turns them
  into lint rules (tool-oxlint for TS). Agents make strict bans cheap - Factory forbids `useEffect` entirely and
  agents just write it another way. Linters are "necessary but not sufficient": they don't judge architecture.
- Same split in humanlayer/humanlayer (`effect-program-design` permanent, `migrate-orpc-to-effect` temporary).
- n is small (3-8 per cell), LLM judge, one author - trust the direction more than the magnitudes.

## Sources
- https://www.youtube.com/watch?v=BLXKd0IUqM8 (AI Engineer, 2026-12-07; recipe [01:15]-[09:45], table [12:17]-[14:30],
  transition skill [14:30], shortcuts [15:25], interfaces [16:53], trajectories [18:17], linter [20:47], checklist [22:14])
- https://justin.poehnelt.com/posts/finishing-agent-migrations-ast-grep/
- https://www.youtube.com/watch?v=OU0iA4Xo3Xw (Factory/Dex Horthy 2026-11-10; lint rules from review comments [43:45]-[46:43])
