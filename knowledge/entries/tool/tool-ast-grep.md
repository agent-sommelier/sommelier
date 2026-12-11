---
id: tool-ast-grep
type: tool
title: ast-grep - structural code search, lint rules and rewrite
summary: "Rust CLI that searches, lints and rewrites code by AST pattern with YAML rules and ignore lists; sub-second CI gate agents can't sneak past."
keywords: [static analysis, structural search, lint, lint rules, ban patterns, code rewrite, migration, ast-grep, ast, yaml rules, structural lint, instead of regex, code pattern search, bulk code change, replace across repo]
tags:
  activity: [coding, migration, code-review]
  object: [codebase]
  technique: [static-analysis, cli, verification]
status: active
alternatives: []
related: [tool-oxlint]
implements: [strat-rule-plus-throwaway-skill-migration, strat-scripted-batch-edits]
superseded_by: none
source_url: https://github.com/ast-grep/ast-grep
install: "npm i -g @ast-grep/cli   (or brew install ast-grep / pip install ast-grep-cli / cargo install ast-grep --locked)"
signals: {stars: 17100, license: MIT, official: no}
last_verified: 2026-12-11
---
## What
`ast-grep run -p 'Date.now()' -r 'Clock.now()'` matches code shape, not text (`$X`, `$$$` wildcards; tree-sitter
languages). Rules in YAML: `id`, `severity: error`, `message`, `rule: {pattern, inside: {pattern: Effect.gen($$$),
stopBy: end}}`, plus `ignores:` file lists; `ast-grep scan` runs them in CI; `fix:` turns a rule into a codemod.

## When to use / not
- Use: ban a pattern agents keep reintroducing; burn down a migration (strat-rule-plus-throwaway-skill-migration);
  precise bulk rewrites where sed/regex would hit comments or strings.
- Not: semantic checks needing types/data flow (use the compiler, tests or a type-aware linter).

## Pros / Cons
- Pros: deterministic, fast, Claude writes the rules easily (one speaker keeps ~100 in a monorepo); far more
  specific than generic linters.
- Cons: a rule only bans what you thought of; agents route around it unless paired with a skill and protected checks.

## vs alternatives
- strat-scripted-batch-edits: ad-hoc scripted edits; ast-grep makes the edit a reusable, enforced rule.
- mcp-serena: LSP symbol navigation/edits for the agent; ast-grep is pattern search + CI gate.

## Sources
- https://github.com/ast-grep/ast-grep (opened 2026-12-11)
- https://www.youtube.com/watch?v=BLXKd0IUqM8 (AI Engineer, Justin Poehnelt 2026-12-07; rules [05:58]-[06:34], [08:33]-[09:04], [22:14])
