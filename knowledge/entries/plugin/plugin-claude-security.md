---
id: plugin-claude-security
type: plugin
title: claude-security and security-guidance (Anthropic official)
summary: "Official security plugins: claude-security agent team finds and fixes vulns; security-guidance warns after edits and runs Opus diff reviews."
keywords: [security, vulnerability, security review, secure code, claude-security, security-guidance, find vulnerabilities, fix vulnerabilities, security scan, insecure code, security warnings, warn on edit, is my code safe, security holes, sql injection]
tags:
  activity: [security, code-review]
  object: [codebase]
  technique: [subagent, hooks]
status: active
alternatives: [plugin-pr-review-toolkit, skill-trailofbits-skills, strat-adversarial-multi-account-security-test]
superseded_by: none
source_url: https://github.com/anthropics/claude-plugins-official
install: "/plugin install claude-security@claude-plugins-official"
signals: {stars: 49618, last_commit: 2026-12-11, official: yes}
last_verified: 2026-12-11
---
## What
- claude-security (v0.13.1): a team of agents that scans a codebase for vulnerabilities, validates findings, and proposes fixes.
- security-guidance (`/plugin install security-guidance@claude-plugins-official`): PostToolUse regex warnings after
  Edit/Write (~37 patterns), an LLM diff review on every Stop (newest Opus by default; `SECURITY_REVIEW_MODEL` picks
  a cheaper one), and an agentic review plus a live-key scan on git commit/push. Findings go back to Claude after the fact; no PreToolUse, so nothing is stopped before it runs.
  Needs Python 3.8+; the first session pip-installs the Agent SDK into the plugin data folder (the old
  `~/.claude/security` install was ~450 MB).
- CI: claude-security's own GitHub Action (`plugins/claude-security/CI.md`: PR review + scheduled whole-repo scan, API
  key or workload identity). The older anthropics/claude-code-security-review Action has had no push since 2026-02.

## When to use / not
- Use for pre-release audits, auth/payment code, or when handling untrusted input.
- Built-in `/security-review` covers a quick diff review; use claude-security for whole-repo depth.

## Pros / Cons
- + Official; pattern warnings are free and local.
- - security-guidance's per-turn diff review costs a model call (Opus by default) and sends diffs to the model endpoint;
  `ENABLE_STOP_REVIEW=0` keeps only the commit/push reviews.
- - Full scans are token-heavy; false positives need triage; not a replacement for SAST (Semgrep plugin exists).

## vs alternatives
- plugin-pr-review-toolkit: general quality review; prefer for everyday PRs.

## Sources
- https://github.com/anthropics/claude-plugins-official (plugins/security-guidance/hooks/hooks.json and README;
  plugins/claude-security/CI.md; checked 2026-12-11)
- https://github.com/anthropics/claude-code-security-review
