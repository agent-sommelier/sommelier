---
id: strat-slash-command-precomputed-context
type: strategy
title: Slash commands or skills with inline bash to precompute context
summary: "Turn repeated workflows (commit-push-pr, release, triage) into commands/skills whose inline bash gathers git state before Claude starts."
keywords: [slash command, custom command, repetitive task, commit and pr, turn into skill, commit-push-pr, inline bash, release command, turn into command, precomputed context, shortcut command, reuse workflow, same steps again, git context]
tags:
  activity: [automation, coding]
  object: [claude-code, github]
  technique: [skill, prompting]
status: active
alternatives: []
superseded_by: none
source_url: https://www.infoq.com/news/2026/01/claude-code-creator-workflow
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
- Boris Cherny's `/commit-push-pr` is used "dozens of times daily": the command file embeds
  ``!`git status` `` / ``!`git diff --stat` `` so the output is in the prompt before the model runs - no exploratory
  tool calls, faster and cheaper.
- Put them in `.claude/commands/` or as skills (`.claude/skills/<name>/SKILL.md`, can also be model-invoked);
  check into git so the team shares them.
- Good candidates: commit/PR, `/gha <url>` CI-failure debugging (ykdojo), release notes, interview-spec, handoff,
  weekly report, issue triage.
- Rule of thumb (ykdojo tip 41, marmelab): any instruction typed twice becomes a command/skill.

## When to use / not
- Use: workflows done >1x/week with stable steps.
- Not: one-offs; workflows still changing daily (write them down after they settle).

## Pros / Cons
- Pros: consistency, fewer tokens, shareable team knowledge.
- Cons: stale commands silently encode outdated process; too many commands = discoverability problem.

## Sources
- https://www.infoq.com/news/2026/01/claude-code-creator-workflow
- https://github.com/ykdojo/claude-code-tips (tips 27, 41)
- https://code.claude.com/docs/en/skills
