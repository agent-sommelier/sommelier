---
id: strat-cost-reduction-checklist
type: strategy
title: Spend less usage - ranked checklist (Claude Code)
summary: "Ranked: /usage and fix top row, /clear between tasks, right model, lower effort, cache-friendly habits, cheap subagents, CLI over MCP."
keywords: [cut costs, save usage, save tokens, usage limit, rate limit, spend less, cost, reduce cost, cost reduction, use fewer tokens, too expensive, running out of usage, burning tokens, make it cheaper]
tags:
  activity: [meta]
  object: [usage-cost, claude-code]
  technique: [context-management, effort]
status: active
related: [strat-prompt-cache-friendly-sessions, strat-handoff-doc-fresh-session, strat-lean-claude-md-agents-import, strat-model-split-build-vs-polish]
superseded_by: none
source_url: https://code.claude.com/docs/en/costs#reduce-token-usage
signals: {official: yes}
last_verified: 2026-12-11
---
## What
Highest impact first (each line -> its entry):
1. Measure: `/usage` attribution + recommendations, press `f` (feat-usage-costs-limits).
2. `/clear` between unrelated tasks; hand off via a short doc instead of dragging context (strat-handoff-doc-fresh-session).
3. Model per task: Opus for hard work, Sonnet for well-scoped tasks, `model: haiku` for simple subagents (model entries,
   strat-model-split-build-vs-polish).
4. Effort: lower `/effort` for routine work (feat-effort-levels).
5. Cache-friendly sessions: no mid-session model/tool churn, avoid long idle gaps (strat-prompt-cache-friendly-sessions).
6. Push verbose work (tests, logs, doc fetches) into subagents; trim output with hooks (feat-subagents,
   strat-compress-command-output-rtk).
7. Lean CLAUDE.md; move workflows into skills (strat-lean-claude-md-agents-import).
8. Prefer CLIs over MCP where equal; disable unused MCP servers (MCP tools are deferred by default already).
9. Code intelligence plugin for typed languages - fewer file reads (feat-code-intelligence-lsp).
10. Watch idle consumers: `/loop` tasks, background check-ins, agent teams (about 7x tokens in plan mode).
11. Last resort, watch status: terse-output skills (skill-caveman).

## When to use / not
- Use: hitting 5-hour/weekly limits, or API spend review. Not: at the cost of verification steps.

## Sources
- https://code.claude.com/docs/en/costs (reduce token usage, why usage climbs in a long session)
