---
id: skill-superpowers-code-review
type: skill
title: requesting / receiving-code-review (obra/superpowers)
summary: "Dispatches a reviewer subagent against the plan/requirements after each task, and teaches the agent to evaluate feedback critically."
keywords: [code review, request review, pr review, review feedback, receiving review, reviewer subagent, review each task, handle review comments, check my code, review my changes, second pair eyes, pushback on feedback]
tags:
  activity: [code-review]
  object: [codebase, github]
  technique: [subagent]
status: active
alternatives: [skill-trailofbits-skills]
part_of: plugin-superpowers
superseded_by: none
source_url: https://github.com/obra/superpowers/tree/main/skills/requesting-code-review
install: "/plugin install superpowers@claude-plugins-official"
signals: {stars: 335899, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
requesting-code-review sends git SHAs + requirements to a code-reviewer subagent; receiving-code-review
stops performative agreement ("You're absolutely right!") and requires technical verification of each comment.

## vs alternatives
- skill-pocock-code-review: two parallel reviewers (repo standards vs spec) side by side; prefer for branch/PR review on demand.
- skill-addyosmani-agent-skills (code-review-and-quality): five-axis checklist; prefer as a standalone pre-merge pass.
- skill-trailofbits-skills: security-focused review (differential-review, static-analysis).
- Claude Code's built-in `/code-review` and `/security-review` need no install; try them first.

## Sources
- https://github.com/obra/superpowers
