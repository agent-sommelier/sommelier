---
id: strat-kb-skill-description-triggers
type: strategy
title: Write skill descriptions that trigger reliably
summary: "Skills are chosen from name + description only; lead with the key use case, add real trigger phrases, stay under the cap, then measure."
keywords: [skill trigger, auto invoke, skill not triggering, skill description, trigger, invoke skill, trigger phrases, skill not loading, skill ignored, skill never runs, description wording]
tags:
  activity: [ai-engineering, meta]
  object: [claude-code]
  technique: [skill, prompting, context-management]
status: active
alternatives: [strat-lean-installed-skill-set]
superseded_by: none
source_url: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
signals: {official: yes}
applies_when: "writing or fixing a SKILL.md description, or a skill does not activate when expected"
last_verified: 2026-12-11
---
## What
Only `name` + `description` (+ `when_to_use`) sit in context; the body loads when the skill is invoked.
Claude Code truncates description + when_to_use at 1,536 chars in the listing, so the first clause matters most.

## How
- Third person, "what it does + when to use it": `Looks up X... Use when the user ...`.
- Put the primary trigger first; move long trigger-phrase lists to `when_to_use`.
- Include the words users actually type (both languages if bilingual) and distinctive nouns; conceptual phrasing
  activates less reliably than distinctive keywords.
- Avoid overlap with other skills' descriptions; if overlap is unavoidable, state precedence in both.
- Body: SKILL.md under 500 lines, references one level deep, procedures written as standing instructions
  (the body is injected once and not re-read; after compaction only the first 5,000 tokens are re-attached).

## Pros / Cons
- Pros: no infra; zero cost until triggered.
- Cons: still model-chosen; community tests show ~50% activation without hooks on conceptual prompts.

## vs alternatives
- strat-kb-push-retrieval-hooks: deterministic; use when measured activation is too low.
- strat-lean-installed-skill-set: user side - too many overlapping installed skills make the wrong one fire.

## Notes
- Measure: log `Skill` tool calls (PostToolUse matcher `Skill`) and compare with prompts that should have
  triggered. "Seeing a skill trigger tells you Claude found it, not that it did what you intended."
- Iterate Claude A (author) / Claude B (fresh user session) on real tasks; test with every model you use.

## Sources
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices
- https://code.claude.com/docs/en/skills
- https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- https://scottspence.com/posts/measuring-claude-code-skill-activation-with-sandboxed-evals
