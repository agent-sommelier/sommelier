---
id: model-claude-opus-5-5
type: model
title: Claude Opus 5.5
summary: "Default model for most work and Claude Code (Sep 22 2026): long-running agentic coding, computer use; ~Fable 5.1 level at $4/$20 per MTok."
keywords: [opus, default model, coding model, agentic coding, computer use, opus 5.5, strong coding, opus or sonnet, best for coding, everyday model, long coding sessions, opus vs fable]
tags:
  activity: [coding, ai-engineering, architecture]
  object: [claude-api, claude-code]
  technique: [model-selection]
status: active
alternatives: [model-claude-sonnet-5-5]
superseded_by: none
source_url: https://platform.claude.com/docs/en/models/opus-5-5/overview
models: [claude-opus-5-5]
signals: {official: yes, released: 2026-09-22}
stage: ga
last_verified: 2026-12-11
---
## What
- API id `claude-opus-5-5` (Bedrock `anthropic.claude-opus-5-5`). Claude Code alias `opus`; default model on most plans.
- 1M context, 128K output (300K via Batch beta header `output-300k-2026-03-24`), cutoff Jun 2026.
- Adaptive thinking always on (can't disable); API default effort `medium`.
- $4 in / $20 out per MTok; cache read $0.20 (5%); 5m write $5, 1h write $8; min cacheable 512 tokens; fast mode $8/$40.
- Anthropic: performs at Fable 5.1 level on most work, 40% cheaper to run than Opus 5, >30% faster output,
  stronger prompt-injection resistance; Terminal-Bench 4.0 66.4%.

## When to use / not
- Use (default pick): multi-hour autonomous coding, large refactors, systems engineering, vision-heavy and computer-use
  workflows, knowledge work. Official docs: "start with Opus 5.5 for most workloads".
- Escalate to Fable 5.2 when Opus at higher effort still fails; drop to Sonnet/Haiku for speed/volume.
- Official ladder (Claude channel, Nov 2026): "Most of the time, the answer is Opus 5.5 on medium effort" (Claude
  Code picker default). If it falls short, raise effort first - a smaller step than switching model, and it usually
  keeps the prompt cache - then move up to Fable. Speed label: Moderate.

## Notes
- Prompting: start at medium effort, raise only on measured gains; remove "write your reasoning" instructions
  (can trigger `reasoning_extraction` refusals); in loops, treat text-only `end_turn` as a report, not completion.
- Most cybersecurity tasks are rerouted to Opus 4.8. Retirement not sooner than 2027-09-22.

## vs alternatives
- model-claude-fable-5-2: smarter, 2x price. model-claude-sonnet-5-5: faster, half price.

## Sources
- https://www.youtube.com/watch?v=C33hJGt-ySg (Claude, "Fable 5.2 or Opus?" 2026-11-11; [00:12]-[00:43])
- https://platform.claude.com/docs/en/models/opus-5-5/overview
- https://www.anthropic.com/claude-opus-5-5
- https://platform.claude.com/docs/en/about-claude/models/overview
