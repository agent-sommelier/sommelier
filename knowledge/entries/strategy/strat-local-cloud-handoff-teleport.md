---
id: strat-local-cloud-handoff-teleport
type: strategy
title: Move sessions between laptop cloud and phone
summary: Start cloud sessions with claude --cloud, pull them back with --teleport or /teleport; steer local ones from a phone with /remote-control.
keywords: [cloud session, teleport, remote control, mobile, from phone, background, move session, switch devices, continue elsewhere, laptop to cloud, hand off session, resume on laptop, laptop closed, cloud to local, run while away]
tags:
  activity: [meta, coding]
  object: [claude-code, mobile-app]
  technique: [cloud-session, worktree]
status: active
alternatives: [strat-parallel-sessions-worktrees]
superseded_by: none
source_url: https://code.claude.com/docs/en/remote-control
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
- Cloud sessions (claude.ai/code): sandboxed, start without your local env; good for parallel fire-and-forget work.
  Start one with `claude --cloud "<task>"` (`--remote` is a deprecated alias; one repo per session, each call runs in
  parallel); `claude -p "msg" --cloud <session-id>` queues a follow-up. `claude --teleport` (picker or `<session-id>`)
  or `/teleport` (`/tp`) pulls a cloud session into your terminal to finish locally; handoff is one-way (no
  push of an existing local session). Boris Cherny's daily pattern.
- Remote Control: `/remote-control` (`/rc`) or `claude remote-control --spawn=worktree --capacity=N` exposes a
  *local* session (your files, tools) to the Claude app/browser via URL or QR; `"remoteControlAtStartup": true`.
- Pattern: plan at the desk, let it run, approve/steer from phone; cloud for tasks needing no local setup.

## When to use / not
- Use: long runs while away; many parallel tasks; reviewing on the go.
- Not: tasks needing local secrets/hardware in the cloud; sensitive repos your org forbids in cloud sandboxes.
- Unsupported: `--cloud`/`--teleport` need a claude.ai sign-in (no API key or Console auth) and no Bedrock, Google
  Cloud Agent Platform (Vertex) or other 3P provider. Remote Control: no API key/`ANTHROPIC_AUTH_TOKEN`/apiKeyHelper,
  no Bedrock/Agent Platform/Foundry, no `ANTHROPIC_BASE_URL` other than api.anthropic.com, off under
  `DISABLE_TELEMETRY`/`DO_NOT_TRACK` and HIPAA/ZDR orgs; Team/Enterprise owners must enable it.

## Pros / Cons
- Pros: work continues off-desk; more parallelism without laptop load.
- Cons: cloud env differs from local (deps, env vars); remote approvals on a phone invite rubber-stamping.

## Sources
- https://code.claude.com/docs/en/remote-control ; https://code.claude.com/docs/en/claude-code-on-the-web (2026-12-11)
- https://www.infoq.com/news/2026/01/claude-code-creator-workflow
- https://github.com/ykdojo/claude-code-tips (tip 32)
