---
id: tool-oxlint
type: tool
title: Oxlint - fast Rust linter for JS/TS (encode agent mistakes as rules)
summary: "Rust JS/TS linter (~890 rules, claims 50-100x faster than ESLint); cheap enough to run per edit so agents self-correct against strict rules."
keywords: [linter, oxlint, typescript lint, javascript lint, static analysis, lint rules, ban agent patterns, eslint alternative, eslint, fast linter, enforce coding rules, lint on every edit, agent repeats mistakes, catch bad patterns]
tags:
  activity: [coding, code-review, frontend]
  object: [codebase]
  technique: [static-analysis, cli, verification]
status: active
alternatives: []
implements: [strat-stop-hook-quality-gate, strat-rule-plus-throwaway-skill-migration]
superseded_by: none
source_url: https://oxc.rs/docs/guide/usage/linter.html
install: "npx oxlint@latest   (migrate an ESLint config: npx @oxlint/migrate)"
signals: {stars: 23900, official: no}
last_verified: 2026-12-11
---
## What
Linter from the Oxc project (Rust toolchain for JS/TS). Docs: 885+ built-in rules, 50-100x faster than ESLint in
their benchmarks, type-aware linting (tsgolint / tsrs backends), JS plugins for ESLint-plugin compatibility (alpha).
`@oxlint/migrate` converts an ESLint config; `eslint-plugin-oxlint` turns off overlapping ESLint rules for a
gradual switch.

## When to use / not
- Use: TypeScript/JS repos worked on by agents - run it in a PostToolUse hook per edited file and in CI, so the
  agent gets instant feedback. Agents make strict rules cheap: Factory bans `useEffect` outright by lint rule and
  agents simply write it another way.
- Turn repeated human review comments into rules (strat-rule-plus-throwaway-skill-migration) so nobody says the same
  thing twice.
- Not: custom structural rewrites (tool-ast-grep); non-JS stacks.

## Pros / Cons
- Pros: speed makes per-edit gating painless; large built-in rule set; migration path from ESLint.
- Cons: not every ESLint plugin/rule exists; JS plugin API still alpha. Linters are "necessary but not sufficient" -
  they don't judge architecture.

## vs alternatives
- ESLint: biggest plugin ecosystem; slower. tool-ast-grep: language-agnostic pattern rules and codemods.

## Notes
- Factory and a Cloudflare engineer reportedly publish rule sets against recurring agent anti-patterns; repo names
  were not shown - unverified.

## Sources
- https://oxc.rs/docs/guide/usage/linter.html
- https://github.com/oxc-project/oxc
- https://www.youtube.com/watch?v=OU0iA4Xo3Xw (Factory/Dex Horthy 2026-11-10; Oxlint + no-useEffect [43:45]-[46:43])
