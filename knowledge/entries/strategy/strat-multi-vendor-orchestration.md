---
id: strat-multi-vendor-orchestration
type: strategy
title: Multi-vendor orchestration - a lead agent delegates to other vendors' models
summary: "Lead model briefs other vendors' models: delegated implementation, meta-prompt handoff, cross-model review, file-split work, routing skills."
keywords: [orchestration, multi-model, model split, codex, gemini, cross review, delegate, other vendors, delegate to codex, meta prompt, gpt, multi-vendor, use chatgpt too, chatgpt and claude, combine models]
tags:
  activity: [coding, meta, planning]
  object: [claude-code]
  technique: [subagent, model-selection, prompting]
status: watch
alternatives: [strat-one-agent-many-skills]
related: [strat-orchestrator-workstream-delegation, tool-t3-code]
superseded_by: none
source_url: https://www.youtube.com/watch?v=DIOWx683NdU
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
One AI calls another inside one workflow (not you hopping between chat windows). Patterns shown (Heodeu AI, in T3 Code):
1. Good-listener lead, strong-executor worker: the model that best understands intent writes the brief; a strong but
   literal model implements as a subagent ("... hand implementation to <model>"); the lead summarises. Watch for
   unrequested extras from the worker.
2. Meta-prompt handoff: "don't create the threads yet, write the prompts first", then spawn threads on different
   models (copy for X on one, a video script on Opus 5.5).
3. Builder != reviewer: N reviewers of another vendor at once, one lens each (bugs/exceptions, mobile usability,
   AI-looking copy/design), merged into one table (strat-cross-model-review-codex).
4. Parallel non-overlapping work split by file ownership (strat-layout-contract-file-ownership); with no model named
   workers inherit the lead's model. Faster, more tokens.
5. Codify a recurring delegation as a skill. Example "codex-research" (author's, text at hyunseob.me/orchestration):
   deep research always runs in an isolated Codex agent (latest model picked from the live list, no hardcoded id),
   rules per receiving agent (a delegated child never re-delegates), ask before changing defaults, never silently fall
   back, treat the user's expected conclusion as a hypothesis and look for counter-evidence.

## When to use / not
- Use: models differ in strengths for the job (prose in Korean, coding, motion); you hold several subscriptions with
  idle quota; heavy reading should stay out of the main context.
- Not: work that doesn't need splitting - every hand-off costs tokens and context (see strat-one-agent-many-skills).

## Pros / Cons
- Pros: uses each vendor's strength and spare quota; different-vendor review breaks same-model blind spots.
- Cons: several subscriptions; model rankings change monthly; no measurements beyond "faster, more tokens".

## Notes
- The author's model picks (Dec 2026, opinion): Gemini "Neon" as lead, GPT-6.2-Astra as executor, GPT-6.2-Sol for
  research/copy, Opus 5.5 for scripts. Re-check before copying.
- Tooling: tool-t3-code (threads across vendors), or `codex exec` / codex-plugin-cc from Claude Code.

## Sources
- https://www.youtube.com/watch?v=DIOWx683NdU (Heodeu AI, 2026-12-08; patterns [04:13]-[11:08], when/not [12:20]-[12:46]; detail in research/videos/DIOWx683NdU.md)
