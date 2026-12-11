---
id: strat-interview-driven-spec
type: strategy
title: Let Claude interview you into a spec then build in a fresh session
summary: "Start from a one-line SPEC.md; Claude asks 20-60 questions via AskUserQuestion, writes the spec; a new session implements it."
keywords: [interview me, ask me questions, clarify requirements, write spec, planning, prd, spec.md, spec interview, requirements interview, idea to spec, questions first, unclear requirements, vague idea]
tags:
  activity: [planning, coding, writing]
  object: [claude-code]
  technique: [prompting, planning-mode]
status: active
alternatives: [strat-spec-prompt-priorities-done-condition, strat-spec-driven-development-files, strat-research-plan-implement-fic]
related: [strat-sns-self-improving-content-loop, strat-task-start-playbook]
superseded_by: none
source_url: https://velvetshark.com/stop-prompting-claude-code-let-it-interview-you
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
Popularised by Thariq (Anthropic, Claude Code team), widely copied since Jan 2026.
1. Write a minimal `SPEC.md` (even one sentence).
2. Prompt: `Read @SPEC.md and interview me in detail using the AskUserQuestionTool about literally anything.
   Be very in-depth and continue interviewing me until it's complete, then write the spec to the file.`
3. Answer (typ. 20-30 questions; 40-60 for big features). Add anti-goals (what NOT to build).
4. `/clear` or new session -> `Implement @SPEC.md` (fresh context keeps interview noise out of the build).
- Save the prompt as a command/skill (e.g. `~/.claude/commands/interview.md`) to reuse everywhere.
- Works for non-code too: PRDs, event plans, content briefs, research questions.
- Setup-guide variant (Nate Herk, Nov 2026): a guide "written for two readers: you, and the AI agent"; prompt: read
  the guide, interview me (audience, brand, offers), set up each piece in order, "ask before posting anything or switching
  on an automation", build each piece as a script it can run and check, not one long prompt.

## When to use / not
- Use: fuzzy requirements, new products/features, when you don't know what you don't know.
- Not: clear small changes; when you already have a written spec.

## Pros / Cons
- Pros: surfaces edge cases and trade-offs you'd forget; spec is a reusable artefact; low effort for the human.
- Cons: question fatigue; the spec can still encode wrong assumptions - review it.

## vs alternatives
- strat-spec-prompt-priorities-done-condition: you write the spec yourself in a fixed skeleton.
- strat-spec-driven-development-files: adds plan/tasks stages and tooling on top of the spec.

## Sources
- https://velvetshark.com/stop-prompting-claude-code-let-it-interview-you (2026-01-02)
- https://www.atcyrus.com/stories/claude-code-ask-user-question-tool-guide
- https://www.youtube.com/watch?v=9gZXj1dqp40 (Nate Herk, 2026-11-27, sponsored by Blotato; guide prompt [01:48])
