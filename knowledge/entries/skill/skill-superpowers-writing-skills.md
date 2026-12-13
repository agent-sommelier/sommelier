---
id: skill-superpowers-writing-skills
type: skill
title: writing-skills (obra/superpowers)
summary: "Superpowers meta-skill that writes new skills test-first: baseline failure with a subagent, write skill, re-test, close loopholes."
keywords: [write a skill, make a skill, skill writing, superpowers, writing-skills, test-first skill, skill tdd, harden skill, close loopholes, subagent baseline, baseline test, create custom skill, skill not followed, improve a skill]
tags:
  activity: [meta]
  object: [claude-code]
  technique: [subagent, verification, skill]
status: active
alternatives: []
part_of: plugin-superpowers
superseded_by: none
source_url: https://github.com/obra/superpowers/tree/main/skills/writing-skills
install: "/plugin install superpowers@claude-plugins-official"
signals: {stars: 335899, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
Applies TDD to process documentation: run a pressure scenario without the skill, watch the agent rationalize,
write the skill to block those rationalizations, re-run until compliant.

## When to use / not
- Use: discipline-enforcing skills (rules agents tend to skip).
- Not: reference/knowledge skills, where skill-creator's eval harness fits better.

## vs alternatives
- skill-anthropic-skill-creator: official, quantitative evals and description tuning; prefer as default.
- skill-harness: generates teams of agents plus skills; prefer for larger domain setups.

## Notes
Ships only as part of the Superpowers plugin (15 skills as of 2026-12 auto-trigger together; adds context each session).

## Sources
- https://github.com/obra/superpowers
- https://www.mejba.me/blog/superpowers-plugin-claude-code-review (Engr Mejba Ahmed, 2026-04-14, revised 2026-08-14; weekly user of Superpowers 6.3.0, no benchmarks; used writing-skills to build project-specific skills that fit the orchestration layer; little detail given)
