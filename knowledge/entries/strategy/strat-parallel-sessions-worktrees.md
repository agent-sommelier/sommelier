---
id: strat-parallel-sessions-worktrees
type: strategy
title: Run several Claude sessions in parallel - one worktree or checkout each
summary: "3-5 local sessions, each in its own git worktree (claude -w) or checkout, numbered tabs and needs-input notifications; you review and steer."
keywords: [parallel sessions, worktree, concurrent work, tabs, notification, port conflict, cloud sandbox, several sessions, multiple sessions, many tabs, needs input notification, sessions at once, two features at once, waiting on claude]
tags:
  activity: [coding, meta]
  object: [codebase, github]
  technique: [worktree, hooks]
status: active
alternatives: []
superseded_by: none
source_url: https://www.infoq.com/news/2026/01/claude-code-creator-workflow
signals: {evidence: high, official: no}
pending_proposal: [prop-2026-12-11-plan-mode-guidance, prop-2026-12-11-out-of-the-loop-workflow]
last_verified: 2026-12-11
---
## What
Boris Cherny's widely copied setup (Jan 2026): ~5 terminal sessions + 5-10 web sessions at once.
1. Isolation: `claude -w <name>` (built-in worktree) or a separate full checkout per session (Boris uses checkouts);
   tools like workmux pair each worktree with a tmux window.
2. Tabs numbered 1-5; system notifications (Notification hook) tell you which one needs input.
3. Each session started in plan mode (Jan 2026). Knowledge: by Sep 2026 Boris no longer uses plan mode
   (feat-permission-modes); changing this step to "start from a brief or SPEC.md" -> pending proposal
   proposals/2026-12-11-plan-mode-guidance.md.
4. Shell aliases to hop between sessions; merge via PRs.
- 2026 built-ins: `claude --bg "<task>"` + `claude agents` dashboard (background sessions in own worktrees).
- Anthropic's direction (knowledge; making cloud sessions the default for parallel work -> pending proposal
  proposals/2026-12-11-out-of-the-loop-workflow.md) (Lydia Hallie, Nov 2026): once one session is trustworthy alone, start several in the cloud -
  each has its own VM, so "we don't really have to think about worktrees"; Anthropic runs dozens for hours, gated by
  CI and an orchestrator (feat-cloud-sessions-projects). Local worktrees remain the way for local-only work.
- Where worktrees stop scaling (Factory, Nov 2026, 30-50 agents): services binding the same ports, wiring URLs
  between services, agents killing each other's processes to free ports, RAM exhaustion (several TS compilers),
  noisy perf measurements. Beyond a handful of agents or with multi-service stacks, use one cloud sandbox per agent
  from a pre-baked image (setup script baked once per change; e.g. each agent runs its own k3d cluster in a
  week-long 100k-line Go -> TS rewrite), and let agents own disjoint areas of the repo.
- Practical cap: 3-4 concurrent tasks for most people (ykdojo tip 13); marmelab warns heavy worktree use causes
  context-switching and lower quality - the human is the bottleneck.

## When to use / not
- Use: independent tasks (bugs, features, docs, research) in one repo; waiting-heavy work (CI, long tests).
- Not: tightly coupled changes to the same files; when you can't review the output rate.

## Pros / Cons
- Pros: throughput multiplies; idle wait time disappears.
- Cons: review load, merge conflicts, setup per worktree (deps, .env, ports); usage limits drain faster.

## vs alternatives
- strat-layout-contract-file-ownership: one session fans out subagents itself.
- strat-agent-teams-adversarial-review: coordinated teammates rather than independent sessions.
- strat-local-cloud-handoff-teleport: offload some sessions to the cloud.

## Sources
- https://www.infoq.com/news/2026/01/claude-code-creator-workflow
- https://github.com/ykdojo/claude-code-tips (tips 13, 14)
- https://marmelab.com/blog/2026/04/24/claude-code-tips-i-wish-id-had-from-day-one.html
- https://github.com/raine/workmux
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, AIE 2026-11-12; parallel cloud sessions [13:25]-[13:41])
- https://www.youtube.com/watch?v=OU0iA4Xo3Xw (Factory/Dex Horthy 2026-11-10; worktree failure modes [51:50]-[54:44])
