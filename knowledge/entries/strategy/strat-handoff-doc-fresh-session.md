---
id: strat-handoff-doc-fresh-session
type: strategy
title: Handoff document plus fresh session instead of riding auto-compaction
summary: "One topic per session; near ~60-85% context have Claude write HANDOFF.md (goal, state, next steps) and continue in a fresh session."
keywords: [handoff, context management, new session, auto compact, handover document, save tokens, handoff.md, fresh session, context running out, continue later, losing details, instead of compaction, compaction loses, start over clean, session getting long]
tags:
  activity: [meta, coding]
  object: [claude-code]
  technique: [context-management, memory, hooks]
status: active
alternatives: [strat-research-plan-implement-fic, strat-rewind-instead-of-correcting]
related: [strat-prompt-cache-friendly-sessions, strat-lean-claude-md-agents-import, strat-task-start-playbook]
superseded_by: none
source_url: https://github.com/ykdojo/claude-code-tips
signals: {evidence: high, official: no}
pending_proposal: [prop-2026-12-11-out-of-the-loop-workflow]
last_verified: 2026-12-11
---
## What
Long contexts degrade; auto-compaction summarises whatever it thinks matters. Control the summary yourself.
1. `/clear` (or new session) between unrelated tasks - the most repeated Reddit tip.
2. Watch usage with a context-bar status line (ykdojo `scripts/context-bar.sh`) or `/context`.
3. Near the limit: "Write HANDOFF.md: goal, decisions, what's done, open problems, next steps, key files."
   Then new session: `Read @HANDOFF.md and continue.` (ykdojo `/dx:handoff`).
4. Optional: half-clone the conversation (`/dx:half-clone`) or a Stop hook that warns at ~85%.
5. If you keep auto-compact: a SessionStart hook with matcher `compact` re-injects critical reminders.
6. Threshold on 1M windows (practitioner, Ben AI): hand off around 250k tokens rather than waiting for auto-compact.
   Handoff template: goal; what the user asked for (done / not started); where things stand; files used/created;
   skills and links; rules the user set. Equivalent skills: `/handoff`, `/session-handoff` (Nate Herk).

## When to use / not
- Use: multi-hour tasks, debugging marathons, anything you'll resume tomorrow.
- Not: short sessions; when the plan file (strat-research-plan-implement-fic) already holds the state.
- Knowledge: inside Claude Code Projects threads compact automatically and the coordinator works from recent
  messages, threads and project memory (Anthropic: "we don't manage context anymore"). Whether Projects replaces
  manual handoffs as the default -> pending proposal proposals/2026-12-11-out-of-the-loop-workflow.md.

## Pros / Cons
- Pros: you decide what survives; handoff doubles as documentation; better quality after reset.
- Cons: manual discipline; a poor handoff loses nuance.

## vs alternatives
- strat-research-plan-implement-fic: state lives in plan/research files by design.
- strat-rewind-instead-of-correcting: for failed attempts rather than full contexts.

## Sources
- https://github.com/ykdojo/claude-code-tips (tips 0, 5, 8, 21)
- https://dev.to/lukaszfryc/claude-code-hooks-complete-guide-with-20-ready-to-use-examples-2026-dcg
- https://www.humanlayer.com/blog/advanced-context-engineering
- https://code.claude.com/docs/en/claude-projects.md (Choose models and let Claude manage context)
- https://www.youtube.com/watch?v=4d6OK7IGdBU (Ben AI, 2026-11-10; handoff [10:11]-[11:58])
- https://www.youtube.com/watch?v=0RF9ml43ups (Nate Herk, 2026-11-22; /session-handoff [06:58]-[07:10])
