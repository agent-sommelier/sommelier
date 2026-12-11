---
id: feat-headless-agent-sdk
type: feature
title: "Headless claude -p and the Claude Agent SDK"
summary: "Run Claude Code non-interactively (claude -p, JSON/stream output, --bare) or embed it as a Python/TypeScript library for custom agents, CI."
keywords: [headless, non-interactive, agent sdk, ci integration, scripting claude, headless pipeline, structured output, json schema, claude -p, python sdk, typescript sdk, embed claude code, json output, run from script, call claude from code]
tags:
  activity: [automation, devops, ai-engineering]
  object: [claude-code, claude-api]
  technique: [headless]
status: active
alternatives: [feat-scheduled-tasks-cloud, tool-pi-coding-agent]
related: [feat-ship-steward, strat-agent-layer-choice]
implements: [strat-headless-cron-pipelines]
superseded_by: none
source_url: https://code.claude.com/docs/en/headless.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- `claude -p "<prompt>"`: `--output-format text|json|stream-json`, `--json-schema`, `--allowedTools`,
  `--permission-mode auto|dontAsk|acceptEdits`, `--permission-prompts none`, `--continue`, `--resume <id>`,
  `--append-system-prompt`, `--max-budget-usd`, `--worktree`, `--cloud` (run in cloud).
- `--bare`: skip hooks, skills, `.mcp.json`, CLAUDE.md; needs `ANTHROPIC_API_KEY`. Planned to become the `-p` default.
- Agent SDK (Python/TypeScript): same loop, built-in tools, hooks, subagents, MCP, permissions, sessions, skills,
  plugins, checkpointing, structured outputs, OpenTelemetry. Other languages: shell out to `claude -p --output-format json`.
- Hermetic "LLM as a function" call from a script (works with a subscription login, unlike `--bare`):
  `echo "$log" | claude -p --model sonnet --safe-mode --setting-sources '' --strict-mcp-config --tools ''
  --no-session-persistence --output-format json --json-schema "$schema"` - no user/project customizations
  (`--safe-mode`), no settings files, no MCP, no tools, no saved session; check `is_error`, read
  `structured_output` (e.g. classify build failures into {project, category enum, summary}).
- GitHub Actions / GitLab CI integrations build on this. `/install-github-app` lets `@claude` in issues/PRs open
  branches and PRs via anthropics/claude-code-action.

## When to use / not
- Use: CI jobs, batch scripts, pipelines, building your own agent product.
- Not: interactive exploratory work. For hosted, long-running agents without your own infra see feat-claude-managed-agents.

## Notes
- Without `--bare`, `-p` runs project hooks and `.mcp.json` servers even in untrusted folders - careful on untrusted repos.
- Pre-approve tools (allow rules) or use auto/dontAsk; `ultracode` keyword is ignored in `-p` prompts.
- Third-party products must use API keys (not claude.ai login) and can't brand as "Claude Code".
- `/claude-api harness-audit` proposes fixes for older harness code (v2.1.335).

## vs alternatives
- feat-scheduled-tasks-cloud: managed cron/API/GitHub triggers without your own infra.

## Sources
- https://code.claude.com/docs/en/cli-reference (--safe-mode, --setting-sources, --strict-mcp-config, --tools, --no-session-persistence; checked 2026-12-11)
- https://www.youtube.com/watch?v=WH-CuZEQa_A (ByteGrad 2026-11-22; hermetic -p script [08:28]-[09:47], @claude in issues [03:52]-[05:30])
- https://code.claude.com/docs/en/headless.md
- https://code.claude.com/docs/en/agent-sdk/overview.md
