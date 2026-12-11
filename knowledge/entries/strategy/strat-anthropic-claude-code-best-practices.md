---
id: strat-anthropic-claude-code-best-practices
type: strategy
title: "Anthropic's official Claude Code best practices (2026 edition)"
summary: "Give Claude a pass/fail check, short CLAUDE.md, enforce musts via hooks, use effort not shouting, /clear between tasks, fresh-context review"
keywords: [best practices, claude code tips, official guide, workflow, verification, unattended session, autonomous session, official best practices, official tips, claude code habits, pass fail check, use claude well, beginner tips, better results]
tags:
  activity: [meta, coding]
  object: [claude-code]
  technique: [verification, memory, hooks, context-management]
status: active
alternatives: []
related: [strat-lean-claude-md-agents-import, strat-writer-reviewer-simplify-pass, strat-verification-feedback-loop-browser, strat-stop-hook-quality-gate, strat-claude-app-context-layers, strat-karpathy-coding-guidelines]
superseded_by: none
source_url: https://code.claude.com/docs/en/best-practices.md
signals: {official: yes}
pending_proposal: [prop-2026-12-11-plan-mode-guidance]
last_verified: 2026-12-11
---
## What (actionable rules)
1. Verification first: give Claude a pass/fail check (tests, exit code, linter, screenshot). The test command is the
   most valuable line in CLAUDE.md. Ask for evidence (the command and its output), not "tests pass".
2. CLAUDE.md = only what Claude can't learn from the repo: exact test/typecheck/lint commands, misleading code,
   team decisions, anything corrected twice. No architecture tours, and (Nov 2026) no stack or "where to look" lines
   either. The doc suggests pruning with `/doctor prompt-audit` after each model upgrade (feat-doctor-prompt-audit);
   making that this ontology's default is undecided -> pending proposal proposals/2026-12-11-claude-md-prompt-hygiene.md.
3. Make non-negotiables deterministic: hooks, deny rules, sandbox, `/goal` for unattended runs. Layered gates:
   PostToolUse lint per edit, TaskCompleted tests per task, Stop full suite; scripts must exit 2 (exit 1 is
   non-blocking - the task just completes). If a CLAUDE.md line needs more emphasis, it should be a hook.
   (Layered gates as the default vs today's single Stop hook: pending proposal
   proposals/2026-12-11-out-of-the-loop-workflow.md; strat-stop-hook-quality-gate.)
   Keep the enforced set small: hooks for mere preferences (e.g. report tone) -> delete; "at forty" most are
   preferences. Personal prefs -> gitignored `CLAUDE.local.md`.
4. Team procedures -> skills; area-specific rules -> path-scoped `.claude/rules/`.
5. Drop ALL-CAPS/IMPORTANT, "think harder", "loop until done" and subagents-just-to-save-context; use `/effort` and
   `ultrathink` instead.
6. `/clear` between unrelated tasks; `/rewind` rather than correcting in a polluted context. Steering rule (verbatim
   doc): watch the first minute, `Esc` the moment Claude drifts, after two failed corrections `/clear` + a better prompt.
7. Independent review in fresh context: `/code-review` (or a reviewer subagent), not the writing session.
8. Planning. Earlier editions: "plan mode for unfamiliar or multi-file changes" - still this ontology's default until
   the user decides. What the Nov 2026 page says instead (knowledge): unclear WHAT -> "interview me until you could
   write the spec, write SPEC.md", then build in a fresh session; clear WHAT -> one full brief (goal, constraints,
   done-check, context Claude can't see); plan mode is no longer listed as a default step. Switching the default is
   undecided -> pending proposal proposals/2026-12-11-plan-mode-guidance.md (feat-permission-modes). Auto mode
   instead of skip-permissions.
9. Defaults (Opus 5.5, medium effort, auto-delegation, auto-compaction) are "good enough to leave alone" until a task
   costs too much time, tokens or interruptions - then check `/usage` before changing them.
- Non-code work gets checks too: a short yes/no list (every number also in the source sheet? each email under 150
  words?) and "before you show me, mark each line pass or fail with the evidence". "Is it professional?" is not a check.

## Out-of-the-loop mapping (Lydia Hallie, Anthropic, AIE Nov 2026)
Knowledge; adopting it as the default workflow is undecided -> pending proposal proposals/2026-12-11-out-of-the-loop-workflow.md.
Every duty that needed a human moves to the model, harness or environment: steering -> model (Opus 5.5 default,
stop mid-session correcting); approving -> auto mode; saying no -> deny rules + sandbox/cloud environment;
checking -> tests, hooks, CI (every session ends in a PR; CI autofix; auto-merge only for low-risk PRs); starting
sessions -> an orchestrator (Claude Code Projects: Fable coordinator, Opus 5.5 threads). Human review is tiered by
risk: typo/docs/lint -> none once green, most changes -> one reviewer, riskiest -> several (after Claude's review).
- Verification checkpoints instead of end-of-run review: say what done looks like, have Claude split work into tasks
  each with its own tests, and ask it to show the actual output of each check (you weren't there).
- Onboarding: take one task bigger than usual, make CI catch what you care about, set network/secrets/setup script,
  start it in the cloud, see where it gets stuck.

## When to use / not
- Apply by default in every coding session; especially when setting up a new repo for Claude.

## vs alternatives
- strat-lean-claude-md-agents-import: community take on rule 2. strat-writer-reviewer-simplify-pass: rule 7 detailed.
- strat-verification-feedback-loop-browser: rule 1 for UI work.

## Sources
- https://code.claude.com/docs/en/best-practices.md
- https://claude.dev/blog/unhobbling-agent-harnesses/
- https://www.youtube.com/watch?v=Jz4QT0vH-MU (Eric Tech 2026-11-22; pass/fail lists for business tasks [03:54]-[04:22])
- https://www.youtube.com/watch?v=nT_oMAIZ3P4 (RoboNuggets 2026-11-24; re-narrates the Lydia Hallie talk, docs "Change a default" [01:40])
- https://www.youtube.com/watch?v=GWydKZ8udfo (Office Worker AI Playbook 2026-11-28, Korean narration of the Nov 25 page, checked against the doc: no errors; stop-doing table [01:19]-[07:00], interview->spec [11:20], evidence [12:18]-[14:20], Esc/rewind/clear [14:42]-[15:58])
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, "Rethinking Claude Code Best Practices", AI Engineer 2026-11-12; thesis [01:56], CLAUDE.md [03:19], checkpoints [10:43], hooks [12:20], review tiers [14:37], orchestrator [15:10], recap [16:35])
