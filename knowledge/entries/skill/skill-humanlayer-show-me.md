---
id: skill-humanlayer-show-me
type: skill
title: HumanLayer show-me and visual-pr skills (visual code explanations, visual PR outlines)
summary: "/show-me explains current code topic via call trees, pseudocode, file trees or small HTML artifact; /visual-pr writes a visual PR outline"
keywords: [explain code, visual explanation, call tree, diagram, understand code, show me, pr description, visual pr, explain this code, pseudocode, code walkthrough, new to codebase, code flow, visual summary]
tags:
  activity: [coding, code-review, writing]
  object: [codebase, github, diagram]
  technique: [artifact]
status: active
alternatives: [skill-visual-explainer]
implements: [strat-human-readable-agent-prs]
superseded_by: none
source_url: https://github.com/humanlayer/skills
install: "npx skills add humanlayer/skills --skill show-me   (and --skill visual-pr)"
signals: {stars: 6100, license: MIT, official: no}
last_verified: 2026-12-11
---
## What
- `show-me` (`disable-model-invocation: true`, so only `/show-me <question>`): answers with concise visuals
  instead of paragraphs - pseudocode for logic, call trees for runtime flow, file trees, before/after sketches,
  or a focused HTML artifact. Demo: call tree from form click -> api.js -> server 503/201 -> state reset, and an
  annotated tree for a proposed duplicate-URL check.
- `visual-pr`: creates or updates a PR with a short visual outline for reviewers; the rpi skill hands off to it after
  implementation.

## When to use / not
- Use: understanding unfamiliar code paths, reviewing a plan before implementing, making agent PRs reviewable.
- Not: polished shareable reports or decks (skill-visual-explainer, artifacts).

## Pros / Cons
- Pros: tiny prompt, manual-only so no context cost until invoked; output is short.
- Cons: quality not benchmarked; visual-pr not demoed in the sources.

## vs alternatives
- skill-visual-explainer: heavier styled HTML pages/decks; better for stakeholder-facing explainers.
- feat-artifacts: built-in publishing; ask Claude directly for an explanatory artifact (Boris Cherny attaches such
  artifacts to complex PRs).

## Sources
- https://github.com/humanlayer/skills
- https://www.youtube.com/watch?v=WH-CuZEQa_A (ByteGrad 2026-11-22; show-me demo [15:43]-[17:34])
- https://www.youtube.com/watch?v=OU0iA4Xo3Xw (Factory/Dex Horthy 2026-11-10; repo tree [29:43]-[30:13])
