---
id: feat-code-intelligence-lsp
type: feature
title: Code intelligence plugins (LSP) - diagnostics after edits and symbol navigation
summary: "Official *-lsp plugins connect a language server: Claude sees type errors right after edits and gets an LSP tool for definitions/references."
keywords: [lsp, language server, type errors, symbol navigation, go to definition, find references, diagnostics, lsp plugin, compile errors, code navigation, typescript errors, red squiggles]
tags:
  activity: [coding, debugging]
  object: [claude-code]
  technique: [static-analysis]
status: active
alternatives: [mcp-serena, plugin-understand-anything, tool-graphify]
related: [plugin-claude-plugins-official, strat-cost-reduction-checklist, tool-ast-grep]
implements: [strat-codebase-onboarding]
superseded_by: none
source_url: https://code.claude.com/docs/en/plugins/code-intelligence
install: "npm install -g typescript-language-server typescript; then /plugin install typescript-lsp@claude-plugins-official"
signals: {official: yes}
stage: ga
last_verified: 2026-12-11
---
## What
Install the language server binary, then the plugin: clangd-lsp, csharp-lsp, gopls-lsp, jdtls-lsp, kotlin-lsp, lua-lsp,
php-lsp, pyright-lsp, ruby-lsp, rust-analyzer-lsp, swift-lsp, typescript-lsp (Anthropic) and liquid-lsp (Shopify).
After each edit Claude gets "Found N new diagnostic issues" (Ctrl+O to read); a read-only `LSP` tool finds
definitions/references by symbol. Claude Code offers an "LSP plugin recommendation" when it sees a matching binary.
Other languages: write a plugin with `.lsp.json`.

## When to use / not
- Use: typed codebases (TS, Python with pyright, Go, Rust, Java, C#); large repos where grep floods context.
- Not: cloud sessions (servers are not started there); tiny scripts.

## vs alternatives
- mcp-serena: LSP-backed MCP with symbol-level edit/refactor tools; more capability, more setup.
- plugin-understand-anything / tool-graphify: human-facing architecture graphs rather than per-edit diagnostics.

## Notes
- Binary must be on PATH of the shell that starts `claude` (`Get-Command pyright-langserver` on Windows).
- Monorepos can show false "unresolved import" diagnostics; memory grows while indexing.

## Sources
- https://code.claude.com/docs/en/plugins/code-intelligence ; https://code.claude.com/docs/en/costs (fewer file reads)
