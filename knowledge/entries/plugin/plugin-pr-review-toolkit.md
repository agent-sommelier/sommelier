---
id: plugin-pr-review-toolkit
type: plugin
title: pr-review-toolkit and code-review (Anthropic official)
summary: "Official PR review plugins: specialist agents for comments, tests, error handling, types, simplify; code-review posts multi-agent reviews"
keywords: [code review, pr review, pull request, review agent, pr-review-toolkit, pr review agents, error handling review, type design review, multi-agent review, silent failures, github pr, test coverage gaps, stale comments, check my pull request]
tags:
  activity: [code-review, testing]
  object: [github, codebase]
  technique: [subagent]
status: active
alternatives: [skill-pocock-code-review]
superseded_by: none
source_url: https://github.com/anthropics/claude-plugins-official/tree/main/plugins/pr-review-toolkit
install: "/plugin install pr-review-toolkit@claude-plugins-official"
signals: {stars: 49572, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
- pr-review-toolkit: agents comment-analyzer, pr-test-analyzer, silent-failure-hunter, type-design-analyzer, code-reviewer, code-simplifier.
- code-review (`code-review@claude-plugins-official`): multi-agent PR review with confidence filtering; can comment on GitHub PRs.
- Related: code-simplifier, commit-commands (/commit, /commit-push-pr).

## When to use / not
- Use before merging non-trivial PRs, or to get targeted reviews (tests only, error handling only).
- Note Claude Code also ships built-in `/code-review` and `/security-review`; try built-ins first, add the toolkit for specialist lenses.

## Pros / Cons
- + Official, focused agents; you choose which lens to run.
- - Multiple agents = more tokens; findings still need human triage.

## vs alternatives
- plugin-claude-security: vulnerability-focused team; prefer for security audits.
- plugin-gstack: review + QA + evidence-carrying PRs; prefer for ship pipelines (watch).

## Sources
- https://github.com/anthropics/claude-plugins-official
