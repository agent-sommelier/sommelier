---
id: skill-superpowers-executing-plans
type: skill
title: executing-plans (obra/superpowers)
summary: "Runs a written plan task by task in the session: TDD per task, a ledger of rulings, a branch not main, one fresh review at the end."
keywords: [execute plan, executing plans, run the plan, implement plan step by step, plan execution, follow the plan, carry out plan, task by task, inline execution, ledger, finish the plan, implementation plan, execute implementation plan, no check-ins]
tags:
  activity: [coding, planning]
  object: [codebase]
  technique: [verification]
status: watch
alternatives: [skill-humanlayer-rpi]
part_of: plugin-superpowers
superseded_by: none
source_url: https://github.com/obra/superpowers/tree/main/skills/executing-plans
install: "/plugin install superpowers@claude-plugins-official"
signals: {stars: 343683, last_commit: 2026-12-24, official: no}
last_verified: 2026-12-26
---
## What
- "Use when executing an implementation plan in the current session as the implementer yourself" (SKILL.md, v7.1.0).
  Takes a plan from superpowers `writing-plans` and runs every task without check-ins: TDD as the per-task gate
  (watch the test fail, then pass), every decision recorded as `Ruling: <what> - <why> - <cost if wrong>`, never on
  `main` (creates a branch first), and one fresh-context review of the whole branch at the end.
- Stops only for: an irreversible or destructive step, a security-sensitive action, a side effect outside the
  worktree (merge, push to a shared branch, publish), or a plan so broken every path is a guess.
- Companion `subagent-driven-development`: a fresh implementer subagent plus a review gate per task (costs more).

## When to use / not
- Use: a fully specified multi-task plan you want carried out to the end on a mid-tier model, with a record that
  survives compaction; harnesses without a subagent tool.
- Not: one-line fixes; when you want review after every task or the plan is long enough to hit compaction
  (subagent-driven-development); work with no written plan yet (write or brainstorm it first).

## Notes
- Publisher: Jesse Vincent (obra), third party, MIT · Access: files, shell and git in your repo · Main risk: runs
  many steps without asking; the skill itself says to stop before destructive or shared side effects.
- Ships inside plugin-superpowers (auto-triggered skills). `watch`: only the maker's repository was opened this run;
  a second independent source (a course deck) was found but could not be opened here.

## vs alternatives
- skill-humanlayer-rpi: research-plan-implement with human review between phases.
- plugin-superpowers: the bundle (brainstorming -> writing-plans -> executing-plans / subagent-driven-development).

## Sources
- https://github.com/obra/superpowers/blob/main/skills/executing-plans/SKILL.md (process, stop rules; read 2026-12-26)
