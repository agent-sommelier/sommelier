---
id: skill-find-skills
type: skill
title: find-skills (Vercel Labs)
summary: "Meta-skill that searches the skills.sh ecosystem via npx skills find/add when the user asks for a capability."
keywords: [find skills, search skills, install skills, recommend skills, find a skill, skill search, skill for this, install a skill, find-skills, is there a skill, any skill for, skill exists, skills.sh, new capability]
tags:
  activity: [meta]
  object: [claude-code]
  technique: [skill]
status: active
alternatives: []
related: [src-skills-sh]
superseded_by: none
source_url: https://github.com/vercel-labs/skills/tree/main/skills/find-skills
install: "npx skills add vercel-labs/skills --skill find-skills"
signals: {stars: 43110, last_commit: 2026-12-10, installs: 4800000, official: no}
last_verified: 2026-12-11
---
## What
Tells the agent to run `npx skills find <query>` / `npx skills add <owner/repo>` / `npx skills update` and browse
https://skills.sh when a request might be served by an existing skill. #1 on skills.sh all-time (4.8M installs).

## Local status
Installs to `~/.claude/skills/find-skills`; copying the SKILL.md alone (vercel-labs/skills, commit 71e158f, checked
2026-12-05) works without the npx installer.

## When to use / not
- Use: "is there a skill for X", discovering options before building one.
- Not: as a trust filter. Search results are ranked by installs, which are gamed (see src-skills-sh).
  Consult this ontology first; use find-skills for gaps.

## Notes
- Security: `npx skills add` copies third-party SKILL.md + scripts into your agent dirs; read them first.
- Vercel Labs is a vendor lab but not Anthropic; the CLI targets ~80 agents (README 2026-12: OpenCode,
  Claude Code, Codex, Cursor "and 75 more").

## vs alternatives
- skill-anthropic-skill-creator: builds/evaluates your own skill; prefer when nothing credible exists.
- Snyk's audit rates find-skills medium risk (indirect prompt injection from third-party content); other scanners rate copies differently.

## Sources
- https://github.com/vercel-labs/skills ; https://skills.sh/
- https://snyk.io/blog/snyk-vercel-securing-agent-skill-ecosystem (Randall Degges, Snyk, 2026-02-17; names find-skills, shows a medium-risk indirect prompt injection finding from third-party skills.sh/GitHub content; Snyk announces the scanning together with Vercel)
