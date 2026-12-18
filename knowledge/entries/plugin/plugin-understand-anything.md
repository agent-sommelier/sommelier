---
id: plugin-understand-anything
type: plugin
title: Understand-Anything (codebase knowledge-graph plugin)
summary: "Multi-agent pipeline turns a repo or docs into an interactive knowledge graph: /understand, dashboard, chat, diff impact, onboarding"
keywords: [codebase, code analysis, knowledge graph, onboarding, understand structure, dependencies, understand codebase, understand anything, interactive graph, diff impact, explain repo, repo dashboard, module relationships, new to codebase, how code fits]
tags:
  activity: [architecture, coding, research]
  object: [codebase, knowledge-base]
  technique: [subagent, retrieval]
status: watch
alternatives: [tool-graphify]
related: [skill-pocock-improve-codebase-architecture]
implements: [strat-codebase-onboarding]
superseded_by: none
source_url: https://github.com/KnowifyLab/Understand-Anything
install: "/plugin marketplace add KnowifyLab/Understand-Anything then /plugin install understand-anything"
signals: {stars: 96943, last_commit: 2026-12-18, official: no}
last_verified: 2026-12-18
---
## What
Commands: `/understand` (build graph; incremental later), `/understand-dashboard` (web UI with layers, search, node
details), `/understand-chat`, `/understand-explain`, `/understand-diff` (change impact), `/understand-onboard`,
`/understand-domain`, `/understand-knowledge` (LLM wiki). Graph saved to `.ua/knowledge-graph.json`; optional
read-only viewer via npx; graph can be committed for the team. MIT; also runs in Codex, Cursor, Gemini CLI.

## When to use / not
- Use: onboarding to an unfamiliar large repo, explaining architecture to humans, change-impact reviews.
- Not: precise symbol navigation while editing - feat-code-intelligence-lsp / mcp-serena are cheaper and exact.

## vs alternatives
- tool-graphify (watch): local AST graph, CLI/MCP, cheaper to build.
- mcp-serena / feat-code-intelligence-lsp: LSP symbol tools for the agent, not a human-facing map.
- strat-codebase-onboarding (active): official built-in recipe (overview prompts, Explore subagents, /init); start there.

## Notes
- watch: very popular (shareuhack top-31 #12) but not A/B-tested here; building the graph runs many subagents - check
  token cost on a mid-size repo first. Repo moved from Lum1104/ to Egonex-AI/, then to KnowifyLab/ (Dec 2026).

## Sources
- https://github.com/KnowifyLab/Understand-Anything (README 2026-12-18) ; https://www.shareuhack.com/en/tools/claude-skills-ranking
