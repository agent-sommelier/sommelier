---
id: strat-agent-layer-choice
type: strategy
title: "Which layer to build a Claude-powered app on: Messages API, tool runner, Agent SDK, Managed Agents, claude -p"
summary: "Thinnest layer that fits: Messages API single calls, tool runner tool loops, Agent SDK coding-agent harness, Managed Agents hosted"
keywords: [agent development, ai app, claude api, agent sdk, managed agents, tool runner, architecture choice, chatbot, ai app backend, messages api, which layer, llm app architecture, build my own agent, which sdk to use, simplest integration]
tags:
  activity: [ai-engineering, architecture]
  object: [claude-api]
  technique: [headless, subagent]
status: active
related: [strat-anthropic-agent-and-tool-design, strat-llm-app-evals, strat-product-rag-retrieval]
superseded_by: none
source_url: https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner
signals: {official: yes}
last_verified: 2026-12-11
---
## What
| layer | you own | pick when |
|---|---|---|
| Messages API (`client.messages.create`) | everything | single-shot generate/classify/extract; structured outputs; batch jobs |
| Manual tool loop | loop, tools | need human approval per call, custom logging, conditional execution |
| Tool runner (`client.beta.messages.tool_runner` / `toolRunner`, beta; 7 SDKs) | tools only | your own functions in an agent loop; SDK handles calls, results, state, type checks |
| Agent SDK (Python/TS; feat-headless-agent-sdk) | infra, policy | Claude Code's harness (files, bash, subagents, hooks, skills, compaction) inside your product |
| Managed Agents (feat-claude-managed-agents) | agent config | hosted, long-running/async sessions, sandboxes, vaults, scheduled runs, no harness upkeep |
| `claude -p` / GitHub Action | prompt, CI | internal automation, not a customer-facing product (feat-github-actions) |

## When to use / not
- Start one layer lower than you think (strat-anthropic-agent-and-tool-design: simplest pattern that works); move up
  when you are re-building what the next layer already ships.
- Not for choosing a model - see the model entries / model-selection tag.

## Pros / Cons
- Lower layers: control, portability, cheapest; you maintain the loop. Higher layers: faster to ship, harness kept
  current by Anthropic; more lock-in and beta churn.

## Notes
- Whatever the layer, build an eval set first (strat-llm-app-evals) so you can switch layers or models with evidence.

## Sources
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-runner (beta, SDK list, "use the manual loop" cases)
- https://platform.claude.com/docs/en/managed-agents/overview ; https://code.claude.com/docs/en/agent-sdk/overview
