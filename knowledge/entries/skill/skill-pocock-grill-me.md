---
id: skill-pocock-grill-me
type: skill
title: grill-me / grill-with-docs (Matt Pocock)
summary: "Relentless one-question-at-a-time interview to align on a plan before building; grill-with-docs also writes ADRs and a glossary."
keywords: [clarify requirements, interview me, planning, grill me, alignment, ask me questions, grill-with-docs, stress test plan, challenge my plan, question me, align on plan, poke holes, before building, requirements interview]
tags:
  activity: [planning, architecture]
  object: [codebase]
  technique: [prompting, planning-mode]
status: active
alternatives: [skill-superpowers-brainstorming, skill-pocock-to-spec]
related: [skill-pocock-improve-codebase-architecture, strat-orchestrator-workstream-delegation]
implements: [strat-interview-driven-spec]
superseded_by: none
source_url: https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me
install: "claude plugin install mattpocock-skills@claude-plugins-official"
signals: {stars: 344276, last_commit: 2026-12-10, installs: 1700000, official: no}
last_verified: 2026-12-11
---
## What
User-invoked (`/grill-me`, `/grill-with-docs`; `disable-model-invocation`). The agent interrogates you on
goals, edge cases and trade-offs until the plan is sharp. grill-with-docs builds a shared domain glossary
(ubiquitous language) and records decisions as ADRs. Most-installed skills of the Pocock set (1.7M / 1.4M).

## When to use / not
- Use: start of any non-trivial change, fuzzy requirements, non-code plans too (grill-me).
- Not: when the spec is already written and agreed.

## vs alternatives
- skill-superpowers-brainstorming: auto-triggers, ends in a design doc + plan; prefer if you run Superpowers.
- skill-addyosmani-agent-skills (interview-me / spec-driven-development): similar, spec-first; prefer with that set.
- skill-pocock-to-spec: no interview, synthesizes the conversation into a spec; use after grilling.

## Notes
Plain markdown, no scripts. Run `/setup-matt-pocock-skills` once per repo (tracker, labels, docs dir).

## Sources
- https://github.com/mattpocock/skills ; https://skills.sh/
- https://buildtolaunch.substack.com/p/grill-me-skill-better-ai-results (Jenny Ouyang, 2026-08-05; used grill-me on her own projects, results self-reported, one-question-at-a-time pace can feel slow)
