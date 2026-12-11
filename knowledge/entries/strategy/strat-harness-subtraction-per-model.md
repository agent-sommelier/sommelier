---
id: strat-harness-subtraction-per-model
type: strategy
title: Subtract harness layers on every model upgrade; measure tokens per solved task
summary: "On each new model, delete one harness layer (rules/tools/skills) and re-run evals; judge by tokens and $ per solved task, not just accuracy."
keywords: [harness, simplify harness, remove harness layers, new model, model upgrade, fewer tools, token efficiency, new model released, fewer rules, harness ablation, trim agent setup, tokens per solved task, cost per task, less scaffolding, overengineered setup]
tags:
  activity: [meta, ai-engineering, testing]
  object: [claude-code, claude-api, usage-cost]
  technique: [context-management, memory, verification]
status: active
alternatives: [strat-lean-claude-md-agents-import]
related: [tool-ccusage, strat-llm-app-evals]
superseded_by: none
source_url: https://youtu.be/AnUH-wLTizU
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
"Build to delete your code before the model does" (Philipp Schmid, Google DeepMind, AI Engineer Code Summit Nov 2026).
Each model generation absorbed a harness layer: fixed workflow order -> planning/todo tools -> file/search tools; his
2026 agent is bash + an image viewer (574 tokens at turn 0 vs 12.4k for a 16-tool 2025 agent).
1. After each model release (e.g. Opus 5.5, Fable 5.2), remove one layer: CLAUDE.md rules compensating old
   weaknesses, "always make a todo list" instructions, extra skills/MCP servers/plugins, slash commands that wrap
   what the model now does unprompted.
2. Re-run a small eval set (more than once per task - single runs are noisy); keep only what measurably helps.
3. Score by tokens per solved task, cache hit rate and $/task besides pass rate: on 350+ tasks four harnesses
   scored within 6 points but differed 39% in tokens and 2.3x in $/task ($2.33 vs $5.33).
Keep: deterministic hooks and the verifier (tests/lint) - those are not scaffolding the model absorbs.

## When to use / not
- Use: after a model upgrade; when a setup grew by accretion; when comparing setups (skills vs MCP, Code Mode on/off).
- Not: removing safety hooks/permissions to save tokens.

## Pros / Cons
- Pros: fewer tokens and turns, higher cache hits, less conflicting instruction.
- Cons: needs a repeatable eval; numbers are Gemini-measured, untested on Claude; small/fast models gain little
  (bash-only cut tokens 1.4-3.0x on the strong model, ~1x on the small one).

## Notes
- Claude Code measurement: `/cost`, `/context`, per-session tokens/cost via tool-ccusage, OTel token metrics.
- For API harnesses Anthropic's claude-api skill has a harness-audit mode; for Claude Code config use
  `/doctor prompt-audit` (feat-doctor-prompt-audit). Anthropic (Lydia Hallie, Nov 2026) gives the same advice:
  "optimize your environment for a specific model" after each upgrade.
- His next step "one tool that runs code" with typed MCP = Claude Code's feat-code-mode.
- Anthropic did this itself: >80% of Claude Code's system prompt removed for Claude 5-gen models, no eval loss
  (Thariq Shihipar, Jul 24 2026). Boris Cherny (YC Startup School 2026, relayed): every ~6 months delete your skills
  and check whether the new model does as well without them.
- Harness matters as much as model: LangChain changed only its harness (self-verification, tracing) and went
  52.8% -> 66.5% on Terminal Bench 2.0 (top 30 -> top 5; Vivek Trivedy, Feb 2026).

## Sources
- https://youtu.be/AnUH-wLTizU (AI Engineer, talk 2026-11-11; rebuilds [03:36], turn-0 tokens [05:51], table [07:15],
  model vs harness [13:08], closing [15:23]); https://www.philschmid.de/superhuman-bash
- https://claude.com/blog/the-new-rules-of-context-engineering-for-claude-5-generation-models (2026-07-24)
- https://www.youtube.com/watch?v=0RF9ml43ups (Nate Herk, 2026-11-22; Boris Cherny quote [09:05]-[09:37])
- https://www.youtube.com/watch?v=jz9mcLTkeUc (Parker Prompts, 2026-11-17; LangChain result [01:42]-[01:58])
