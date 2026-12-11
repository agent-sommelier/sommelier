---
id: feat-skills
type: feature
title: Claude Code Skills (SKILL.md)
summary: Reusable instruction packages Claude auto-loads by description or you run as /name; progressive disclosure keeps context cheap.
keywords: [skill, make a skill, slash command, custom command, reusable instructions, playbook, skill.md, skill frontmatter, create slash command, loads when relevant, package a checklist, auto loaded, teach claude a workflow, reuse a prompt, save my instructions]
tags:
  activity: [meta, automation]
  object: [claude-code]
  technique: [skill, context-management]
status: active
alternatives: [feat-subagents]
related: [strat-claude-app-context-layers, strat-one-agent-many-skills, strat-rule-plus-throwaway-skill-migration]
superseded_by: none
source_url: https://code.claude.com/docs/en/skills.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
A directory with `SKILL.md` (YAML frontmatter + instructions) plus optional scripts/reference files. Only the
description is always in context; the body loads when invoked (by Claude on a description match, or by you as `/name`).
Locations: `~/.claude/skills/<name>/` (personal), `.claude/skills/<name>/` (project), nested subdir `.claude/skills`,
plugin `skills/` (run as `/plugin:skill`), managed/enterprise dir. Custom slash commands are now just skills.

## Key frontmatter
`name`, `description` (only recommended field), `when_to_use`, `argument-hint`, `arguments`,
`disable-model-invocation` (user-only), `user-invocable: false` (hide from / menu), `allowed-tools`, `disallowed-tools`,
`model`, `effort`, `context: fork` (run in a forked subagent), `agent`, `background`, `hooks`, `paths`, `shell`.

## When to use / not
- Use: procedures you keep re-explaining, team workflows, deterministic scripts Claude should run.
- Not: always-true project facts (CLAUDE.md), hard enforcement (hooks), external system access (MCP).

## Notes
- description + when_to_use truncated at 1,536 chars in the listing; keep SKILL.md < 500 lines, link references 1 level deep.
- After compaction invoked skills are re-attached (first 5k tokens each, 25k total).
- `/skill-doctor` reports skill usage/health (v2.1.252+). Frontmatter > 64 KB is not loaded (v2.1.340).
- Skills are an open standard (Agent Skills, donated to Agentic AI Foundation Oct 2026); also usable in API/claude.ai.
- Bundled skills include `/batch`, `/code-review`, `/loop`, `/schedule`, `/workflow-authoring`.
  `/batch <instruction>` researches the repo, splits a big change into 5-30 independent units and shows a plan
  (reject / revise / accept / accept with auto mode); then one background subagent per unit in its own worktree
  implements, runs tests and opens a PR or reports. Use for one large mechanical change (JS -> TS, API v2 helpers);
  for bigger custom fan-out with cross-checking, feat-dynamic-workflows.
- Writing one: say what the job is AND when to use it (that triggers loading), how you do it incl. the step you
  always forget, and what done looks like. Best source: "turn what we just did into a skill" after a run that
  worked. New skills are picked up in the same session (no restart) and appear in the / menu.
- Lifecycle: keep a permanent skill describing only the end state; put transitions (migrations) in a temporary named
  skill and delete it when done - stale migration steps in a permanent skill mislead later runs. Skills raise
  tokens per run (2.6x on one migration benchmark); measure (strat-rule-plus-throwaway-skill-migration).
- When to make one (Kyle School): not for a one-off; after a task repeats 2-3 times, do it once with Claude and say
  "turn what we just did into a skill, ask me about anything unclear"; adapt downloaded skills to your style or delete them.
- Skills need not be procedures ("skills are just folders"): a data skill pointing at your customer/order tables; a
  brand skill (Anthropic's example `anthropic_brand/` with SKILL.md, docs.md, slide-decks.md, apply_template.py); a
  definition skill fixing what one word means to you ("punchy"); a one-line skill (grill-me). Other creation routes:
  chat on claude.ai ("make a skill named ..."; English names; Customize > Skills) and feat-cowork-record-a-skill.
  Prefer one agent + skills over many agents (strat-one-agent-many-skills).

## vs alternatives
- feat-plugins-marketplaces: bundle several skills/hooks/MCP for sharing; a single skill needs no plugin.
- feat-subagents: separate context + tool limits; skills run inline unless `context: fork`.
- feat-memory-claude-md: always loaded; skills load on demand.

## Sources
- https://code.claude.com/docs/en/skills.md
- https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills
- https://code.claude.com/docs/en/commands (/batch)
- https://www.youtube.com/watch?v=WH-CuZEQa_A (ByteGrad 2026-11-22; /batch demo [21:14]-[22:14], context: fork skill [05:31]-[06:56])
- https://www.youtube.com/watch?v=Jz4QT0vH-MU (Eric Tech 2026-11-22; writing skills [06:05]-[07:18])
- https://www.youtube.com/watch?v=BLXKd0IUqM8 (AI Engineer, Justin Poehnelt 2026-12-07; [06:38]-[08:26], [18:17]-[20:47])
- https://www.youtube.com/watch?v=Pe0JfLJMvik (Kyle School, 2026-11-18, Korean non-developer lesson 3; [13:33]-[21:38], [25:59]-[27:46], [29:20])
- https://www.youtube.com/watch?v=S2bgAvhOync (Eric Tech, 2026-11-26; non-procedural skills [05:21]-[06:09])
- https://www.youtube.com/watch?v=Z2alL7ve3bg (Greenkokki AI, 2026-11-14; claude.ai skill by chat [15:37]-[16:49])
