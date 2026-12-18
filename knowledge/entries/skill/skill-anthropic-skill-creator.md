---
id: skill-anthropic-skill-creator
type: skill
title: skill-creator (Anthropic official)
summary: "Official meta-skill to create, edit and eval skills: drafts SKILL.md, runs test prompts, benchmarks and tunes the trigger description."
keywords: [make a skill, create skill, improve skill, skill eval, new skill, skill-creator, benchmark skill, tune skill description, skill not triggering, write skill.md, custom skill, test my skill, skill triggers, evaluate a skill, does my skill work]
tags:
  activity: [meta, ai-engineering]
  object: [claude-code]
  technique: [verification, skill]
status: active
alternatives: [skill-superpowers-writing-skills, skill-harness, skill-find-skills]
related: [strat-vet-third-party-skills]
superseded_by: none
source_url: https://github.com/anthropics/skills/tree/main/skills/skill-creator
install: "/plugin install example-skills@anthropic-agent-skills"
signals: {stars: 206664, last_commit: 2026-12-04, official: yes}
last_verified: 2026-12-11
---
## What
Interview -> draft SKILL.md -> run eval prompts with and without the skill (subagents) -> compare -> iterate;
includes description-optimization for better triggering. Bundled in Claude apps as `anthropic-skills:skill-creator`.

## When to use / not
- Use: turning a repeated workflow into a skill; measuring whether a skill actually helps.
- Not: for multi-agent team design (see skill-harness).

## Pros / Cons
- + Official, eval-driven, keeps skills small with progressive disclosure.
- - Eval loop spends many tokens (parallel subagent runs).

## vs alternatives
- skill-superpowers-writing-skills: TDD-style "pressure test" of a skill against subagents; prefer inside Superpowers.
- skill-harness: generates a whole agent team plus its skills; prefer for domain multi-agent setups.

## Sources
- https://github.com/anthropics/skills
