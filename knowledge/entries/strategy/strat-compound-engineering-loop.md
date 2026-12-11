---
id: strat-compound-engineering-loop
type: strategy
title: Compound engineering - make every cycle leave reusable learnings
summary: Plan -> work -> review -> compound - after each task Claude files what it learned (CLAUDE.md / docs/solutions) so the next task is easier.
keywords: [compound engineering, retrospective, record learnings, knowledge accumulation, lessons learned, improvement loop, session log, repeated explanations, stop repeating mistakes, after each task, learn from each task, gets better over time, update claude.md, team knowledge]
tags:
  activity: [coding, meta, code-review]
  object: [codebase]
  technique: [memory, subagent, plugin]
status: active
alternatives: [strat-research-plan-implement-fic, strat-spec-driven-development-files]
related: [strat-lean-claude-md-agents-import]
superseded_by: none
source_url: https://every.to/guides/compound-engineering
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
Every (Kieran Klaassen) and others converge on: the cheapest bug is the one Claude never repeats.
- Loop: brainstorm -> plan -> work -> review -> compound. ~80% of effort in plan + review.
- Compound step: after a fix, Claude writes the lesson where future sessions will find it:
  CLAUDE.md (always-on rules), `docs/solutions/<category>/*.md` (searchable write-ups), skills (procedures), ADRs.
- Plugin: `/plugin marketplace add https://github.com/EveryInc/every-marketplace` then
  `/plugin install compound-engineering` (`/workflows:plan|work|review|compound`, `/lfg` full pipeline).
- Low-tech versions: end each session with "What did you learn? File each learning in the right place" (marmelab);
  Boris Cherny's team tags `@claude` on PRs to add learnings to the shared CLAUDE.md; "don't patch bugs yourself -
  have Claude investigate, record the cause in docs, then fix".
- Review knowledge base (Factory, Nov 2026): keep `code-review/detection-patterns.md` with entries "Seen: <PR +
  evidence> / Detect: <how to spot it> / Fix: <what to do>", plus a review log and a folder per teammate with learned
  preferences; every review checks the patterns, and a periodic automation folds them into repo skills and lint
  rules - "never have to say the same thing twice".
- Mine past sessions: transcripts are deleted after `cleanupPeriodDays` (default 30; minimum 1, `0` is invalid) -
  raise it (e.g. 365) in `~/.claude/settings.json`, then periodically ask Claude to read the last month of
  sessions and list what you keep re-explaining or correcting; turn each into a skill, rule or hook. Desktop/Cowork
  session transcripts are kept regardless unless `desktopSessionCleanupPeriodDays` is set (v2.1.248+).
- Ask "why couldn't you find that without me telling you?" and store the one-line answer as an applied-learning rule.
- Non-code example (video #34, 6 h 3D action game): the creator played the build 7 times, flagged problems each
  round, then packaged the lessons as a public skill whose first sentence names the failure mode (nobody looked at
  the screen, listened to the sound or pressed the keys) - playtest experience compounded into a reusable skill.

## When to use / not
- Use: long-lived repos and recurring work (incl. non-code: content, ops runbooks).
- Not: one-off scripts; when no one prunes the learnings (CLAUDE.md bloats - see strat-lean-claude-md-agents-import).

## Pros / Cons
- Pros: quality improves over weeks; onboarding knowledge accrues automatically.
- Cons: learnings rot; noisy memory costs tokens every session; needs periodic review.

## Sources
- https://every.to/guides/compound-engineering
- https://marmelab.com/blog/2026/04/24/claude-code-tips-i-wish-id-had-from-day-one.html
- https://www.infoq.com/news/2026/01/claude-code-creator-workflow
- https://code.claude.com/docs/en/settings-reference.md (cleanupPeriodDays, desktopSessionCleanupPeriodDays)
- https://www.youtube.com/watch?v=OU0iA4Xo3Xw (Factory/Dex Horthy 2026-11-10; detection-patterns.md [42:00]-[43:43])
- https://www.youtube.com/watch?v=hdFfDdPXRVk (Nate Herk 2026-12-04; cleanupPeriodDays + session mining [04:52]-[05:15])
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16; #34 playtest-to-skill [07:31]-[07:54])
