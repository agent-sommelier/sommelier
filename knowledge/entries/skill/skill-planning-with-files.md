---
id: skill-planning-with-files
type: skill
title: planning-with-files (Manus-style persistent planning)
summary: "Keeps task_plan.md, findings.md and progress.md on disk so long tasks survive compaction, crashes and session restarts."
keywords: [plan file, task plan, long-running task, progress tracking, planning, planning with files, task_plan.md, persistent plan, survive compaction, findings.md, plan on disk, progress in files, loses track, forgets the plan, resume after crash]
tags:
  activity: [planning, meta]
  object: [codebase]
  technique: [context-management, memory]
status: active
alternatives: [skill-superpowers-brainstorming, skill-pocock-to-spec]
implements: [strat-task-start-playbook]
superseded_by: none
source_url: https://github.com/OthmanAdi/planning-with-files
install: "npx skills add OthmanAdi/planning-with-files --skill planning-with-files -g"
signals: {stars: 28473, last_commit: 2026-12-09, official: no}
last_verified: 2026-12-11
---
## What
Implements the "filesystem as working memory" pattern: plan, findings and progress files are re-read before
decisions; hooks remind the agent to update them.

## When to use / not
- Use: multi-hour or multi-session tasks, research sprints, anything likely to hit compaction.
- Not: short edits (file overhead).

## vs alternatives
- skill-superpowers-brainstorming: design-then-plan before coding; prefer when the spec is unclear.
- skill-pocock-to-spec: turns a grilling session into a spec + tickets; prefer for feature work in a tracker.

## Notes
Uses hooks; review them. Plan files land in the project root (add to .gitignore if unwanted).

## Sources
- https://github.com/OthmanAdi/planning-with-files ; https://www.shareuhack.com/en/tools/claude-skills-ranking
