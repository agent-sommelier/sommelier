---
id: feat-claude-managed-agents
type: feature
title: "Claude Managed Agents (Claude Platform, beta): hosted agent harness and sandboxes"
summary: "Anthropic-hosted agent harness via API (beta): agents, environments (cloud/self-hosted sandbox), stateful sessions, tool policies, vaults."
keywords: [managed agents, hosted agents, agent platform, deploy an agent, long-running agent, tool policy, agent sandbox, stateful sessions, vaults, host my agent, cloud agent hosting, agent runs for hours, secure sandbox]
tags:
  activity: [ai-engineering, automation, architecture]
  object: [claude-api]
  technique: [subagent, memory, mcp, permissions, cloud-session, human-gate]
status: active
alternatives: [feat-headless-agent-sdk, feat-cloud-sessions-projects]
related: [feat-dynamic-workflows, feat-managed-agents-dreams, strat-agent-trust-layers, strat-agent-layer-choice]
superseded_by: none
source_url: https://platform.claude.com/docs/en/managed-agents/overview
signals: {official: yes}
stage: beta
last_verified: 2027-01-02
---
## What
API product (beta header `managed-agents-2026-04-01`, on by default for API accounts; also Bedrock, Claude Platform on
AWS, Google Cloud). Four concepts: **Agent** (model, system prompt, tools, MCP servers, skills), **Environment**
(Anthropic cloud sandbox or self-hosted sandbox, e.g. NVIDIA OpenShell), **Session** (stateful run, resumable),
**Events** (SSE stream; steer or interrupt mid-run). Endpoints `/v1/agents`, `/v1/sessions`, `/v1/environments`.
Self-hosted Claude Managed Agents (since 2026-11-12, via your account team): you host the service and the sandboxes
and choose the inference provider (https://platform.claude.com/docs/en/managed-agents/self-hosted).
- Built-in toolset `agent_toolset_20260401` (bash, read, write, edit, glob, grep, web_fetch, web_search) + custom tools
  + MCP connector. Per-tool `permission_policy`: always allow, always ask (session pauses until your code answers),
  or `auto` (server classifier checks each call).
- Credential vaults inject keys at egress (a hijacked agent can use allowed hosts but not read the key); MCP tunnels
  (research preview) keep MCP traffic off the public internet; memory stores (versioned); outcomes (loop until an
  objective is met); multiagent orchestration and runtime-written workflows; scheduled deployments (cron);
  dreams (feat-managed-agents-dreams). Built-in prompt caching and compaction.

## When to use / not
- Use: long-running or async agents in your own product, many parallel sessions, no harness/sandbox to maintain.
- Not: interactive coding (Claude Code), fine-grained custom loops (Messages API / Agent SDK), ZDR/HIPAA workloads
  (not eligible except self-hosted under legacy ZDR).

## Pros / Cons
- Pros: harness kept current with models by Anthropic; sandboxes checkpointed and restored on crash; inspectable sessions.
- Cons: beta APIs change; stateful data retained until deleted; vendor lock-in vs the Agent SDK.

## vs alternatives
- feat-headless-agent-sdk: same loop as a library on your own infra; more control, more upkeep.
- feat-cloud-sessions-projects: Claude Code's own cloud sessions for interactive dev work, not an API product.
- Messages API / tool runner: thinner layers when you only need a tool loop; full decision table in strat-agent-layer-choice.

## Notes
- Design lessons from the team (AIE/Claude video Nov 2026): keep the harness ("brain") outside the sandbox ("hands");
  treat sandboxes as disposable and checkpoint state; let the coordinator choose cheaper models per subtask.
- Security check: `/claude-api managed-agents-secure` (Claude Code v2.1.304+) compares an agent's settings with
  Anthropic's security guide; cookbook "CMA agent security review" for offline session audits (strat-agent-trust-layers).
- Traces: OTEL export of sessions/model/tool calls to Sentry or any OTEL backend (announced at AIE, scope unverified).

## Sources
- https://platform.claude.com/docs/en/managed-agents/overview
- https://platform.claude.com/docs/en/managed-agents/tools
- https://claude.com/changelog/managed-agents-nvidia-openshell
- https://www.youtube.com/watch?v=8Aoq6mJeAXI (Claude, "Lessons from building agents on the Claude Platform" 2026-11-24; primitives [00:22]-[03:48], workflows [04:49]-[06:50], brain/hands [08:13]-[10:34])
- https://www.youtube.com/watch?v=_uyN-ie7L9g (CJ Avilla, Anthropic, AIE 2026-11-10; tool policies [20:52], vault [15:35], respond [23:27])
