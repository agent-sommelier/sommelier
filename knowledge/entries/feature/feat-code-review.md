---
id: feat-code-review
type: feature
title: "Code review: /code-review, ultrareview and GitHub Code Review"
summary: "/code-review [low..max] reviews diff/PR locally; /code-review ultra = verified multi-agent cloud review; Team/Ent GitHub app reviews PRs."
keywords: [code review, ultrareview, pr review, find bugs, review settings, claude ship, review my pr, review diff, review before merge, github code review, cloud review, multi agent review, deep review, check code for bugs, bug hunt]
tags:
  activity: [code-review, testing, security]
  object: [github, codebase, claude-code]
  technique: [subagent, verification]
status: active
stage: preview
alternatives: [feat-ship-steward, strat-adversarial-multi-account-security-test, feat-github-actions]
related: [feat-dynamic-workflows, strat-human-readable-agent-prs, plugin-engineering, strat-review-system-eval-metrics]
implements: [strat-writer-reviewer-simplify-pass]
superseded_by: none
source_url: https://code.claude.com/docs/en/code-review-local.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- Local `/code-review` (alias `/review`), any plan: `/code-review [low|medium|high|xhigh|max] [target]` where target =
  branch, `main...feature`, `HEAD~15..HEAD`, PR number, path. Flags: `--fix` (apply findings), `--comment` (inline PR
  comments / GitLab note), `--max-findings <n>|all|default`. Last level is remembered. Folder-level `REVIEW.md` customizes.
- Ultrareview (research preview): `/code-review ultra` or `claude ultrareview [PR|base] --json --post`. Cloud
  multi-agent, findings independently verified, 5-15 min. Pro/Max/Ultra: 3 free runs, then usage credits (~$5-25 each).
  Limit 500 files / 8,000 changed lines. Not on Bedrock/Vertex/Foundry/ZDR.
- Code Review (GitHub managed service, Team/Enterprise): Claude GitHub App reviews PRs automatically or on
  `@claude review`; levels Quick/Standard/Deep; posts inline comments + "Claude Code Review" check; never approves/blocks itself.
  Enable per repo: claude.ai admin > Organization settings > Claude Ship (beta) > Review. Default focus: bugs that
  would break production; steer with team rules in `REVIEW.md`. Roll out on one repo first.
  How it works: finder agents search through different lenses; verifier agents check each finding (real? matters?
  nit? pre-existing?) and keep it only on agreement; output ranked by severity (bug / nit / pre-existing). Re-reviews
  after a fix focus on what changed, and one found bug triggers a search for the same pattern across the PR.
- `/security-review` and security scans are separate tools.

## When to use / not
- low = few high-confidence findings; high+ = broader, some uncertain. Use max/ultra only for high-stakes merges (costly).
- A fresh reviewer (not the session that wrote the code) catches more - Anthropic best practice.
- Claude Code team: every PR reviewed by Claude first, then humans by risk - typo/lint/docs/copy: none once checks are
  green; most changes: one reviewer; riskiest: more than one (pairs with Claude Approvals `seats: N`).
- Tuning any reviewer: strat-review-system-eval-metrics (incident-bug recall, action rate, rounds-to-pass).
- `/simplify` is for cleanups, not bugs.

## Notes
- `/eval-builder` (beta, paid plans, 2.1.347) tests `/code-review` on your past PRs and shows whether a `REVIEW.md`
  change helps; `/code-review --stack` reviews a branch stack with findings grouped by branch (2.1.352).
- `/rewind` doesn't undo background `--fix` edits; use git.
- Stop Claude auto-starting reviews: `skillOverrides: {"code-review": "user-invocable-only"}`.
- Before deploying a site, also run `/security-review` and ask Claude to try reading another user's data in your own
  app (practitioner tip "before you upload it, have Claude try to break in", https://youtu.be/FXmf7Du3564 [06:27]).

## vs alternatives
- feat-ship-steward: wraps commit/push/PR + review + CI watch. feat-dynamic-workflows: custom audit fan-outs.

## Sources
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (2.1.347, 2.1.352)
- https://code.claude.com/docs/en/code-review-local.md
- https://code.claude.com/docs/en/ultrareview.md
- https://code.claude.com/docs/en/code-review.md
- https://claude.com/product/code-review
- https://www.youtube.com/watch?v=ghg9q7ptPtg (Claude, "Claude Code Review, explained" 2026-12-10; how it works [00:20]-[00:40], re-review [04:03], setup [06:31]-[06:48])
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, AIE 2026-11-12; review tiers [14:37]-[15:10])
