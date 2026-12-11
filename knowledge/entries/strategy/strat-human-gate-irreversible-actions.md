---
id: strat-human-gate-irreversible-actions
type: strategy
title: Let agents read freely but gate irreversible or costly actions on a human
summary: "Explicit agent rules (e.g. Arduino Jeep AGENTS.md) - reads are free; irreversible actions or spend above a cap need human approval."
keywords: [risky actions, budget limit, safeguard, run ads, ad campaign, arduino, human approval, irreversible actions, spending cap, approval gate, ad spend, ask before acting, confirm before deleting, dangerous commands, agent spending money]
tags:
  activity: [security, automation, sns-management]
  object: [claude-code]
  technique: [hooks, permissions, prompting, human-gate]
status: active
alternatives: [strat-permission-allowlist-sandbox-yolo]
related: [strat-sns-self-improving-content-loop, tool-static-site-hosting, tool-app-deploy-platforms]
superseded_by: none
source_url: https://youtu.be/5xOdW1uoqLg
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
- #1 (1994 Jeep diagnosed via a $3 Arduino): the public AGENTS.md rule 1 is "Reading is safe; three things are not
  just reading. Ask before each one". Rule 2 "Wire color is not evidence": don't trust proxies, measure directly.
  Human did the wiring and driving; Claude Code diagnostics, Codex memory work.
- #7 (agent team running a Meta ad campaign through the browser UI, not the API): daily budget cap; anything above
  needs human approval (setup undisclosed, authenticity doubted - demo account).
- Fill-in template (video template 5-3): "Reading is free. For [irreversible action], say what you will do and ask
  every time. Above [amount] per day, I approve."
- Anthropic's one-line test (Lydia Hallie, Nov 2026): "if Claude gets this wrong once, can I take it back?" - no
  means a deny/ask rule, yes means leave it to the model.
- Bootstrap prompt (non-coding setups: newsletters, Gmail, Drive): "Interview me to set up the right layers of trust
  for this project. Ask a few questions at a time about the work you do for me. Sort each kind of action with one
  question: if you get it wrong once, can I take it back? If yes, go ahead without asking; if not (an email to my
  whole list, deleting a folder), block it so it never happens without my OK. Show me the full list before you
  change any settings."
- Implement it in layers: CLAUDE.md/agent rules state the policy; permission `ask` rules or a PreToolUse hook
  (exit 2 / `permissionDecision: ask`) enforce it for specific commands, URLs or MCP tools.

## When to use / not
- Use: hardware, money, ads, production systems, messaging/posting on your behalf, deletes.
- Not: sandboxed scratch work where everything is reversible (use auto mode / sandbox instead).

## Pros / Cons
- Pros: keeps autonomy for the 95% safe work; prevents the expensive 5% mistake.
- Cons: prompts interrupt long runs; prose rules alone are advisory - enforce with hooks/permissions.

## vs alternatives
- strat-permission-allowlist-sandbox-yolo: general permission setup; this entry is about domain-specific risk policy.

## Notes
- Counterexample (Nate Herk, Nov 2026): an Instagram routine auto-posts ~5 news carousels/day under "standing approval",
  with only an automated source re-check before posting; see the risk list in strat-sns-self-improving-content-loop.

## Sources
- research/videos/5xOdW1uoqLg-cases.md (per-case audit, 2026-12-11: #1 AGENTS.md rules, #7 budget cap)
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16: 50 top X works made with Fable 5.2, prompts and repos analysed;
  #7 [19:44], #1 [22:22]-[22:40], template 5-3 [22:50])
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, AIE 2026-11-12; [06:03]-[07:12])
- https://code.claude.com/docs/en/hooks
- https://www.youtube.com/watch?v=nT_oMAIZ3P4 (RoboNuggets 2026-11-24; trust-interview prompt on screen [06:32]-[06:43])
- https://youtu.be/FXmf7Du3564 (Honjaps, 2026-11-20: "only payments and passwords by my own hand" - payments, passwords, logins, transfers,
  submit buttons by hand [04:22], [05:06], [10:16])
- https://www.youtube.com/watch?v=9gZXj1dqp40 (Nate Herk, 2026-11-27, sponsored by Blotato; standing approval [03:01]-[03:11], source re-check [09:39])
