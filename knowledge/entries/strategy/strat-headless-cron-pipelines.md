---
id: strat-headless-cron-pipelines
type: strategy
title: Headless claude -p in cron CI and scheduled tasks
summary: "Run Claude non-interactively (claude -p, GitHub Action, /schedule, /loop) for recurring jobs - triage, reports, vault processing."
keywords: [headless, cron, scheduled task, ci automation, run automatically, recurring job, claude -p cron, scheduled pipeline, triage job, nightly report, unattended, nobody at keyboard, daily automatic run, while i sleep, every morning]
tags:
  activity: [automation, devops]
  object: [claude-code, github]
  technique: [headless, scheduling]
status: active
alternatives: []
related: [strat-ralph-loop-external-checks]
superseded_by: none
source_url: https://code.claude.com/docs/en/headless
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
- One-shot: `claude -p "<task>" --output-format json --allowedTools "Read,Grep,Bash(gh:*)" >> log.json`.
- Cron/Task Scheduler wrapper scripts for local jobs (e.g. process today's Obsidian daily note, summarise logs);
  append output to `logs/`.
- CI: Claude Code GitHub Action for PR review, `@claude` issue/PR mentions, failing-CI auto-fix PRs.
- In-app: `/loop 5m <prompt>` for polling inside a session; `/schedule` for cloud scheduled tasks (cron) that run
  without your laptop; desktop scheduled tasks for local ones.
- Polling with backoff (1, 2, 4 min) instead of tight loops (ykdojo tip 15).
- Always: least-privilege `--allowedTools`, budget/turn caps, outputs to files/PRs a human reviews.

## When to use / not
- Use: recurring, well-defined jobs with reviewable output (this ontology's weekly refresh is one).
- Not: tasks needing judgment calls mid-run; anything that posts/pays/deletes without a human gate.

## Pros / Cons
- Pros: work happens while you sleep; consistent; composable with shell pipelines.
- Cons: silent failures - add logging/alerts; credentials on unattended machines; usage burn.

## Notes
- In CI: feat-github-actions (anthropics/claude-code-action@v1; @claude mentions, prompt/skill on events or cron).

## Sources
- https://code.claude.com/docs/en/headless
- https://www.mindstudio.ai/blog/ai-second-brain-obsidian-claude-code-llm-wiki
- https://github.com/ykdojo/claude-code-tips (tip 15)
