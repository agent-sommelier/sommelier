---
id: strat-human-readable-agent-prs
type: strategy
title: Make agent PRs human-readable (walkthrough, layer-ordered diff, validation video)
summary: "Agent PRs: product change, code map, diff ordered DB->API->UI, video/screenshot validation; summary says which files to read."
keywords: [pr review, reviewability, walkthrough, semantic diff, validation video, review bottleneck, human readable, pr description, readable pr, layer-ordered diff, hard to review, huge pr, explain pr, review ai pr, understand changes]
tags:
  activity: [code-review]
  object: [github, codebase]
  technique: [verification, artifact]
status: active
alternatives: []
related: [strat-orchestrator-workstream-delegation]
superseded_by: none
source_url: https://www.youtube.com/watch?v=OU0iA4Xo3Xw
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
At agent scale, reading raw diffs in GitHub's alphabetical file order fails. Have the agent present each PR as:
1. Product change - what the user experiences now.
2. Code map - which areas/files were added, modified, removed.
3. Semantic diff in reading order (schema/DB -> API -> web app), each step explained; real diff hunks, never
   re-rendered code.
4. Validation artifact for UI changes: the agent runs the app and attaches a video or screenshots of the change.
The summary tells you WHERE to read deeply (core files); it does not replace reading critical code.

## How in Claude Code
- Ask in the PR prompt or a skill: "PR body = product change, file map, walkthrough ordered by layer, how you
  verified it (attach screenshots/recording)". Tools: skill-humanlayer-show-me (`/visual-pr`), artifacts
  (Boris Cherny attaches explanatory diagrams/interactive demos to complex PRs "so future Claudes have the context").
- Pair with fresh-context `/code-review` for bugs; this pattern is for the human reviewer's comprehension.

## When to use / not
- Use: teams reviewing many agent PRs; UI work; any PR a non-author must approve.
- Not: trivial PRs covered by risk-tiered auto-merge.

## Pros / Cons
- Pros: faster, more focused human review; intent captured for later sessions.
- Cons: extra tokens per PR; walkthrough can be confidently wrong - spot-check against the diff.

## Sources
- https://www.youtube.com/watch?v=OU0iA4Xo3Xw (Factory/Dex Horthy 2026-11-10; [18:14]-[19:22], [39:27]-[42:00], [47:52]-[49:20])
- https://news.ycombinator.com/item?id=49850929 (bcherny comment, ~Sep 2026: PR artifacts)
- https://www.youtube.com/watch?v=O7DN7V65F4k (Maddy Zhang 2026-12-06; relays the same post [04:45])
