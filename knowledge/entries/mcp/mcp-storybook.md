---
id: mcp-storybook
type: mcp
title: Storybook MCP (reuse existing components and stories)
summary: "Component docs, props and stories so new UI reuses the design system; Storybook 11: React/Vue/Angular/Svelte/WC/Solid; vendor prefers skills"
keywords: [storybook, reuse components, design system, component library, ui components, react, existing components, component props, component stories, inventing new components, existing buttons, duplicate components, our own components, component catalog]
tags:
  activity: [frontend, design, testing]
  object: [web-ui]
  technique: [verification]
status: active
alternatives: [skill-storybook-skills, skill-vercel-web-design-guidelines]
superseded_by: none
source_url: https://storybook.js.org/docs/ai/reference/mcp-server
install: "npx storybook add @storybook/addon-mcp && npx mcp-add --type http --url http://localhost:6006/mcp --scope project"
signals: {official: yes, version: 11.0.4, last_release: 2026-12-10}
last_verified: 2026-12-11
---
## What
Addon `@storybook/addon-mcp` (11.0.4, peer `storybook ^11`) serves an MCP endpoint from the running Storybook
(`localhost:6006/mcp`). Same capabilities as Storybook's skills, as MCP tools: `docs-list`, `docs-show`,
`docs-show-story` (need a components manifest), `stories-preview`, `stories-changed`, `stories-find-by-component`
(Vite module graph), `test-run` (Vitest addon, a11y checks), `review-create`. The agent still runs shell commands
(`npx storybook skills <id> --mcp`). A published Storybook (e.g. a team design system) can be connected remotely.
Demo (Storybook 10 era): Claude imported the existing `BookmarkForm` instead of writing a new form.

## When to use / not
- Use: projects that document components in Storybook and want the agent on MCP tools rather than CLI commands.
- Renderers (Storybook 11): React, Vue 3, Angular (angular-vite), Svelte, Web Components, SolidJS.
- Not: by default - Storybook recommends its own skills (`npx storybook automigrate skills`) over the MCP; Webpack
  Angular; projects without stories (nothing to read).

## Pros / Cons
- Pros: official; reuse + self-testing in one server; stories double as visual states for verification.
- Cons: needs the Storybook dev server running; adds MCP tool definitions to context; running both MCP and skills
  gives the agent two sets of instructions (vendor says remove the addon after moving to skills).

## vs alternatives
- skill-storybook-skills: vendor's recommended path, no running server, versioned with the repo; prefer by default.
- mcp-figma: design intent from Figma files; Storybook: what is actually built in code. Use both for design-to-code.

## Sources
- https://storybook.js.org/docs/ai/connect (docs/ai/connect.mdx, checked 2026-12-11)
- https://storybook.js.org/docs/ai/reference/mcp-server ; npm @storybook/addon-mcp 11.0.4 (2026-12-10)
- https://storybook.js.org/blog/storybook-mcp-for-react/ (2026-03-23, updated 2026-09-11)
- https://www.youtube.com/watch?v=WH-CuZEQa_A (ByteGrad 2026-11-22; demo [06:57]-[08:24])
