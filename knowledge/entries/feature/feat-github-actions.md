---
id: feat-github-actions
type: feature
title: Claude Code GitHub Actions (and GitLab CI/CD)
summary: "anthropics/claude-code-action@v1: @claude mentions in issues/PRs, or a prompt/skill on any event or cron; setup via /install-github-app."
keywords: [github actions, ci integration, ci auto fix, gitlab, mention claude, scheduled ci, claude-code-action, ci pipeline, install github app, pr bot, tag claude, issue to pr, review every pr, claude in ci, fix failing build]
tags:
  activity: [devops]
  object: [github]
  technique: [headless, scheduling]
status: active
alternatives: [feat-scheduled-tasks-cloud]
related: [feat-headless-agent-sdk, strat-agent-layer-choice, strat-secrets-handling]
implements: [strat-headless-cron-pipelines]
superseded_by: none
source_url: https://code.claude.com/docs/en/github-actions
install: "/install-github-app (in claude, repo admin) or copy examples/claude.yml"
signals: {stars: 10276, last_commit: 2026-12-10, official: yes}
stage: ga
last_verified: 2026-12-11
---
## What
- Interactive mode (no `prompt`): responds to `@claude` in issue/PR comments, reviews or new issues; replies in a comment.
- Automation mode (`prompt` set, can be `/skill` or `/plugin:skill`): runs on any event or `schedule` cron; results in
  the run log unless told to post. `plugin_marketplaces` + `plugins` inputs install plugins on the runner.
- Auth: `ANTHROPIC_API_KEY` or `CLAUDE_CODE_OAUTH_TOKEN` (subscription, `claude setup-token`), OIDC workload identity
  federation, or Bedrock/Vertex/Foundry via OIDC. `claude_args` passes CLI flags (`--max-turns`, `--model`, `--allowedTools`).
- Guards: triggering user needs write access; bots rejected unless in `allowed_bots`.
- GitLab: separate `gitlab-ci-cd` docs page (same idea in pipelines).

## When to use / not
- Use: issue -> PR automation, PR review with your own prompt/skill, daily repo reports in CI.
- Not: zero-config PR review (feat-code-review), or jobs that need your local machine (feat-scheduled-tasks-desktop).

## vs alternatives
- feat-code-review: managed automatic review, no workflow file. feat-scheduled-tasks-cloud: cron agents without CI minutes.

## Notes
- Costs: GitHub Actions minutes + tokens; set `--max-turns`, job timeouts, concurrency. Secrets only via GitHub
  Secrets. The Claude GitHub App asks broad permissions (shared with Code Review); a custom app can narrow them.

## Sources
- https://code.claude.com/docs/en/github-actions ; https://github.com/anthropics/claude-code-action ; https://code.claude.com/docs/en/gitlab-ci-cd
