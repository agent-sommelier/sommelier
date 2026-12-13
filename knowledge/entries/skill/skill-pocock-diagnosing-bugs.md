---
id: skill-pocock-diagnosing-bugs
type: skill
title: diagnosing-bugs (Matt Pocock)
summary: "Disciplined, phase-gated diagnosis loop for hard bugs and performance regressions: reproduce, isolate, hypothesise, verify."
keywords: [debugging, diagnose bug, performance regression, root cause, hard bug, reproduce bug, slow regression, diagnosing-bugs, stuck on bug, keeps failing, why it breaks, flaky bug]
tags:
  activity: [debugging]
  object: [codebase]
  technique: [verification]
status: active
alternatives: [skill-superpowers-systematic-debugging]
superseded_by: none
source_url: https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs
install: "claude plugin install mattpocock-skills@claude-plugins-official"
signals: {stars: 344276, last_commit: 2026-12-10, installs: 1000000, official: no}
last_verified: 2026-12-11
---
## What
Triggers on "diagnose", "debug this", broken/throwing/slow reports. Each phase must pass a gate before moving on,
preventing premature fixes.

## When to use / not
- Use: hard, flaky or slow-regression bugs where the first fix attempts failed; a pass/fail signal can be built.
- Not: obvious one-line bugs, where the phase gates add ceremony.

## vs alternatives
- skill-superpowers-systematic-debugging: near-identical intent, enforced via Superpowers' auto-trigger; prefer if using that suite.
- Built-in `engineering:debug` skill (Anthropic engineering plugin) is available in this environment as a no-install option.

## Sources
- https://github.com/mattpocock/skills ; https://skills.sh/
- https://dev.to/yimtheppariyapol/mattpocockskills-review-a-real-engineers-claude-160k-stars-4d3f (yim_rei, Jul 16 (year not shown); critical read of the SKILL.md files, not a run; praises building a clear pass/fail signal first, then hypotheses; notes the skill was renamed from diagnose)
