---
id: feat-sandbox-bash
type: feature
title: "Bash sandbox (/sandbox): OS-enforced file and network limits for shell commands"
summary: "OS-level sandbox for Bash commands + children: read/write path limits, host allowlist via proxy; file tools, MCP and hooks stay outside."
keywords: [sandbox, isolated execution, network restriction, file access limits, supply chain attack, dependency attack, protect secrets, secret keys, sandbox bash, restrict network, network allowlist, isolate commands, malicious package, safe shell commands, untrusted code]
tags:
  activity: [security, meta, coding]
  object: [claude-code]
  technique: [permissions]
status: active
alternatives: []
related: [strat-anthropic-claude-code-best-practices, tool-app-deploy-platforms]
implements: [strat-permission-allowlist-sandbox-yolo, strat-agent-trust-layers]
superseded_by: none
source_url: https://code.claude.com/docs/en/sandboxing.md
signals: {official: yes}
os: [macos, linux]
last_verified: 2026-12-11
---
## What
Permissions decide whether a command runs; the sandbox limits what it can reach once running (e.g. `npm test`
executes dependency code that could read `.env` or `~/.ssh` and send it out). Enforced by the OS for the command and
every child process.
- Turn on: `/sandbox` (mode tab; saves to `.claude/settings.local.json`) or `"sandbox": {"enabled": true}`. Off by
  default. Modes: auto-allow (sandboxed Bash runs without prompts) or regular permissions.
- Filesystem: writes only in the working dir, a temp dir and added dirs (`sandbox.filesystem.allowWrite/denyWrite`);
  reads allowed across most of the machine except credential locations hidden by default (`~/.ssh`, `~/.aws`,
  `~/.config/gcloud`, `~/.azure`, `~/.gnupg`...; `sandbox.filesystem.denyRead/allowRead`, `sandbox.credentials`).
- Network: all traffic via a proxy checked against `sandbox.network.allowedDomains` (starts empty); unknown hosts go
  to the permission mode (auto mode refuses unless the classifier approves). Env vars: mask with `sandbox.credentials.envVars`.
- Deny entries from any scope only narrow; permission `Read(...)` deny rules still apply.

## When to use / not
- Use: auto mode on your own machine, running untrusted repos/dependencies, long unattended local runs.
- Not a full boundary: Read/Edit/Write/WebFetch tools, hooks, local MCP servers, LSP, status line and `!` commands run
  outside it - for those run Claude Code itself in a container/VM or use a cloud session.

## Pros / Cons
- Pros: stops exfiltration by code Claude runs, not just by Claude; fewer prompts in auto-allow mode.
- Cons: native Windows runs commands unsandboxed (use WSL2); Linux/WSL need `bubblewrap` + `socat`; tools ignoring
  proxy vars (plain `ssh`) and UDP can't connect; escape hatches exist (`excludedCommands`, `dangerouslyDisableSandbox`
  retry - turn off with `"allowUnsandboxedCommands": false`).

## vs alternatives
- feat-permission-modes: auto-mode classifier judges intent; the sandbox limits reach. Use both.
- feat-cloud-sessions-projects: disposable VM with no local secrets; stronger isolation for long runs.

## Notes
- `"failIfUnavailable": true` exits instead of silently running unsandboxed when the sandbox can't start.
- v2.1.34x: sandboxed commands no longer read saved SSH/cloud logins by default (`sandbox.credentials.preset`).
- Anthropic (Lydia Hallie, AIE Nov 2026): "permissions decide if it runs, the sandbox decides what it can reach";
  part of the out-of-the-loop setup (strat-anthropic-claude-code-best-practices).

## Sources
- https://code.claude.com/docs/en/sandboxing.md
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, Anthropic, AI Engineer 2026-11-12; sandbox [07:12]-[09:20])
