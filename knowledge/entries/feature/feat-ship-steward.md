---
id: feat-ship-steward
type: feature
title: "/ship, /steward, PR Steward and Claude Approvals (Claude Ship)"
summary: "/ship commits, pushes, opens PR, reviews it, watches CI/comments up to 7 days; /steward only watches; Approvals = policy-based PR approvals."
keywords: [ship, ready to ship, create pr, pull request, watch ci, auto fix, approval policy, steward, open a pr, claude approvals, babysit pr, fix failing ci, merge conflicts, watch pull request]
tags:
  activity: [code-review, devops, automation]
  object: [github]
  technique: [verification]
status: active
stage: beta
alternatives: []
related: [strat-agent-pr-wip-limit]
superseded_by: none
source_url: https://code.claude.com/docs/en/ship-command.md
signals: {official: yes}
last_verified: 2026-12-18
---
## What
- `/ship [low|medium|high|xhigh|max] [PR] [+botname] [origin/main]`: commit, push, open PR, run `/code-review`, then
  a "watch" that fixes CI failures, conflicts and review comments until merged/closed (up to 7 days). Never merges by design.
- Hosts: GitHub, GitLab, Bitbucket, Azure DevOps; self-hosted GitLab / Bitbucket Data Center via `/ship <repo-url>`.
  `/ship origin/develop` targets another base branch; default effort is `high`; no watch starts in plan mode.
- `/steward`: skip review, just watch your open PR. `/ship stop` ends a watch; it also ends when PR Steward labels the PR.
- Needs Claude Code v2.1.333+ for GitHub, v2.1.348+ for the other hosts; `gh` 2.63+, git 2.38+. User-typed only (Claude must not invoke them itself).
- PR Steward (managed) and Claude Approvals (public beta, Team/Enterprise, github.com): `.claude/approvals.yml`
  policy (rules with `paths`, `verdict: {claude: comments|approves, seats: N}`, `mode: observe`), billed in usage credits.

## When to use / not
- Use: get a branch to mergeable state without babysitting CI. Approvals: let low-risk paths merge with fewer humans.
- Not: repos where the watch running repo code with your credentials is unacceptable.

## Notes
- Watch needs auto mode for unattended work; not under bypassPermissions or background sessions.
- Approvals with `seats: 0|1` can merge without human review - review policy carefully (load `claude-approvals` skill first).
- Anthropic pattern (Nov 2026): every session ends in a PR; CI is the universal gate; turn on CI autofix; GitHub
  "merge when ready" only for low-risk PRs, decided per risk tier.
- Disable: `CLAUDE_CODE_DISABLE_SHIP=1` or `skillOverrides` off.

## vs alternatives
- feat-code-review: review only. feat-headless-agent-sdk: GitHub Actions for custom CI automation.

## Sources
- https://code.claude.com/docs/en/ship-command.md
- https://code.claude.com/docs/en/approvals.md
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, AIE 2026-11-12; CI/auto-merge [14:00]-[14:37])
