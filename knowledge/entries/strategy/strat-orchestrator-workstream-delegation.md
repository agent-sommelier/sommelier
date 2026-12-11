---
id: strat-orchestrator-workstream-delegation
type: strategy
title: Orchestrator-led delegation per work stream (coordinator never codes)
summary: "One always-on coordinator per work stream: briefs workers, routes by machine description, shared folder as truth, proposes automations."
keywords: [orchestrator, delegate, workstream, shared folder, agent management, long-running task, manager agent, coordinator, work stream, coordinator agent, delegate tasks, hand off work, project manager agent, supervise workers]
tags:
  activity: [coding, automation, planning]
  object: [codebase, github]
  technique: [subagent, cloud-session, scheduling, context-management]
status: active
alternatives: []
related: [strat-research-plan-implement-fic]
superseded_by: none
source_url: https://www.youtube.com/watch?v=OU0iA4Xo3Xw
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Move from "one task -> wait -> review" to giving a goal to a long-lived coordinator that runs a stream of work
(bug fixing, migration, vuln remediation, research, PR review). Practitioner rules (Factory "Workstreams", Dex Horthy):
1. The coordinator coordinates and does no work itself, so your messages never interrupt work. Human talks to it
   ~80% of the time; talk to one worker directly only for interview-style work (skill-pocock-grill-me).
2. Every worker gets a written brief - workers don't see your chat. Reuse warm workers; keep a long-lived spec/PRD
   worker that the coordinator feeds every surprise found during implementation.
3. Shared folder = source of truth (plans, findings, handoffs, RPI docs, per-teammate review preferences); code
   leaves only as PRs. Ask agents to keep a human section separate from agent-to-agent notes.
4. Machines carry a one-line description the coordinator reads to route work ("has the mobile repo + iOS simulator").
5. Automations = trigger (cron, GitHub/Slack event, webhook) + message to one agent. Coordinator proposes them when it
   sees repeated chores; created only after you agree. Replace one giant prompt with small loops: daily spec-vs-code
   check (update spec or surface the decision), hourly "fix merge conflicts on open PRs", weekday TODO digest.
6. Give direction and guardrails, not method; tell the coordinator your situation and let it propagate constraints.
   Coordinator on the strongest model, cascade cheaper models down to simpler work.

## Claude Code mapping
- Productized: Claude Code Projects (Fable coordinator, Opus 5.5 threads) or a Desktop master session that starts
  sessions. DIY: a manager-only main session (model-claude-fable-5-2 prompt) + subagents/cloud sessions.
- Shared folder: a repo-external notes dir or project memory. Automations: feat-scheduled-tasks-cloud, `/loop`.
- Output control: strat-agent-pr-wip-limit, strat-human-readable-agent-prs.

## When to use / not
- Use: multi-week streams with many parallel parts (migrations are the most hands-off case).
- Not: one-off tasks; open-ended goals without a measurable objective - coherence degrades as the target gets
  subjective ("make the product better").

## Pros / Cons
- Pros: human stays at decision level; context per worker stays small; recurring work becomes automations.
- Cons: token spend scales with fan-out (10-40 agents typical); no benchmark vs single agent (vendor admits none).

## Sources
- https://www.youtube.com/watch?v=OU0iA4Xo3Xw (Ross Cefalu & Dex Horthy, Factory, AI Engineer workshop 2026-11-10;
  pieces [11:47]-[18:14], Dex's diagram [30:56]-[35:30], small loops [49:53]-[51:34], no benchmark [59:28])
- https://www.youtube.com/watch?v=hdFfDdPXRVk (Nate Herk 2026-12-04; manager-only Fable prompt [16:09])
