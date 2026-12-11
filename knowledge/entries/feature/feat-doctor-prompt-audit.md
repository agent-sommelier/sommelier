---
id: feat-doctor-prompt-audit
type: feature
title: "/doctor prompt-audit: prune CLAUDE.md, skills and agents written for older models"
summary: "/doctor prompt-audit flags old-model prompting (emphasis, stale paths) in CLAUDE.md, skills, agents, commands; run after model upgrades."
keywords: [prompt audit, prompt review, clean up claude.md, prune instructions, doctor, prune skills, settings checkup, doctor prompt-audit, outdated prompts, old model prompts, after model upgrade, audit claude.md, claude.md too long, bloated instructions, stale instructions]
tags:
  activity: [meta, writing]
  object: [claude-code, codebase]
  technique: [memory, prompting, context-management]
status: active
alternatives: []
related: [skill-anthropic-claude-api, strat-code-wins-over-stale-instructions, feat-memory-claude-md, strat-anthropic-claude-code-best-practices, strat-one-agent-many-skills]
implements: [strat-lean-claude-md-agents-import, strat-harness-subtraction-per-model]
superseded_by: none
source_url: https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- `/doctor prompt-audit` (alias `/checkup prompt-audit`, v2.1.283+): audits your CLAUDE.md files, skills, agents and
  commands for prompting patterns written for older models (ALL-CAPS/IMPORTANT emphasis, "think hard", "keep going
  until done", forced delegation) and proposes cuts. Later versions put stale paths, stale commands and contradicting
  instruction files first and keep documented thinking keywords.
- `/checkup` is the alias of `/doctor` since v2.1.205 ("full setup checkup that can diagnose and fix issues"). Boris
  Cherny's announcement (Jul 2026, relayed on video) listed its scope: clean up unused skills/MCPs/plugins to save
  context, dedupe local vs checked-in CLAUDE.md, split a root CLAUDE.md into nested CLAUDE.md files + skills, turn off
  slow hooks, update Claude Code.
- `/doctor` itself (full setup checkup) also proposes trimming checked-in CLAUDE.md content Claude could derive from
  the codebase (v2.1.206+).
- API-side siblings in the claude-api skill: `/claude-api prompt-audit` (prompts, tool descriptions) and
  `/claude-api harness-audit` (agent loop code).
- `/doctor` checkup now also weighs context cost: lists skills, MCP servers and plugins with uses since install and
  estimated resident tokens, flags never-used ones (sample: 18 unused skills in 252 sessions; "skill menu roughly
  2.5x over its context budget"), dedupes local vs checked-in CLAUDE.md, offers to move process sections into skills.
  Anthropic's Jul 2026 context post points to `/doctor` to rightsize skills and CLAUDE.md.
- Plain `/doctor` plan seen on screen (Desktop, Opus 5.5, Nov 2026): install + settings files -> usage of skills, MCP
  servers, plugins -> CLAUDE.md duplication/shrink targets -> hook speed, permission settings and denial records ->
  npm leftovers, agents, skill frontmatter -> read-only report, then asks which changes to apply. Sample finding: a
  skill unused for 90 days keeps ~500 tokens resident; fixes would save ~750 tokens.

## When to use / not
- Use: after every model upgrade (Opus 5.5, Fable 5.2...), when a CLAUDE.md grew by accretion, before sharing skills.
- Not a substitute for judgment: keep what Claude can't see from code (e.g. "src/legacy still serves the mobile apps").

## Notes
- Anthropic (Nov 2026): with Opus 5.5, lines like "Think hard and be thorough", "IMPORTANT: always use X", "We're on
  Node 18" are unnecessary and can cause more tool calls and worse results; stack/"where to look" descriptions too.
- Replaces community reviewers such as ykdojo `/dx:review-claudemd` as the first choice (official, model-aware).

## Sources
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md (2.1.205, 2.1.206, 2.1.221, 2.1.283)
- https://www.youtube.com/watch?v=S2bgAvhOync (Eric Tech, 2026-11-26; /checkup tweet [09:48])
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, Anthropic, AI Engineer 2026-11-12; CLAUDE.md [03:19]-[04:08])
- https://www.youtube.com/watch?v=0RF9ml43ups (Nate Herk, 2026-11-22; /doctor description and report [10:07]-[10:26])
- https://www.youtube.com/watch?v=Pe0JfLJMvik (Kyle School, 2026-11-18, Korean non-developer lesson 3; /doctor plan and report [21:39]-[22:25])
