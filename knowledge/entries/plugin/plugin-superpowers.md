---
id: plugin-superpowers
type: plugin
title: Superpowers (obra) - agentic skills methodology
summary: "Most-installed Claude Code plugin: auto-triggering brainstorm -> plan -> TDD -> subagent execution -> review skills; dev workflow backbone"
keywords: [superpowers, development methodology, tdd, planning, brainstorming, workflow, obra, brainstorm plan tdd, structured dev process, subagent execution, methodology plugin, popular methodology, plan before coding, step by step, disciplined workflow]
tags:
  activity: [coding, planning, testing, debugging, code-review]
  object: [codebase]
  technique: [skill, subagent, planning-mode]
status: active
alternatives: [tool-spec-kit, tool-gsd-core]
related: [skill-ponytail]
superseded_by: none
source_url: https://github.com/obra/superpowers
install: "/plugin install superpowers@claude-plugins-official"
signals: {stars: 335899, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
Jesse Vincent's skills library (v7.x). Skills auto-activate: brainstorming, writing-plans, executing-plans,
test-driven-development, systematic-debugging, subagent-driven-development, requesting/receiving code review,
using-git-worktrees, verification-before-completion, writing-skills. #1 in the Claude plugin directory ranking.
Ontology entries for its skills: skill-superpowers-brainstorming, skill-superpowers-tdd,
skill-superpowers-systematic-debugging, skill-superpowers-code-review,
skill-superpowers-verification-before-completion, skill-superpowers-writing-skills,
skill-superpowers-executing-plans.

## When to use / not
- Use for multi-step feature work where you want enforced design -> plan -> TDD -> review discipline.
- Not for quick one-line fixes (the process overhead is real) or non-code tasks.

## Pros / Cons
- + Battle-tested, partner-reviewed, lightweight (skills load on demand), works across Claude Code/Codex/Cursor.
- - Opinionated (strict TDD, plan files); can feel slow on small tasks; overlaps with other methodology plugins - do not stack several.

## vs alternatives
- plugin-everything-claude-code: much larger harness (agents, hooks, instincts, security); prefer when you want a full kit, accept more config.
- plugin-feature-dev: official, single 7-phase /feature-dev command; prefer for one-off feature work without adopting a methodology.
- tool-spec-kit / tool-gsd-core: spec-document-centric; prefer when specs must be artifacts reviewed by humans.
- plugin-gstack: ship/QA/evidence focus with destructive-command guard; newer.

## Notes
- Low context cost (progressive-disclosure skills). Pick ONE methodology plugin per project.
- Measured A/B (median of 3, Opus 5.5, add due-date/recurrence to a todo app): showed a design and waited for
  approval, wrote failing tests first; hidden tests 20/20 on both sides; self-written tests 33 vs 18; changed lines
  116 vs 106; 1.2 -> 2.0 min; $0.36 -> $0.87 (2.4x). Verdict small: same result plus tests and a design checkpoint -
  worth it for large long-lived work, not small features.

## Sources
- https://github.com/obra/superpowers ; Claude plugin directory rank #1 (cache 2026-12-10)
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; 13-skill with/without A/B; [14:46]-[16:05])
