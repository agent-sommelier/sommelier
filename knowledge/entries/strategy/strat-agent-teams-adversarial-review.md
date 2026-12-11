---
id: strat-agent-teams-adversarial-review
type: strategy
title: Agent teams for debate-style work - competing hypotheses and multi-lens review
summary: Experimental agent teams let teammates message each other; worth the 3-4x tokens mainly for parallel review and competing debug hypotheses.
keywords: [agent team, swarm, debate, parallel review, competing hypotheses, multi-agent, multi-lens review, agent teams review, devils advocate, parallel reviewers, different lenses, challenge each other, agents debate, argue options, team review]
tags:
  activity: [code-review, debugging, research]
  object: [codebase]
  technique: [subagent]
status: watch
alternatives: [strat-layout-contract-file-ownership, strat-writer-reviewer-simplify-pass, strat-parallel-sessions-worktrees]
related: [strat-anthropic-agent-and-tool-design]
superseded_by: none
source_url: https://addyosmani.com/blog/claude-code-agent-teams/
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
- Enable: `"env": {"CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"}` in settings. Lead session spawns teammates
  (own contexts), shared task list with dependencies, mailbox for teammate-to-teammate messages.
- Describe the team in plain language: "spawn 3 reviewers - security, performance, test coverage - and have them
  challenge each other's findings"; or "4 teammates each try to prove a different root cause".
- Keep the lead coordinating by saying so in the prompt ("wait for your teammates to complete their tasks before
  proceeding"); Shift+Tab only changes permission mode, which teammates inherit. Give each teammate its own files and
  5-6 tasks; put all needed context in the spawn prompt (no inherited chat).

## When to use / not
- Use: multi-lens review, competing debugging hypotheses, cross-layer features with clear owners, parallel research.
- Not: sequential tasks, same-file edits, routine work (single session or subagents are cheaper).

## Pros / Cons
- Pros: bias isolation between reviewers; real debate catches more than one reviewer.
- Cons: ~3-4x tokens; experimental (off by default); no /resume of in-process teammates; one team per session; teammates inherit
  the lead's permission mode (incl. skip-permissions).

## vs alternatives
- strat-layout-contract-file-ownership: plain subagents + contract file; cheaper, no debate.
- strat-writer-reviewer-simplify-pass: one reviewer pass; enough for most PRs.

## Sources
- https://addyosmani.com/blog/claude-code-agent-teams/ (2026-02-05)
- https://www.builder.io/blog/claude-agent-teams-explained-what-it-is-and-how-to-actually-use-it
- https://pub.towardsai.net/claude-codes-agent-teams-nine-months-later-20f28fd1abbd
