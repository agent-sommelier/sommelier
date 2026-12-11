---
id: strat-cross-model-review-codex
type: strategy
title: Cross-model review - have Codex or Gemini review Claude's plan and diffs
summary: A different model reviews Claude's plan or diff cold (no transcript) to break same-model sycophancy; can be wired as a blocking Stop hook.
keywords: [cross-check, codex review, second opinion, another model, code review, plan review, gemini review, cross-model review, another model review, sycophancy, independent review, second ai, catch blind spots, agrees too much]
tags:
  activity: [code-review, testing]
  object: [codebase, github]
  technique: [hooks, model-selection, verification]
status: active
alternatives: [strat-writer-reviewer-simplify-pass, strat-multi-vendor-orchestration]
related: [tool-t3-code, strat-stop-hook-quality-gate]
superseded_by: none
source_url: https://zackproser.com/blog/codex-reviews-claudes-diffs
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
- Manual: run `codex exec` / `gemini` on `git diff` with an adversarial brief; or Trail of Bits' `second-opinion`
  skill; or OpenAI's official `codex-plugin-cc` (2026-03) inside Claude Code.
- Automatic (Zack Proser, 2026-06): Stop hook `codex-review.sh`
  1. diff vs `git merge-base HEAD origin/main` (add `git add -N` for new files);
  2. skip if <25 changed lines and no hot paths (auth, billing, migrations, infra, .sql);
  3. prompt = adversarial brief + task + changed files + diff; `timeout 60s codex exec --json -`;
  4. JSON verdict approve/comment/block; `block` -> exit 2 so Claude must address findings; fail closed on errors.
- Plan review variant: send the plan to Codex before approving plan mode.
- Where models disagree is where the human should read the code.
- Parallel multi-lens variant (UI work, Heodeu AI): "not the model that built it - launch three <other-vendor> subagents
  at once, reviewing separately for 1) real bugs/exception handling 2) mobile layout/usability 3) AI-looking copy or
  design; merge into one table", then fix. An orchestrator app (tool-t3-code) does this without scripting `codex exec`
  (strat-multi-vendor-orchestration). Design judging with a score bar: strat-blind-critic-subagent.

## When to use / not
- Use: risky diffs, security/billing paths, plans for big changes.
- Not: trivial edits (gate by size); when you lack a second provider account.

## Pros / Cons
- Pros: catches blind spots the author model shares with its own reviewer; cheap per diff.
- Cons: two subscriptions; noise/false blocks; latency on every Stop.

## vs alternatives
- strat-writer-reviewer-simplify-pass: same-model fresh-context review; no extra vendor.

## Sources
- https://zackproser.com/blog/codex-reviews-claudes-diffs
- https://trailofbits.com/skills/second-opinion/
- https://www.mindstudio.ai/blog/openai-codex-plugin-claude-code-cross-provider-review
- https://www.youtube.com/watch?v=DIOWx683NdU (Heodeu AI, 2026-12-08; parallel lenses [07:27]-[08:25])
