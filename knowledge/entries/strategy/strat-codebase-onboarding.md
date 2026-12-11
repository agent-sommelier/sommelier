---
id: strat-codebase-onboarding
type: strategy
title: "Understand an unfamiliar or legacy codebase fast"
summary: "Official recipe: overview prompt, then narrow; Explore subagents per area; /init a CLAUDE.md map; LSP plugin or Serena for symbols."
keywords: [codebase, onboarding, legacy code, understand structure, understand code, repo analysis, overall structure, unfamiliar codebase, new repo, explain this repo, codebase overview, how this works, where to start, code walkthrough, inherited project]
tags:
  activity: [architecture, coding, research]
  object: [codebase]
  technique: [subagent, memory, static-analysis]
status: active
alternatives: []
superseded_by: none
source_url: https://code.claude.com/docs/en/common-workflows
signals: {official: yes}
last_verified: 2026-12-11
---
## What
1. From the repo root run `claude` and ask "give me an overview of this codebase"; then narrow: "explain the main
   architecture patterns", "what are the key data models?", "how is auth handled?". Ask for a glossary of project terms.
2. Big repos: have Claude fan out the built-in Explore subagent (read-only; quick / medium / very thorough) per area
   or service, so only summaries reach the main context (feat-subagents).
3. Save the map: `/init` drafts a CLAUDE.md; trim it to build/test commands, layout and gotchas (feat-memory-claude-md).
   Monorepos: per-directory CLAUDE.md, `claudeMdExcludes`, `--add-dir`, sparse worktrees (large-codebases page).
4. Symbol navigation: install the language's `*-lsp` code-intelligence plugin (feat-code-intelligence-lsp) or mcp-serena
   for definitions/references instead of grep+read.
5. Optional: a code knowledge graph (plugin-understand-anything, tool-graphify; both watch) for visual maps.

## When to use / not
- Use: joining a project, reviewing an inherited/legacy repo, before a large refactor.
- Not: a file or two - just read them.

## Implemented by (steps 4-5)
- feat-code-intelligence-lsp / mcp-serena: symbol navigation (step 4); LSP plugin first, Serena for many languages.
- plugin-understand-anything: multi-agent knowledge graph + dashboard; heavier, watch.
- tool-graphify: local AST graph queried via MCP; good for repeated questions on a huge repo; watch.

## Sources
- https://code.claude.com/docs/en/common-workflows (Understand new codebases)
- https://code.claude.com/docs/en/large-codebases ; https://code.claude.com/docs/en/sub-agents (Explore)
