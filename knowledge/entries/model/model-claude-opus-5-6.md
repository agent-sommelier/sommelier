---
id: model-claude-opus-5-6
type: model
title: Claude Opus 5.6
summary: "Default model for most work and Claude Code (Dec 21 2026): long agentic coding, knowledge work; beats Fable 5.2 on launch evals at $4/$20."
keywords: [opus, default model, coding model, agentic coding, computer use, opus 5.6, strong coding, opus or sonnet, best for coding, everyday model, long coding sessions, opus vs fable, opus successor, newest opus, new opus model]
tags:
  activity: [coding, ai-engineering, architecture]
  object: [claude-api, claude-code]
  technique: [model-selection]
status: active
alternatives: [model-claude-sonnet-5-6, model-claude-fable-5-2]
superseded_by: none
source_url: https://platform.claude.com/docs/en/models/opus-5-6/overview
models: [claude-opus-5-6]
signals: {official: yes, released: 2026-12-21}
stage: ga
last_verified: 2027-01-02
---
## What
- API id `claude-opus-5-6` (Bedrock `global.anthropic.claude-opus-5-6`). Claude Code alias `opus` (and `best`) resolve to it;
  default model on Pro, Max, Ultra, Team and the Anthropic API (Enterprise stays on Opus 5.5 until the org allows 5.6).
- 1M context, 128K output, reliable knowledge cutoff Oct 2026. Adaptive thinking always on; API default effort `medium`.
- $4 in / $20 out per MTok (same as Opus 5.5); cache read $0.20; 5m write $5, 1h write $8; batch -50%.
  Fast mode up to 2.5x speed at $8/$40 (launched Dec 21 on both Google Cloud options; native platform "coming soon").
  On Foundry it needs the "Hosted on Anthropic" option.
- Launch evals (vendor, highest effort): FrontierCode 2.0 57.6% (Opus 5.5 47.3%, Fable 5.2 50.2%), Terminal-Bench 4.1
  73.0% (69.2%), AutomationBench 1.5 63.0% (27.0%). Above Fable 5.2 on every benchmark in the launch table.
- Anthropic: beats Opus 5.5 at default effort for similar or lower cost per task; coding dishonesty test 3.3% silent
  answer use vs 17.3% for Opus 5.5. New: builds 3D scenes, simulations and animated explainers in code.

## When to use / not
- Use (default pick): multi-hour autonomous coding, large refactors, systems engineering, vision-heavy and computer-use
  work, knowledge work. Official: "start with Claude Opus 5.6 for most workloads".
- Escalate to Fable 5.2 only when your own evals of Opus 5.6 at higher effort still fall short; drop to Sonnet 5.6 or
  Haiku 5.5 for speed and volume.
- Not (yet): orgs on zero data retention that are not eligible (30-day retention required, else 400); batch jobs that
  need >128K output (the 300K beta header has no effect); prompts that ask for full legal-review-style detail without
  saying so (it writes more concisely).

## Notes
- Breaking vs 5.5 (API): editing earlier turns with thinking blocks returns a 400 "bound to a different conversation"
  (also when an MCP server's tool list changes); new stop reason `schema_enforcement_failed`; most nonstandard schema
  keywords (e.g. `nullable`) return 400; MCP connector server names with a colon fail; `speed: "fast"` errors where
  unavailable; on Bedrock computer use needs `computer_toolset_20260801`.
- Behaviour: an effort level is not the same amount of thinking as on 5.5 (test levels); summarized thinking arrives
  after the reasoning; may read more than needed with search tools; may call tools before stating its plan; the API
  adds a note on its writing speed to the system prompt (counts toward context).
- More refusals in bio, frontier-LLM development and cryptanalysis categories; server-side fallback (beta) can retry
  on Opus 5.5, Opus 5 or Opus 4.8. Up to 256 strict tools (20 on Opus 5.5). Retirement not sooner than 2027-12-21.
- Pin the old model: `claude --model claude-opus-5-5` or `ANTHROPIC_DEFAULT_OPUS_MODEL=claude-opus-5-5`.
- Migration help: `/claude-api list what breaks moving to claude-opus-5-6. Don't edit code.` (skill-anthropic-claude-api).

## vs alternatives
- model-claude-fable-5-2: 2x price, default effort high; now behind Opus 5.6 on the launch evals.
- model-claude-sonnet-5-6: faster, half price, close on coding evals.

## Sources
- https://platform.claude.com/docs/en/models/opus-5-6/overview (ids, prices, cutoff, retirement)
- https://platform.claude.com/docs/en/models/opus-5-6/whats-new-opus-5-6 (breaking and behaviour changes, refusals)
- https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6 (benchmarks, fast mode, safety numbers)
- https://platform.claude.com/docs/en/about-claude/models/overview (recommendation, lineup)
- https://code.claude.com/docs/en/model-config.md (aliases, default per plan, pinning)
