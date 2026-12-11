---
id: strat-lean-installed-skill-set
type: strategy
title: Keep the installed skill set lean - one skill per job, prune overlaps
summary: "Overlapping skills compete for one request and each listed skill costs context; keep one per job, prune with /skill-doctor, call by /name."
keywords: [skill conflict, overlapping skills, prune skills, too many skills, wrong skill, conflict, wrong skill triggers, skill-doctor, uninstall skills, too many plugins, skill cleanup, remove unused skills, skill bloat]
tags:
  activity: [meta]
  object: [claude-code]
  technique: [skill, plugin, context-management]
status: active
alternatives: []
related: [strat-vet-third-party-skills]
superseded_by: none
source_url: https://code.claude.com/docs/en/skills.md
signals: {official: yes}
applies_when: "a different skill than intended fires, or many similar skills/plugins are installed"
last_verified: 2026-12-11
---
## What
User-side skill hygiene. Claude picks a skill from the name + description listing, so several skills for the same
job (e.g. three design skills) compete and the wrong one can fire first. The listing is also paid every turn: its
budget is 1% of the context window, and when it overflows Claude Code drops descriptions of the least-used skills,
removing the keywords they need to match.

## How
- One skill per job: before installing, check whether an installed skill already covers it; uninstall the loser
  after an A/B (strat-ab-test-skill-before-adoption).
- `/skill-doctor`: per-skill context cost and usage -> turn off what you never use. `/doctor` estimates the listing
  cost; `/context` Skills row shows its size after the budget.
- Keep but quiet: `skillOverrides` in settings -> `"name-only"` (no description), `"user-invocable-only"` (only `/name`),
  `"off"`. Plugin skills are not affected - manage them with `/plugin`. Own skills: `disable-model-invocation: true`.
- When two must coexist, invoke the one you want explicitly with `/name`.
- Bulk packs (53 marketing skills, 38 Pocock skills): install only the sub-skills you use where the installer allows.

## Pros / Cons
- Pros: more predictable triggering, smaller per-turn context, fewer third-party files to vet.
- Cons: fewer auto-triggered capabilities; you must remember `/name` for hidden ones.

## vs alternatives
- strat-kb-skill-description-triggers: author side (write descriptions that trigger and state precedence); this is
  the installer side.
- strat-vet-third-party-skills: security review of each install; complementary.

## Notes
- Practitioner anecdote: with several design skills installed, a different one than intended fired first.
- Budget knobs if you truly need many: `skillListingBudgetFraction` (e.g. 0.02) or `SLASH_COMMAND_TOOL_CHAR_BUDGET`.

## Sources
- https://code.claude.com/docs/en/skills.md (Troubleshooting: "Skill descriptions are cut short", "Skill triggers too often"; skillOverrides; Find unused skills)
- https://www.youtube.com/watch?v=XJILzLeuAfg (Eralnam / Boston Builder, 2026-11-25; overlapping design skills [21:45]-[22:09]; influencer)
