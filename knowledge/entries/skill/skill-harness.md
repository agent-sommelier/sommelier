---
id: skill-harness
type: skill
title: Harness (revfactory) agent-team meta-skill
summary: "Meta-skill that designs a domain-specific agent team: defines specialized subagents and generates the skills they use."
keywords: [agent team, multi-agent, harness, generate skills, agent team design, domain agent team, generate subagents, team of specialists, specialist subagents, agent roles, design subagents, ai team setup]
tags:
  activity: [meta, ai-engineering]
  object: [claude-code]
  technique: [subagent, skill]
status: active
alternatives: [skill-superpowers-writing-skills]
superseded_by: none
source_url: https://github.com/revfactory/harness
install: "/plugin marketplace add revfactory/harness && /plugin install harness@harness-marketplace"
signals: {stars: 9447, last_commit: 2026-09-28, official: no}
last_verified: 2026-12-11
---
## What
Asks about the domain, proposes an agent architecture (pipeline, fan-out, reviewer loops), then writes
`.claude/agents/*.md` and matching skills. Korean author (revfactory); ranked #24 on Shareuhack.

## When to use / not
- Use: bootstrapping a repeatable multi-agent workflow (e.g. research -> write -> review).
- Not: a single skill; overkill and produces many files to maintain.

## vs alternatives
- skill-anthropic-skill-creator: one skill at a time with evals; prefer for a single capability.

## Notes
Last push 2026-09: slower cadence than core skill repos. Generated agents need human review.

## Sources
- https://github.com/revfactory/harness ; https://www.shareuhack.com/en/tools/claude-skills-ranking
