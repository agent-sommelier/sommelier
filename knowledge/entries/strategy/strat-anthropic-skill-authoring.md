---
id: strat-anthropic-skill-authoring
type: strategy
title: "Anthropic: Agent Skills authoring best practices"
summary: "Evals first; third-person what+when description; SKILL.md <500 lines, one-level refs; scripts for deterministic steps; test all models."
keywords: [write a skill, skill authoring, make a skill, skill guide, skill description, skill eval, new skill, skill best practices, skill.md structure, skill writing guide, skill guidelines, skill not triggering, skill too long, progressive disclosure]
tags:
  activity: [ai-engineering, writing, meta]
  object: [claude-code, claude-api]
  technique: [skill, context-management]
status: active
alternatives: []
related: [strat-kb-skill-description-triggers, strat-llm-app-evals]
superseded_by: none
source_url: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
signals: {official: yes}
last_verified: 2026-12-11
---
## What (actionable rules)
1. Build evaluations first: find real gaps, write >=3 scenarios, measure a no-skill baseline, then write the minimum.
2. Description: third person, says what it does AND when to use it (<=1,024 chars API; Claude Code listing truncates
   description+when_to_use at 1,536). Name <=64 chars, lowercase-hyphen, no "anthropic"/"claude".
3. SKILL.md body < 500 lines; reference files one level deep; table of contents for files > 100 lines.
4. Assume Claude is smart - cut explanations. Match freedom (high/medium/low) to how fragile the task is.
5. Bundle scripts for deterministic steps; say whether to run or read them; scripts handle their own errors.
6. Add checklists and validate -> fix -> repeat loops; plan-validate-execute for batch/destructive work.
7. Forward-slash paths, fully qualified MCP tool names (`Server:tool`), no time-sensitive facts.
8. Iterate with two instances (A writes, B uses); test on Haiku, Sonnet and Opus; audit third-party skills.

## When to use / not
- Whenever creating or editing a skill (also use the `skill-creator` skill and `/skill-doctor`).

## vs alternatives
- strat-kb-skill-description-triggers: focused on making descriptions trigger reliably.

## Sources
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- https://code.claude.com/docs/en/skills.md
