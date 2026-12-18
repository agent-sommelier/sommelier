---
id: feat-subagents
type: feature
title: Subagents and custom agents
summary: Delegate side tasks to workers with their own context, tools, model and permissions; only a summary returns to the main thread.
keywords: [subagent, agent, delegate, parallel work, custom agent, fork, explore agent, parallel subagents, separate worker, keep context clean, offload work, helper agent, context too full, background worker, split the work]
tags:
  activity: [coding, research, meta]
  object: [claude-code, codebase]
  technique: [subagent, context-management, worktree, model-selection]
status: active
alternatives: []
related: [feat-worktrees, strat-one-agent-many-skills, strat-cost-reduction-checklist, strat-task-start-playbook]
implements: [strat-blind-critic-subagent, strat-codebase-onboarding]
superseded_by: none
source_url: https://code.claude.com/docs/en/sub-agents.md
signals: {official: yes}
pending_proposal: [prop-2026-12-11-subagent-model-effort-rule]
last_verified: 2026-12-11
---
## What
Markdown files with frontmatter in `.claude/agents/` (project) or `~/.claude/agents/` (user), plugin `agents/`, or
`--agents` JSON. Required: `name`, `description`. Optional: `tools`, `disallowedTools`, `model`
(`fable|opus|sonnet|haiku|inherit|<id>`), `effort`, `permissionMode`, `maxTurns`, `skills`, `mcpServers`, `hooks`,
`memory` (persistent per-agent memory), `background`, `isolation: worktree`, `omitClaudeMd`, `initialPrompt`.
Built-ins and their models: Explore (read-only search) = the parent's model - an Opus session's Explore bills Opus;
only a Fable parent is stepped down to Opus (subscription/Console). Plan, general-purpose = parent. claude-code-guide
= Haiku; web-fetch = Haiku (parent's model if Haiku is unavailable); statusline-setup = Sonnet.

## How to invoke
Natural language, `@"name (agent)"`, `claude --agent name` (whole session), `/agents` to manage, `/subtask` for a
forked subagent that inherits full context, `/tasks` to monitor (shows each subagent's model and effort). Subagents run in background by default (since Jul 2026).

## Model and effort selection (docs + CHANGELOG, checked 2026-12-11)
- Model order: Agent-tool `model` (aliases only) > definition `model` > `CLAUDE_CODE_SUBAGENT_MODEL` > parent's model.
  `CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1` pins every subagent/teammate/workflow agent and removes Claude's choice.
  `CLAUDE_CODE_WORKFLOW_SUBAGENT_MODEL` (v2.1.296) pins workflow agents only.
- Cheap Explore: a user/project agent named `Explore` overrides the built-in, e.g. `~/.claude/agents/Explore.md` with
  `model: haiku` (docs' own example), or pass `model: haiku` on the Agent call.
- Effort order: `CLAUDE_CODE_EFFORT_LEVEL` > Agent-tool `effort` (v2.1.292) > frontmatter `effort` > spawning
  subagent's/turn's effort > `CLAUDE_CODE_SUBAGENT_EFFORT` (v2.1.316). Otherwise: same model as the session = session
  effort; another model = that model's saved level or default (v2.1.317), not the session's.
- v2.1.339: Claude is "less likely to pick a costlier model than your session's without being asked".
- Harness rule (Agent tool text, observed in a Desktop session 2026-12-11): Claude may pass a cheaper or equal model
  on its own; it sets `effort`, or names a costlier model, only when the user or an instruction (CLAUDE.md, a skill)
  explicitly asks.

## When to use / not
- Use: high-volume reads/searches/log digging whose raw output you won't reuse; enforced tool limits; parallel
  independent pieces; independent review with fresh eyes.
- Not: iterative back-and-forth, small targeted edits, or "just to protect context" (Anthropic now says forced
  delegation adds ~55% cost without accuracy gain).

## Notes
- Concurrent subagents: default limit 64 (32 with 4 GB of memory or less), up from 20; `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` (2.1.349).
- Each subagent costs its own tokens; brief it fully (it only knows the prompt). Keep descriptions short
  (>15k tokens of agent descriptions triggers a warning).
- Use `isolation: worktree` when parallel agents edit files.
- Cost routing: costs doc - "For simple subagent tasks, specify `model: haiku`". Haiku 5.5 list input is 1/40 of
  Opus 5.5. Delegating to a cheaper-model subagent keeps the parent's prompt cache warm, unlike `/model`
  mid-session. Subagents get a 5-minute cache TTL even on subscriptions (`subagentPromptCacheTtl`).
- Practitioner claims (Ben AI): >90% of spend in subagent-heavy chats is subagents; routing easy briefs to
  Haiku/Sonnet cut a research task $6.58 -> $3.82 with near-identical output (single run).

## vs alternatives
- feat-dynamic-workflows: script-held plan for dozens-hundreds of agents with cross-checking.
- feat-agent-view-and-teams: long-running peer sessions you or a lead coordinate.

## Sources
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (2.1.349)
- https://code.claude.com/docs/en/sub-agents.md (built-in models, model order, effort order; checked 2026-12-11)
- https://code.claude.com/docs/en/agents.md
- https://code.claude.com/docs/en/costs (Choose the right model; Delegate verbose operations)
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md (2.1.296, 2.1.316, 2.1.317, 2.1.339)
- https://claude.dev/blog/unhobbling-agent-harnesses/
- https://code.claude.com/docs/en/prompt-caching.md (Subagents and the cache)
- https://www.youtube.com/watch?v=4d6OK7IGdBU (Ben AI, 2026-11-10; subagent model selector [06:51]-[08:54])
