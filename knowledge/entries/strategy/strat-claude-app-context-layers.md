---
id: strat-claude-app-context-layers
type: strategy
title: "Teach claude.ai in layers: instructions, a Project per job, Skills, Design System"
summary: "claude.ai: account instructions for all chats, one Project per job (rules+files), Skills for reused methods, Design System for brand."
keywords: [project instructions, claude projects, instructions, skills vs projects, teach claude, design system, small business, run a shop, custom instructions, account instructions, my brand, recurring jobs, set up claude.ai, repeat myself, remember my business]
tags:
  activity: [meta]
  object: [claude-app]
  technique: [memory, skill, prompting]
status: active
alternatives: []
superseded_by: none
source_url: https://www.youtube.com/watch?v=Z2alL7ve3bg
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Where to put what you teach Claude on claude.ai (non-developer view; Claude Code's equivalent is CLAUDE.md vs skills):
1. Settings > account instructions: who you are and tone rules for every chat.
2. A Project per job, not one per business: e.g. customer replies / promotion / sales bookkeeping as separate
   Projects, each with its rules and reference files (price list, booking policy).
3. A Skill for a method you repeat in many places ("how to work", e.g. review replies whose tone depends on the star
   rating). Create by chatting ("make a skill named ..."), check in Customize > Skills; it auto-loads or runs as /name.
4. A Design System (Claude Design) for logo, colours, fonts and copy tone, picked when creating designs.
Decision rule (video): done in one place -> project instructions; done the same way in many places -> skill.
Demo: with price list + booking rules in the Project, "write the reply" alone gave the correct first-visit price,
and for a slot it could not check it wrote two variants because the rules said bookings are the owner's call.

## When to use / not
- Use: small business / office users repeating the same kinds of chats on claude.ai.
- Not: repo work - use CLAUDE.md, skills and hooks in Claude Code (strat-anthropic-claude-code-best-practices).

## Pros / Cons
- Pros: short prompts work because context lives in the right layer; skills travel across Projects.
- Cons: rules duplicated across Projects drift; Skill names must be English.

## vs alternatives
- feat-claude-app-memory-projects: automatic memory; edit it, but put deliberate rules in instructions/Projects.
- feat-skills: the skill mechanism itself.

## Notes
- Anthropic's own blog states the same split (Projects = what to know, Skills = how to do it); the video's account
  instructions layer and Design System layer are not covered there.
- Customer-facing text: add "address every complaint, add nothing not stated, ask before offering compensation" -
  a bare request invented a cause and promised a free redo (strat-anthropic-prompting-current-models).

## Sources
- https://claude.com/blog/skills-explained (Anthropic, 2026-03-05; Projects hold background for one body of work, Skills hold
  procedures across chats, "copying the same instructions across multiple Projects" is the sign to make a skill)
- https://www.youtube.com/watch?v=Z2alL7ve3bg (Greenkokki AI, 2026-11-14; layers [12:40]-[17:35], rule [17:28], review demo [02:31]-[05:05]; detail in research/videos/Z2alL7ve3bg.md)
