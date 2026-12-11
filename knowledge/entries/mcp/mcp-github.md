---
id: mcp-github
type: mcp
title: GitHub MCP Server (official)
summary: "GitHub's official MCP: issues, PRs, reviews, Actions, code search, security alerts via remote OAuth or local Docker with a PAT."
keywords: [github, github issues, pr, pull request, github actions, github mcp, github api, security alerts, github code search, repo search, open a pr, create issue, repo access, ci status]
tags:
  activity: [coding, code-review, devops]
  object: [github]
  technique: []
status: active
alternatives: []
related: [tool-static-site-hosting, strat-secrets-handling]
superseded_by: none
source_url: https://github.com/github/github-mcp-server
install: "/plugin install github@claude-plugins-official"
signals: {stars: 35121, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
Official server with toolsets (repos, issues, pull_requests, actions, code_security, discussions...). Remote endpoint
(api.githubcopilot.com/mcp) with OAuth, or `ghcr.io/github/github-mcp-server` Docker with `GITHUB_PERSONAL_ACCESS_TOKEN`.

## When to use / not
- Use for cross-repo issue/PR work, review comments, Actions logs, org-wide code search.
- For local repo ops, `gh` CLI via Bash is often cheaper in tokens and is often already authenticated.

## Pros / Cons
- + Official, granular toolsets (`--toolsets` / read-only mode) to cut context and risk.
- - All toolsets enabled = very large tool list; PAT scope = blast radius.

## Notes
- Use fine-grained PATs, read-only mode where possible, separate tokens per project.
- Prompt injection via issue/PR text from strangers is a known vector; keep write actions on approval.

## Sources
- https://github.com/github/github-mcp-server
