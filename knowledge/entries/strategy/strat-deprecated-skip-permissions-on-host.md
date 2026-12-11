---
id: strat-deprecated-skip-permissions-on-host
type: strategy
title: Outdated - run --dangerously-skip-permissions on your main machine
summary: "Habitual YOLO mode on the host to avoid prompts; replaced by auto mode + allowlists, and by containers/sandbox for unattended runs."
keywords: [yolo mode, skip permissions, dangerous mode, outdated, deprecated, dangerously-skip-permissions, no permission prompts, yolo on host, main machine, yolo on my machine, is yolo safe, too many prompts, stop asking permission, bypass permissions]
tags:
  activity: [security, meta]
  object: [claude-code]
  technique: [permissions]
status: deprecated
alternatives: []
related: [strat-permission-allowlist-sandbox-yolo]
superseded_by: strat-permission-allowlist-sandbox-yolo
source_url: https://www.infoq.com/news/2026/01/claude-code-creator-workflow
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What (old practice)
`alias cc='claude --dangerously-skip-permissions'` for everything, because approval prompts were tedious.

## Why outdated
- Auto mode now auto-approves routine actions with a risk classifier, and allowlists remove most remaining prompts.
- Agent teams/subagents inherit the lead's mode, so a skip-permissions host session spreads the risk.
- Prompt-injection from web pages/files makes unrestricted host access a real exposure.
- Practitioners (incl. Claude Code's creator) use skip-permissions only inside sandboxes for long tasks.

## Replaced by
- strat-permission-allowlist-sandbox-yolo

## Sources
- https://www.infoq.com/news/2026/01/claude-code-creator-workflow
- https://github.com/ykdojo/claude-code-tips (tips 19, 31)
- https://addyosmani.com/blog/claude-code-agent-teams/
