---
id: feat-dynamic-workflows
type: feature
title: Dynamic workflows (Workflow tool, ultracode, /deep-research)
summary: "Claude writes a JS script orchestrating dozens-hundreds of subagents with cross-checking; resumable; ultracode keyword or /effort ultracode."
keywords: [workflow tool, ultracode, deep research, large migration, code audit, multi-agent, orchestration, dynamic workflows, codebase-wide audit, hundreds of subagents, fan out, resumable, whole codebase, very large task, split across agents]
tags:
  activity: [coding, research, code-review, automation]
  object: [claude-code, codebase]
  technique: [subagent, verification]
status: active
alternatives: [feat-subagents]
related: [feat-headless-agent-sdk, feat-skills, strat-layout-contract-file-ownership, skill-anthropic-deep-research, feat-settings-what-claude-can-change]
implements: [strat-orchestrator-workstream-delegation, strat-scripted-batch-edits, strat-task-start-playbook]
superseded_by: none
source_url: https://code.claude.com/docs/en/workflows.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
A workflow is a JavaScript script (`export const meta = {name, description}` + body using `agent()`, `pipeline()`,
`parallel()`, `phase()`, `log()`, `args`) run by a background runtime. The script, not Claude's turns, holds the plan
and intermediate results, so the main context only gets the final answer. Can adversarially verify findings.
- Trigger: put `ultracode` in a prompt, or say "use a workflow"; `/effort ultracode` makes Claude plan a workflow for
  every substantive task (more tokens). Bundled: `/deep-research <question>` (cited, cross-checked web research).
- Monitor: `/workflows` (p pause, and p also resumes a workflow that failed or that you stopped (2.1.345), x stop, r restart agent, s save as `/name` in `.claude/workflows/` or `~/.claude/workflows/`).
- Plugins can ship `workflows/`. Load `/workflow-authoring` skill before editing scripts.

## When to use / not
- Use: codebase-wide audits, 500-file migrations, fix-until-green loops, multi-angle plans, cross-checked research.
- Not: small tasks (a few subagents suffice); anything needing mid-run human input (split into stages).

## Notes
- Available on all paid plans + API/Bedrock/Vertex/Foundry; on Pro enable in `/config`.
- Limits: 16 concurrent agents default (`CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS`), 1,000 agent() calls/run, 4,096
  items per parallel/pipeline. Size guideline `workflowSizeGuideline` small|medium|large|unrestricted.
- Cost: "Large workflow" warning at >25 agents or >1.5M projected tokens. Try on a small slice first.
- Pauses at subscription usage limits and resumes after reset (v2.1.271+). No Date.now()/Math.random() in scripts.
- `claude -p`/SDK: allow with permission rule `Workflow` or `Workflow(<name>)`. Disable: `disableWorkflows`.
- API counterpart: Claude Managed Agents can run runtime-written multi-agent workflows (branching, fan-out/reduce,
  right-sized models per sub-task) - see feat-claude-managed-agents.

## vs alternatives
- feat-subagents: Claude orchestrates turn by turn, few agents. feat-agent-view-and-teams: long-lived peers.

## Sources
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (2.1.345)
- https://code.claude.com/docs/en/workflows.md
- https://code.claude.com/docs/en/agents.md
- https://www.youtube.com/watch?v=8Aoq6mJeAXI (Claude Platform team 2026-11-24; workflows [04:49]-[06:50])
