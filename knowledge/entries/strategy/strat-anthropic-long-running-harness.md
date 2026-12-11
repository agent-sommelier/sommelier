---
id: strat-anthropic-long-running-harness
type: strategy
title: "Anthropic: harnesses for long-running agents (init, progress file, one feature per session)"
summary: "Initializer writes init.sh + progress file + JSON feature list; each session: one feature, commit, verify end-to-end; goals not rituals"
keywords: [long-running task, long-running agent, harness, progress file, autonomous work, multi-session, init.sh, feature list, feature per session, multi-day project, resume next session, agent loses track]
tags:
  activity: [ai-engineering, coding, automation]
  object: [claude-code, codebase]
  technique: [context-management, verification, memory]
status: active
alternatives: []
related: [strat-ralph-loop-external-checks, strat-handoff-doc-fresh-session, strat-tdd-failing-tests-first, strat-task-start-playbook]
superseded_by: none
source_url: https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
signals: {official: yes, published: 2025-11-26}
last_verified: 2026-12-11
---
## What (actionable rules)
1. First session = initializer: create `init.sh`, a progress file (e.g. `progress.txt`), a JSON feature/test list
   (all failing), and the first git commit.
2. Every later session: read progress file + git log + feature list, run a basic end-to-end check, then work on ONE
   feature; commit with a descriptive message; update progress. Agents may only flip pass status, never edit/remove tests.
3. Verify end-to-end like a user (browser automation), not just unit tests/curl.
4. For app builds (Mar 2026): planner / generator / evaluator roles; agree a "sprint contract" (definition of done)
   per chunk; evaluator tests the running app; prefer context reset + structured handoff over endless compaction.
5. Dec 2026 "unhobbling": remove verification rituals (+23% cost), per-call reviewers (+89%), forced delegation (+55%)
   and IMPORTANT/MUST boosters; give goals, reasons and completion criteria; show real time/token limits; don't
   undersize token budgets. Audit with `/claude-api prompt-audit` and `/claude-api harness-audit`.
6. Remove harness parts one at a time as models improve; measure with evals.
7. Brain vs hands (Managed Agents team, Nov 2026): v1 ran the whole harness inside the container - slow, and a crash
   lost the session. Keep the harness/state outside the execution environment, treat sandboxes as disposable
   ("cattle, not pets") and checkpoint them so a crash or idle restores cheaply.
8. Place pass/fail checkpoints (test, build, screenshot) along the run and have Claude show their actual output;
   review checkpoints, not the whole diff (Lydia Hallie, Nov 2026).

## Practitioner data (video, creator claims)
- Autonomy directive in a long prompt (#9, summary): "I won't answer questions; decide yourself and keep going" -
  pair it with a done condition and a blind critic so the run does not drift.
- #4 FPS: 8 h with no human feedback, ~$550 API-equivalent, 445M input tokens mostly cached - prompt caching is what
  makes multi-hour runs affordable. #28: 5.5 h run, creator stepped in 16 times (~45 min) - "autonomous" rarely means
  zero intervention.
- Usage-paced design runs (Leon Lin's Cook, via AI Labs): state the time budget ("as long as you need" or "cap 2h")
  and a usage plan ("5h window, about 20% per hour, never 100%") so the run doesn't hit the limit and stall; "ask all
  questions now, then work without asking" plus a decisions log, one line per unasked decision. "20 hours vs 20
  minutes gives completely different quality" is the author's claim, unmeasured (skill-cook).

## When to use / not
- Multi-hour or multi-session builds, overnight runs, `/goal`/workflow-driven autonomy.
- Overkill for single-session tasks.

## vs alternatives
- strat-ralph-loop-external-checks: simpler same-prompt loop. strat-handoff-doc-fresh-session: manual handoff variant.

## Sources
- https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents
- https://www.anthropic.com/engineering/harness-design-long-running-apps
- https://claude.dev/blog/unhobbling-agent-harnesses/
- https://www.youtube.com/watch?v=8Aoq6mJeAXI (Claude Platform team 2026-11-24; brain/hands [08:13]-[10:34])
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, AIE 2026-11-12; checkpoints [10:43]-[12:20])
- https://youtu.be/5xOdW1uoqLg (#28 [10:22]-[10:38], #9 [18:47]-[18:56], #4 [21:00]-[21:09])
- https://www.youtube.com/watch?v=-bv2xKQzZio (AI LABS 2026-11-12; time + usage pacing [07:31]-[08:42])
