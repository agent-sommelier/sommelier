---
id: mcp-serena
type: mcp
title: Serena - semantic code navigation and editing MCP
summary: "LSP-backed MCP giving symbol-level find/refactor/edit tools so agents navigate large codebases with fewer tokens than grep+read."
keywords: [serena, code navigation, symbol search, refactoring, large codebase, semantic code navigation, find symbol, rename symbol, refactor large codebase, symbol level edits, huge codebase, fewer tokens]
tags:
  activity: [coding]
  object: [codebase]
  technique: [context-management, plugin]
status: active
alternatives: [tool-ast-grep, tool-graphify, plugin-understand-anything]
implements: [strat-codebase-onboarding]
superseded_by: none
source_url: https://github.com/oraios/serena
install: "/plugin install serena@claude-plugins-official"
signals: {stars: 32104, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-13
---
## What
Uses language servers (README: over 40 languages) to expose find_symbol, find_referencing_symbols, replace_symbol_body,
insert_after_symbol, project memories, onboarding. Partner plugin in the official marketplace.

## When to use / not
- Use on large or unfamiliar codebases where reading whole files wastes context.
- Less useful on small repos; Claude Code now also has official LSP plugins (typescript-lsp, pyright-lsp...) and the LSP tool.

## Pros / Cons
- + Precise symbol-level edits, big token savings on large repos, free/open source.
- - Many tools (context), language-server setup per language, its own dashboard process.
- - No token-saving benchmark exists in the repo; an independent review calls the efficiency claim qualitative and notes the shell tool has no sandbox.

## vs alternatives
- Official `*-lsp` plugins: lighter, diagnostics + navigation only; prefer if you just need go-to-definition.
- Code knowledge-graph tools (codegraph, graphify) are fast-growing watch candidates.
- mcp-context7: external library docs, not your code.

## Sources
- https://github.com/oraios/serena
- https://pantheon-org.github.io/agentic-context/analysis/oraios-serena/ (Agentic Context Research, 2026-04-13; source review of v1.1.1: accuracy bound by each language server, no token benchmark, unsandboxed shell tool, symbol-path addressing)
