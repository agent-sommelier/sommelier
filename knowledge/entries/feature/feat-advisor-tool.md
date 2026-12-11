---
id: feat-advisor-tool
type: feature
title: Advisor tool (consult a stronger model at decision points)
summary: "/advisor opus|fable lets a cheaper main model consult a stronger advisor model server-side at hard decisions; experimental."
keywords: [advisor, consult stronger model, second opinion model, cheaper main model, cost saving, model pairing, advisor model, hard decisions, opus advisor, ask opus, get advice, check with stronger, smarter model help, escalate hard problems, escalate to opus]
tags:
  activity: [coding, meta]
  object: [claude-code, claude-api]
  technique: [model-selection]
status: watch
alternatives: [feat-effort-levels]
related: [strat-strong-model-for-delegated-agents, model-claude-fable-5-2, feat-claude-api-platform-tools]
superseded_by: none
source_url: https://code.claude.com/docs/en/advisor.md
signals: {official: yes}
stage: experimental
last_verified: 2026-12-11
---
## What
Experimental server-side tool: the main model calls an advisor (e.g. Fable 5.2 advising Opus 5.5 or Sonnet 5.5) when
it hits a hard decision. Set `/advisor <fable|opus|sonnet>`, `advisorModel` setting, or `--advisor opus`; `/advisor off`.
Advisor must rank at or above the main model. Transcript shows Advising -> Reviewed/Declined.

## When to use / not
- Use: run most turns on Sonnet/Opus for cost, but get Fable-level judgment on architecture or tricky bugs.
- Practitioner triggers to tell the worker: consult when committing to an approach, when stuck, and before calling
  it done (RoboNuggets); or explicitly "consult your advisor before ..., verdict + one regression test in <100
  words" with `claude --model sonnet --advisor opus` (ByteGrad). Each consult costs extra tokens.
- Not: when you already run Fable as main model; on Bedrock/Vertex Agent Platform/Foundry (unsupported).

## Notes
- Fable advisor requires usage-credit consent (run `/model fable` once). Billing at API rates / counts to plan usage.
- Disable entirely: `CLAUDE_CODE_DISABLE_ADVISOR_TOOL=1`.
- Server tool since Apr 2026 (Opus advising Sonnet/Haiku; claude.com/blog/the-advisor-strategy); Fable 5.1 is also a
  supported advisor. The Fable 5.2 launch (Nov 2026) promoted Fable as advisor/orchestrator.

## vs alternatives
- feat-effort-levels: deeper thinking on the same model instead of a second model.

## Sources
- https://code.claude.com/docs/en/advisor.md
- https://www.anthropic.com/claude-fable-and-mythos-5-2
- https://www.youtube.com/watch?v=nT_oMAIZ3P4 (RoboNuggets 2026-11-24; /advisor fable picker [10:34]-[10:59])
- https://www.youtube.com/watch?v=WH-CuZEQa_A (ByteGrad 2026-11-22; --advisor opus demo [13:34]-[14:31])
