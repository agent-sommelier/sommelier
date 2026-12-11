# Fable 5.2 or Opus? When to use each model in Claude Code — Claude (official) (2026-11-11, 3:28, 584,191 views) — https://www.youtube.com/watch?v=C33hJGt-ySg
Trust: official Anthropic (Claude channel). Signal quality 4/5: short but authoritative model-selection guidance with an
official price/speed table and real Claude Code prompts on screen; little that is new vs the ontology's model entries,
but it confirms/sharpens the escalation order. Many frames are crossfades; clean frames re-grabbed under
scratchpad/extra/c33/ (m1.jpg prompts, m2.jpg subagent demo + model picker, m3.jpg Fable plan + 3-row table,
m5.jpg 4-row table with Haiku). Guide linked in description: https://claude.dev/blog/which-claude-model-should-you-build-with/

## Items
- [UPDATE feat-effort-levels + model-claude-opus-5-5] strategy — Official selection ladder: start Opus 5.5 medium; raise effort before changing model
  What: "Most of the time, the answer is Opus 5.5 on medium effort" - the recommended starting point for complex coding and
  knowledge work (Claude Code picker shows "Opus 5.5 Medium" as default). If the result falls short, first raise effort
  (demo: Medium -> High) - "a smaller step than changing the model, and it usually keeps the prompt cache". Ontology
  effort entry says "start at the model default; raise ... only when tasks measurably improve" but lacks the explicit
  "effort before model switch, preserves prompt cache" ordering.
  Evidence: [00:12-00:43] extra/c33/t38.jpg, t41.jpg (Opus 5.5 Medium -> High)  Confidence: high
  Proposed entry: (update) feat-effort-levels When-to-use: "escalate effort first (keeps prompt cache), then model".

- [UPDATE model-claude-fable-5-2] model — Fable 5.2: when to move up; give goal + non-negotiables
  What: Use Fable for ambitious, open-ended, loosely defined work across the whole codebase "with dozens of milestones and
  decisions nobody has written down", where judgment and accuracy matter; 2x Opus per-token price, "suited to work where
  quality is paramount". Prompt pattern shown: the goal + two non-negotiables, e.g. "Move the shop from one codebase to
  separate services. Checkout can't go down, and no order can be lost. Work out how to get there and test every step."
  Fable returned a 31-milestone plan (freeze contracts, API gateway, extract lowest-write service first, shadow traffic,
  dual-write, canary then ramp) and surfaced 2 decisions needing the human, then started. Before that, the user asked
  Opus-level question "Which of those would hurt most if we got it wrong?" to surface risk. Demo ran Fable 5.2 at Medium effort.
  Evidence: [00:45-01:28] extra/c33/t52.jpg, t75.jpg, t80.jpg, m3.jpg (u84-u88)  Confidence: high
  Proposed entry: (update) add "goal + non-negotiables + 'test every step'" prompt template to Fable When-to-use.

- [KNOWN model-claude-sonnet-5-5] model — Sonnet 5.5 for well-scoped work where speed/cost matter
  What: Bug with clear reproduction, "done" expressible in one sentence ("Fix issue 212 ... It's done when the reproduction
  passes."). Faster than Opus at half the price per token. Matches ontology.
  Evidence: [01:28-01:52] extra/c33/u110.jpg (Sonnet 5.5 Medium prompt)  Confidence: high

- [KNOWN model-claude-haiku-5-5] model — Haiku 5.5 for high-volume, cost-sensitive work via the API
  What: Summarization, classification, routing; example: inbox message labeling feature running on Haiku through the Claude
  API many times a day (built by Opus in Claude Code, runs on Haiku in prod). Price $0.10/$0.50 (prompts up to 100K
  tokens) - matches ontology.
  Evidence: [01:52-02:19] extra/c33/m5.jpg (table), t133.jpg/t140.jpg  Confidence: high

- [KNOWN model-*] model — Official comparison table (standard speed, $/MTok)
  What: Fable 5.2 ambitious open-ended technical work $8/$40 Moderate; Opus 5.5 complex coding & knowledge work $4/$20
  Moderate; Sonnet 5.5 well-scoped work at lower cost $2/$10 Fast; Haiku 5.5 high-volume cost-sensitive $0.10/$0.50 Fastest
  (prompts <=100K). Speed labels are new info (Fable and Opus both "Moderate").
  Evidence: [01:05, 01:36, 01:58] extra/c33/m5.jpg  Confidence: high
  Proposed entry: (minor update) add speed labels to model entries.

- [UPDATE strat-model-split-build-vs-polish] strategy — Official pattern: Fable leads, Sonnet subagents do scoped parts
  What: For a framework major-version migration across all packages: Fable leads from the main session (judgment: work out
  the plan, decide on breaking changes, check the whole shop works) and hands "upgrade package X, fix its tests" to Sonnet
  subagents running in the background. Prompt: "Upgrade the shop to the new major version of the framework. Lead from this
  session. Use Sonnet subagents to upgrade each package and fix its tests." The ontology entry has only practitioner
  evidence; this is the official endorsement (note: Lydia's talk uses Opus 5.5 for threads, this video Sonnet for
  per-package subagents - pick by scope).
  Evidence: [02:19-02:58] extra/c33/m2.jpg (t150, t160, t165)  Confidence: high
  Proposed entry: (update) add official source + prompt template; signals official: yes.

- [KNOWN feat-subagents] feature — Subagent definition
  What: "A separate Claude with its own context. It does one part of the job and reports back." Nothing new.
  Evidence: [02:42-02:54]  Confidence: high

- [KNOWN feat-permission-modes] feature — Claude Code desktop UI shows "Auto" mode by default in every demo
  Evidence: frames throughout (bottom-left "Auto")  Confidence: high

## Outdated / superseded claims
- None stated explicitly. Implied: jumping straight to the biggest model when results fall short; the official order is
  raise effort first (keeps prompt cache), then move up to Fable.

## Notable quotes (<=15 words each, at most 2)
- "Most of the time, the answer is Opus 5.5 on medium effort." — Claude channel [00:12]
- "It's a smaller step than changing the model, and it usually keeps the prompt cache." — [00:40]
