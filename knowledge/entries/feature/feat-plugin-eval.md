---
id: feat-plugin-eval
type: feature
title: claude plugin eval - official eval harness for plugins and skills
summary: "Runs plugin/skill eval cases in isolated headless sessions, 3 runs each, with vs without plugin (delta); regex/tool/LLM graders; CI gate."
keywords: [plugin eval, skill eval, evals, ab test, skill triggers and works, measure effect, regression test, eval harness, measure plugin, plugin a/b, eval cases, grader, ci gate, test my plugin, test my skill]
tags:
  activity: [testing]
  object: [claude-code]
  technique: []
status: active
alternatives: [skill-anthropic-skill-creator]
related: [strat-llm-app-evals, strat-anthropic-skill-authoring, strat-vet-third-party-skills]
implements: [strat-ab-test-skill-before-adoption]
superseded_by: none
source_url: https://code.claude.com/docs/en/plugin-evals
install: "claude plugin eval init (in the plugin root), then claude plugin eval ."
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- Suite in `evals/` inside the plugin: one directory per case with `prompt.md` (realistic user message; limits/tools in
  frontmatter) and graders (`graders/*.md` or `case.yaml`).
- Graders: `regex`, `tool_used` (e.g. the skill fired), `tool_order`, `file_exists` (free); `llm` and `baseline`
  (judge model, `--judge-model sonnet`).
- Each case runs 3x with the plugin and 3x without -> `WITH`, `W/OUT`, `Δ` (what the plugin contributed); case passes
  at `--threshold` (1.0 default). HTML report under `evals/results/<timestamp>/report.html`.
- `claude plugin eval init` interviews you and writes the cases; `--case X --runs 1 --ablation none` for quick
  iteration; mock MCP servers in `evals/mocks/<server>/<tool>.md`; fixtures via `--scaffold` scripts; CI gating.
- Works on a skills-directory plugin too, so a single third-party skill can be wrapped and tested.

## When to use / not
- Use: deciding whether a skill/plugin helps on your tasks (strat-ab-test-skill-before-adoption), regression after
  editing a skill or a model release.
- Not: free - each run uses your plan/API; cases x runs x 2 arms plus judge calls.

## vs alternatives
- skill-anthropic-skill-creator: iterates one skill inside a conversation with its own `evals/evals.json` (files not shared).

## Notes
- Privacy: on claude.ai plans the report is published as a private artifact by default; pass `--no-publish` to keep it
  local (prompts/fixtures may hold private material). `--threshold` gates only the WITH score; Δ is informational.
- Needs git >= 2.31 if git is installed. Runs as you (plugin MCP servers/scaffolds are not sandboxed) - only run suites you trust.

## Sources
- https://code.claude.com/docs/en/plugin-evals
