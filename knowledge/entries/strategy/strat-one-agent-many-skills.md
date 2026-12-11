---
id: strat-one-agent-many-skills
type: strategy
title: One general agent plus skills instead of a fleet of role agents
summary: "One general agent + domain skills beats per-job agents or CEO/CTO role-play org charts; split only by model strength or independent work."
keywords: [skills over agents, single agent, multi-agent, role play, skill-centric, know-how, company structure, role agents, ceo cto agents, org chart agents, agent company, too many agents, virtual company]
tags:
  activity: [meta, ai-engineering, planning]
  object: [claude-code]
  technique: [skill, subagent]
status: active
alternatives: [tool-bmad-method]
superseded_by: none
source_url: https://ai.engineer/talks/agent-skills
signals: {official: yes, published: 2025-12-08}
last_verified: 2026-12-11
---
## What
Anthropic's "Don't Build Agents, Build Skills Instead" (Barry Zhang & Mahesh Murag, AI Engineer Code 2025): the
agent underneath (Claude Code) is already general; what is missing is domain expertise, so package it as skills.
Slide: models = processors, agents = OS, skills = applications.
Practice:
- Don't create a new project folder + CLAUDE.md + memory per "agent"; keep one agent and add/improve skills, starting
  with the most-used ones.
- Anti-pattern (Heodeu AI, Dec 2026): forcing a company org chart (CEO/CTO/PM agents) onto the sequential stages of one
  job - every hand-off leaks context and quality drops.
- Splitting does pay when it follows model strengths (strat-multi-vendor-orchestration), truly independent work
  (feat-subagents, file ownership), or heavy reading you want out of the main context.

## When to use / not
- Use: deciding whether to build a "new agent" for a job; cleaning up a sprawl of agent personas/projects.
- Not: parallel independent tasks or cross-model review, where separate workers are the point.

## Pros / Cons
- Pros: one context, one place to improve; skills are portable (open standard).
- Cons: a big skill library needs pruning (feat-doctor-prompt-audit) and good descriptions to trigger.

## vs alternatives
- strat-anthropic-agent-and-tool-design: when you do build agents, simplest pattern first.
- tool-bmad-method: persona framework; works only because its artefacts (PRD, stories) carry the context.

## Sources
- https://ai.engineer/talks/agent-skills (talk page, checked 2026-12-11)
- https://www.youtube.com/watch?v=S2bgAvhOync (Eric Tech, 2026-11-26; recap [00:00]-[02:38], [10:17]; detail in research/videos/S2bgAvhOync.md)
- https://www.youtube.com/watch?v=DIOWx683NdU (Heodeu AI, 2026-12-08; role-play anti-pattern [11:15]-[12:18]; detail in research/videos/DIOWx683NdU.md)
