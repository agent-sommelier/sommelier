---
id: skill-storybook-skills
type: skill
title: Storybook skills (component-docs, write-stories, test-stories, ui-review)
summary: "Storybook 11's own agent skills + AGENTS.md workflow: reuse components, write and test stories, UI review; vendor's pick over its MCP."
keywords: [storybook, write stories, reuse components, design system, ui review, storybook skills, test stories, component docs, component library, document components, react components, component tests]
tags:
  activity: [frontend, design, testing]
  object: [web-ui]
  technique: [verification]
status: active
alternatives: []
superseded_by: none
source_url: https://storybook.js.org/docs/ai/connect
install: "npx storybook automigrate skills"
signals: {stars: 91961, last_commit: 2026-12-10, official: yes, version: 11.0.4}
last_verified: 2026-12-11
---
## What
Repo-local skills installed by `storybook init` (default yes), by the `skills` automigration when upgrading from 10,
or by `npx storybook automigrate skills`: `/storybook-setup`, `/storybook-upgrade`, `/component-docs`,
`/write-stories`, `/test-stories`, `/ui-review` into `.claude/skills/` (and `.agents/skills/`), plus
`skills-lock.json` and a Storybook section in `AGENTS.md` (also added to CLAUDE.md if it does not import AGENTS.md).
That section makes every UI change look up components first, write stories, then run
`npx storybook tools test run --changed`. Each skill pulls its full text from the installed Storybook, so it matches
the project's version; `storybook upgrade` updates them.

## When to use / not
- Use: Storybook 11 projects (React, Vue 3, angular-vite, Svelte, Web Components, SolidJS) where agents keep
  rebuilding components that already exist. Story tests need the Vitest addon (Vite builder).
- Not: frameworks outside that list; teams that want MCP tools instead of CLI commands (use mcp-storybook).

## Pros / Cons
- Pros: vendor-recommended; no running dev server; committed with the repo so the whole team gets one version.
- Cons: new in Storybook 11; the AGENTS.md section runs on every UI change (edit or remove the markers to change it).

## vs alternatives
- mcp-storybook: same capabilities via MCP tools, needs Storybook running; prefer only if you need MCP.

## Notes
- An experimental Claude Code plugin (`claude plugin marketplace add storybookjs/storybook`, then
  `claude plugin install storybook@storybook`) installs the same skills per machine plus `/storybook-init`; the vendor
  recommends the repo-local skills instead.

## Sources
- https://storybook.js.org/docs/ai/connect ; https://storybook.js.org/docs/ai/skills (docs source, 2026-12-11)
- https://github.com/storybookjs/storybook/tree/next/code/lib/claude-plugin
