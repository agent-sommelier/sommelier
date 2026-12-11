---
id: tool-spec-kit
type: tool
title: GitHub Spec Kit - spec-driven development toolkit
summary: "GitHub's SDD toolkit: specify CLI scaffolds constitution, spec, plan and tasks commands for Claude Code and other agents."
keywords: [spec kit, spec-driven development, sdd, specification, requirements, specify cli, github spec kit, constitution, spec-kit, spec before code, project constitution, specify command]
tags:
  activity: [planning, coding, architecture]
  object: [codebase]
  technique: [planning-mode, prompting]
status: active
alternatives: []
implements: [strat-spec-driven-development-files]
superseded_by: none
source_url: https://github.com/github/spec-kit
install: "uvx --from git+https://github.com/github/spec-kit.git specify init <project>"
signals: {stars: 154949, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
`specify init` installs slash commands: /constitution, /specify, /clarify, /plan, /tasks, /analyze, /implement,
producing versioned spec/plan/task Markdown that drives implementation; agent-agnostic integrations.

## When to use / not
- Use for greenfield features where requirements must be written, reviewed and traced to tasks.
- Heavy for small fixes; spec docs can drift if not maintained.

## Pros / Cons
- + GitHub-maintained, huge adoption, artifacts reviewable by humans.
- - Many documents (token and time cost); process can feel bureaucratic.

## vs alternatives
- tool-bmad-method: full agile persona team (PM, architect, SM); prefer for larger product scope.
- tool-gsd-core: lighter context-engineering + phases; prefer for solo speed.
- plugin-superpowers: skills-based plan/TDD without spec artifacts; prefer for code-centric work.

## Sources
- https://github.com/github/spec-kit
