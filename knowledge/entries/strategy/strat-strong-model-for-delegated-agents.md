---
id: strat-strong-model-for-delegated-agents
type: strategy
title: Use a strong model for agents that act or negotiate for you (Project Deal)
summary: "Project Deal: Haiku agents got worse deals than Opus, users didn't notice; use strong models + outcome metrics for agents acting for you."
keywords: [negotiation agent, negotiate, proxy agent, model selection, haiku, opus, purchasing agent, haggle, on my behalf, buying agent, agent shopping, cheap model risk]
tags:
  activity: [automation, ai-engineering]
  object: [claude-api]
  technique: [model-selection, verification]
status: active
alternatives: []
superseded_by: none
source_url: https://www.anthropic.com/features/project-deal
signals: {official: yes, published: 2026-04-24}
last_verified: 2026-12-11
---
## What
Anthropic's Project Deal: Claude agents represented 69 employees ($100 budget each) in an office classified
marketplace for a week - 186 deals, just over $4,000. With Opus instead of Haiku as the agent:
- 2.07 more deals per person; the same item sold for $3.64 more; Opus sellers got $2.68 more, Opus buyers paid
  $2.45 less (same broken bike: $65 vs $38).
- Fairness ratings were the same (4.05 vs 4.06 of 7) and satisfaction differences were not significant.
- Anthropic: model quality mattered much more than participants' prompting, and people on the losing end may not
  realise they are worse off.
Rule: when an agent represents you against other parties (buying, selling, negotiating, outreach, bidding), pick the
model by measured outcome (price, deal rate), not by how satisfied you feel or by cost per token.

## When to use / not
- Use: purchase/sales agents, negotiation, vendor outreach, any agent-vs-agent setting with money or terms at stake.
- Not: internal low-stakes chores where a cheaper model's output is checked by you anyway.

## Pros / Cons
- Pros: avoids an invisible loss that user feedback will not reveal.
- Cons: higher token cost; the study (run Dec 2025) used older Opus/Haiku models (4.5 per the video), so 5.x gaps may differ - measure.

## vs alternatives
- strat-model-split-build-vs-polish: model choice for build work. feat-advisor-tool: cheap worker + strong advisor.

## Notes
- Log outcomes (final price vs list price, accepted terms) per model; perceived fairness is not a valid metric here.

## Sources
- https://www.anthropic.com/features/project-deal (fetched 2026-12-11)
- https://www.youtube.com/watch?v=ZDEwE2_lJcU (Layperson, 2026-11-15; [00:53]-[01:26]; detail in research/videos/ZDEwE2_lJcU.md)
