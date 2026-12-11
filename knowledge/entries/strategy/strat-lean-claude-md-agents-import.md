---
id: strat-lean-claude-md-agents-import
type: strategy
title: Lean CLAUDE.md with pointers and AGENTS.md import
summary: "Keep CLAUDE.md under ~200 lines of non-obvious context; details to linked docs/skills, musts to hooks, shared content via @AGENTS.md."
keywords: [claude.md, instruction file, progressive disclosure, agents.md, clean up memory, keep it short, lean claude.md, claude.md too long, shorten claude.md, import agents.md, claude.md bloated, claude.md best size, too many rules]
tags:
  activity: [meta, writing]
  object: [claude-code, codebase]
  technique: [memory, context-management, skill]
status: active
alternatives: []
superseded_by: none
source_url: https://marmelab.com/blog/2026/04/24/claude-code-tips-i-wish-id-had-from-day-one.html
signals: {evidence: high, official: no}
pending_proposal: [prop-2026-12-11-claude-md-prompt-hygiene]
last_verified: 2026-12-11
---
## What
Community consensus in 2026 (Reddit roundups, marmelab, ykdojo, guides):
- Size: <200 lines / ~1,000 words / Boris's team file ~2.5k tokens. Only what Claude can't infer: domain model,
  naming, gotchas, commands, repeated corrections.
- Progressive disclosure: one line per topic pointing to `docs/*.md`, skills or ADRs that load on demand.
- Determinism: things that must always happen (format, block secrets) go in hooks - CLAUDE.md is advisory.
- Portability: put content in `AGENTS.md`; `CLAUDE.md` = `@AGENTS.md` (+ Claude-only bits) so Codex/Cursor share it.
- Hygiene: ask Claude to add a rule whenever you repeat yourself; periodically prune with a review prompt such as
  ykdojo `/dx:review-claudemd`; `.claude/rules/` with path globs for area-specific rules. Re-prune after every model
  release (strat-harness-subtraction-per-model). The official `/doctor prompt-audit` (v2.1.283+,
  feat-doctor-prompt-audit) now does this audit; making it the default tool is undecided -> pending proposal
  proposals/2026-12-11-claude-md-prompt-hygiene.md.
- Anthropic update (Nov 2026, Opus 5.5; knowledge - covered by the same pending proposal): emphatic/generic lines ("Think hard and be thorough", "Keep going until it's
  done", "IMPORTANT: always use the auth helper") and stack facts ("We're on Node 18") are noise that can cause more
  tool calls and worse results; even stack/"where to look" descriptions are no longer needed. Keep exact commands and
  facts the code can't show (e.g. "src/legacy still serves our mobile apps").
- Turn-0 budget evidence (Schmid, AIE Nov 2026): system prompt + tool definitions read before your prompt ranged
  12.4k tokens (16-tool 2025 agent) -> 3.0k (vendor CLI) -> 574 (bash + image viewer); the leanest harness had the
  highest cache hit (89%) and lowest $/task. Every always-loaded line (CLAUDE.md, @imports, SessionStart injections,
  plugin/skill descriptions) is in this budget.
- Research (ETH Zurich, arXiv 2602.11988 "Evaluating AGENTS.md", v3 Sep 2026): repository context files - LLM-written
  or developer-committed - did not generally raise task success and raised inference cost >20%; repo overviews did
  not help; keep only non-standard tooling and specifics. So: don't ship raw `/init` output; hand-edit it down.
- Useful shapes: a short "routing map" (work type -> folder) at the top; a `## Corrected twice` list that collects
  anything you had to correct twice; must-run checks as a Stop hook instead of a CLAUDE.md line.

## When to use / not
- Use: every repo and the global `~/.claude/CLAUDE.md`.
- Not: don't paste style guides linters can enforce, or whole API docs.

## Pros / Cons
- Pros: fewer tokens every turn; instructions actually followed; multi-tool compatible.
- Cons: pointer docs may not be read unless named in the task; needs periodic pruning.

## vs alternatives
- strat-compound-engineering-loop: the inflow of learnings; this entry is the pruning/structure side.

## Notes
- Non-developer starter set (Kyle School, Nov 2026) - good examples: protect originals ("never modify source files;
  write to output/ as YYYYMMDD_name.ext" - back it with a deny rule/hook); folder routing (raw/ = received data,
  docs/ = meeting notes, templates/ = report formats); "changes touching >= 3 files or > 10 minutes: show a plan and get
  approval first" (or plan mode); a company glossary (e.g. how MAU/"active" is defined, "reports to the division head
  fit on one page"). "Explain jargon simply" is better done by the Explanatory/Learning output style.
- Anti-patterns seen in the same lesson: an "absolute rules" section in emphatic style and a tech-stack list (both
  unnecessary with Opus 5.5 per Anthropic - see the pending proposal above); code-style lines a linter/formatter should enforce;
  "always summarise our conversation into history.md" (transcripts and auto memory already exist; a write every turn
  costs tool calls - use strat-handoff-doc-fresh-session on demand); "remind Claude when the file gets long" (shorten
  it and move musts into hooks/permissions instead); a greeting rule that forces a `date` tool call every session.
- Watch: HumanLayer's `improve-claude-md` skill rewrites CLAUDE.md into conditional `<important if="...">` blocks to
  scope rules; untested against Anthropic's "delete what Claude can see" guidance. Stale lines that contradict the
  code: strat-code-wins-over-stale-instructions.

## Sources
- https://marmelab.com/blog/2026/04/24/claude-code-tips-i-wish-id-had-from-day-one.html
- https://github.com/ykdojo/claude-code-tips (tips 11, 28)
- https://www.morphllm.com/claude-code-reddit
- https://www.infoq.com/news/2026/01/claude-code-creator-workflow
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, Anthropic, AIE 2026-11-12; CLAUDE.md slide [03:19]-[04:08])
- https://youtu.be/AnUH-wLTizU (AI Engineer, Philipp Schmid talk 2026-11-11; turn-0 tokens [05:51], harness table [07:15])
- https://arxiv.org/abs/2602.11988 (Gloaguen et al., Evaluating AGENTS.md)
- https://www.youtube.com/watch?v=jz9mcLTkeUc (Parker Prompts, 2026-11-17; paper [03:40]-[03:53], template [04:09]-[04:56])
- https://www.youtube.com/watch?v=0RF9ml43ups (Nate Herk, 2026-11-22; routing map [07:33])
- https://www.youtube.com/watch?v=Pe0JfLJMvik (Kyle School, 2026-11-18, Korean non-developer lesson 3; six rules [23:46]-[25:59], own CLAUDE.md [09:21]-[10:25], length [21:00]-[21:08])
- https://github.com/humanlayer/skills (improve-claude-md)
