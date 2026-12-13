---
id: strat-agent-pr-wip-limit
type: strategy
title: PR WIP limit + draft promotion + merge automation for agent swarms
summary: "Agents keep <=2 PRs open, promote drafts into free slots; a 15-min automation auto-merges approved green PRs and unsticks stalled checks"
keywords: [pr limit, concurrent prs, auto merge, draft promotion, review bottleneck, merge automation, open prs, too many prs, draft prs, merge queue, wip limit, stalled checks, prs piling up, agent swarm]
tags:
  activity: [code-review, devops, automation]
  object: [github]
  technique: [scheduling, verification]
status: watch
alternatives: [strat-human-readable-agent-prs]
related: [strat-anthropic-claude-code-best-practices, strat-orchestrator-workstream-delegation]
superseded_by: none
source_url: https://www.youtube.com/watch?v=OU0iA4Xo3Xw
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
When many agents ship PRs, 10-30 open PRs thrash CI and review bots and drown reviewers (37 PRs in one morning).
- WIP limit: at most 2 open (ready) PRs per stream; everything else stays draft. When one merges, promote the next
  draft into the free slot.
- Merge automation every ~15 min over open ready PRs: approved + 0 unresolved threads + no failing required checks
  -> enable squash auto-merge; stuck "waiting for status" > 30 min -> close/reopen and re-enable auto-merge;
  anything else -> leave it and log a one-line reason. Report to the coordinator, which promotes the next draft.
- Turn off the worker's own PR polling so the two loops don't overlap.

## Claude Code mapping
- `/steward` watches one PR's CI and comments (feat-ship-steward); GitHub auto-merge; a scheduled task or
  `/loop 15m` runs the merge sweep with `gh pr list/merge --auto`. Keep auto-merge to low-risk PRs (Anthropic's
  risk-tiered review in strat-anthropic-claude-code-best-practices).

## When to use / not
- Use: orchestrated streams producing several PRs a day; small teams with limited reviewers.
- Not: a single session's single PR (just /ship or /steward).

## Pros / Cons
- Pros: CI and reviewers see a steady trickle; stale drafts rebase cheaply before promotion.
- Cons: slows raw throughput; auto-merge needs trustworthy required checks and branch protection.

## Notes
- `watch`: only the principle has a second source; the 2-PR cap and the 15-min sweep come from one talk whose page gave
  no transcript in this run (December 2026). The second source has no measurements.
- Independent view: once agents make coding cheap, human code review becomes the constraint, so give review a visible
  column with a tight limit and lower downstream limits (Scrum.org, opinion piece, no figures).

## Sources
- https://www.scrum.org/resources/blog/you-need-tighter-wip-limits-ai (Mary Iqbal, Scrum.org, 2026-10-12; review as the new
  bottleneck, tight WIP limit on the review step; no numbers)
- https://www.youtube.com/watch?v=OU0iA4Xo3Xw (Factory/Dex Horthy 2026-11-10; WIP limit [26:37]-[27:08],
  [28:29]-[28:38]; merge automation text [30:25]-[30:55]; 37 PRs [56:00])
