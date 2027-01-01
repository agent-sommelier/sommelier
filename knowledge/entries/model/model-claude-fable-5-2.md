---
id: model-claude-fable-5-2
type: model
title: Claude Fable 5.2
summary: "Top-tier model (Nov 9 2026) for long-horizon agents and deep research; Opus 5.6 now beats it on launch evals at half the price."
keywords: [fable, best model, top model, long-running task, deep reasoning, deep research, fable 5.2, most capable model, smartest model, hardest problems, long-horizon, most powerful model, complex tasks, best reasoning]
tags:
  activity: [ai-engineering, research, coding, architecture]
  object: [claude-api, claude-code]
  technique: [model-selection]
status: active
alternatives: [model-claude-opus-5-5, model-claude-sonnet-5-5, model-claude-sonnet-5-6]
related: [strat-model-split-build-vs-polish, strat-orchestrator-workstream-delegation]
superseded_by: none
source_url: https://platform.claude.com/docs/en/models/fable-5-2/overview
models: [claude-fable-5-2]
signals: {official: yes, released: 2026-11-09}
stage: ga
last_verified: 2027-01-02
---
## What
- API id/alias `claude-fable-5-2` (Bedrock `global.anthropic.claude-fable-5-2`). Claude Code alias `fable` (v2.1.321+).
- 1M context, 128K max output, knowledge cutoff Jun 2026. Adaptive thinking always on; default effort `high` on API, `medium` in Claude Code.
- Price $8 in / $40 out per MTok; cache read $0.20 (2.5%); 5m write $10, 1h write $16; batch -50%; fast mode $16/$80.
- Step above Opus 5.5 on almost all evals (FrontierCode 2.0 xhigh 49.1% vs 45.5%); up to 30% faster than Fable 5.1.
- Opus 5.6 (2026-12-21) scores above Fable 5.2 on every benchmark of its launch table (FrontierCode 2.0 57.6% vs
  50.2%, Terminal-Bench 4.1 73.0% vs 68.0%); docs now say use Fable when evals of Opus 5.6 at higher effort fall short.
- Claude Mythos 5.2 = same model without extra cyber/bio safeguards, verified orgs only (same price).

## When to use / not
- Use: multi-hour agent sessions, multistep deep research, hard architecture/debugging, analysis to a finished doc/deck,
  when Opus 5.5 at higher effort still falls short. Also as Advisor/Orchestrator over cheaper models.
- Not: routine coding (Opus 5.5 is half the price), high-volume/latency tasks (Sonnet/Haiku).
- Official guidance (Claude channel, Nov 2026): move up to Fable for ambitious, loosely defined work "with dozens of
  milestones and decisions nobody has written down". Prompt = goal + non-negotiables + "test every step", e.g. "Move
  the shop to separate services. Checkout can't go down, and no order can be lost. Work out how to get there and test
  every step." (returned a 31-milestone plan and 2 decisions for the human). Strong at verifying its own output -
  good coordinator/judge (Projects: Fable coordinator, Opus 5.5 threads). Speed label: Moderate (same as Opus 5.5).
- DIY coordinator outside Projects (practitioner prompt for a Fable main session): "You are the manager of this
  project. Don't build, code, research or execute anything. Your job is to orchestrate: plan, spin up subagents,
  drive the strategy, interpret what they bring back and help with verification." Subagents on Opus/Sonnet keep
  Fable usage low and the main context clean. Cheaper variant: Opus/Sonnet worker + `/advisor fable`
  (feat-advisor-tool). See strat-orchestrator-workstream-delegation.
- Launch showcases (anthropic.com launch page): three devices from one paragraph (parts, PCB, 3D-printed case,
  software; boards manufacturable in under a day, worked without electrical changes); one engineer + 1,000+ Fable
  subagents for 8 days -> an OS prototype that boots on a laptop; 1,000 agents formalized the Fermat's Last Theorem
  proof in 30 h (Opus 5.5 with the same setup: 26% in 18 h). Vendor showcases, not benchmarks.

## Notes
- Forced tool use (`tool_choice` any/tool) returns 400; omit temperature/top_p/top_k.
- Requires 30-day data retention (not under legacy ZDR). On subscriptions Fable may draw usage credits and is capped
  (up to 50% of weekly limits on Pro/standard Team - launch promotion, Nov 2026; re-check); never the default model in Claude Code.
- Retirement not sooner than 2027-11-09.
- Practitioner reports (creator claims, top 50 X works Nov 9-15 2026): 48/50 built with Fable 5.2. Slow - hand it
  the whole request at once; cannot hear audio (humans should pick music); runs from $8.43 (10 min, precise spec)
  to ~$550 API-equivalent (8 h, 445M input tokens mostly cache reads); a ~$315-equivalent run exhausted a
  subscription's daily limit and resumed next day. Common pairing: Fable designs/directs, Opus 5.5 or Codex
  implements (strat-model-split-build-vs-polish). Medium effort sufficed for several big one-shot builds.
- Competitors seen in the same showcase (single anecdotes, no entries): Google Gemini 4 Carbon (with an Antigravity
  agent swarm, a virtual PC running Windows 11 ARM on a foldable phone in 2 h) and OpenAI GPT-6 Astra (judged
  ahead of Fable 5.2 on a same-prompt real robot-arm painting test: YAM arm, "Paint the Starry Night", human
  interventions disclosed). Re-check with benchmarks before model choice. SCHEMA keeps `model` entries to Claude
  models, so these stay a note; per-case detail (#19, #46) in research/videos/5xOdW1uoqLg-cases.md.

## vs alternatives
- model-claude-opus-5-6: the default since Dec 21 2026, half the price, higher on the launch evals.
- model-claude-opus-5-5: previous default, ~Fable 5.1 level at half the price.
- model-claude-sonnet-5-5: faster/cheaper everyday model.

## Sources
- https://platform.claude.com/docs/en/models/fable-5-2/overview
- https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6 (Opus 5.6 vs Fable 5.2 table)
- https://www.anthropic.com/claude-fable-and-mythos-5-2
- https://www.youtube.com/watch?v=C33hJGt-ySg (Claude, "Fable 5.2 or Opus?" 2026-11-11; Fable [00:45]-[01:28], table [01:05])
- https://www.youtube.com/watch?v=EuOg5f_Egns (Claude monthly 2026-11-23; launch [00:00]-[00:25]; 8-day OS demo = marketing claim)
- https://code.claude.com/docs/en/model-config.md
- https://www.youtube.com/watch?v=hdFfDdPXRVk (Nate Herk 2026-12-04; manager-only prompt [16:09]-[16:38])
- https://www.youtube.com/watch?v=ZDEwE2_lJcU (Layperson 2026-11-15; showcases [03:55]-[04:20], [09:36]-[10:03], [11:20]-[11:40])
- https://youtu.be/5xOdW1uoqLg (practitioner digest; #46 [02:04], #37 [06:32], #19 [14:11], #11 [17:22], #4 [21:00], numbers [23:21])
