---
id: plugin-claude-plugins-official
type: plugin
title: claude-plugins-official (Anthropic official plugin marketplace)
summary: "Anthropic-managed marketplace of ~316 reviewed plugins (Anthropic + partner): dev workflows, LSPs, vendor MCP bundles. Default first stop."
keywords: [plugin, marketplace, official plugins, install plugin, anthropic, claude-plugins-official, official marketplace, partner plugins, reviewed plugins, trusted plugins, safe plugins, recommended plugins, default marketplace]
tags:
  activity: [meta, coding]
  object: [claude-code]
  technique: [mcp, skill]
status: active
alternatives: [plugin-knowledge-work-plugins, plugin-wshobson-agents]
related: [src-claude-plugin-directory]
superseded_by: none
source_url: https://github.com/anthropics/claude-plugins-official
install: "/plugin install <name>@claude-plugins-official"
signals: {stars: 49572, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
The official Claude Code plugin marketplace (`claude-plugins-official`). Each entry is reviewed by Anthropic or a
partner. Contents: Anthropic dev plugins (feature-dev, pr-review-toolkit, code-review, commit-commands, hookify,
ralph-loop, claude-md-management, claude-code-setup, plugin-dev, mcp-server-dev, skill-creator, session-report,
security-guidance, claude-security), ~12 language LSPs (typescript-lsp, pyright-lsp, gopls-lsp...), and vendor bundles
(playwright, chrome-devtools-mcp, context7, github, figma, notion, slack, linear, sentry, supabase, vercel,
serena, firecrawl, exa, postiz, superpowers, mattpocock-skills...).

## When to use / not
- Use first when looking for a plugin: review gate filters most noise; vendor bundles are the vendor-maintained path.
- Browse in-app with `/plugin` (Discover tab) or claude.ai/customize/plugins. Local cache: `~/.claude/plugins/plugin-directory-cache-v2.json` (4k+ listings incl. unreviewed community ones).

## Pros / Cons
- + Reviewed, one-command install, auto-update for official marketplace.
- - "Reviewed" is not a security audit of every MCP backend; vendor plugins still get OAuth access to your data.

## vs alternatives
- plugin-knowledge-work-plugins: role/business plugins (design, PM, sales...) built for Cowork too; prefer for non-coding roles.
- plugin-wshobson-agents: community mega-collection of agents/commands; broader but unreviewed.

## Notes
- If missing: `/plugin marketplace add anthropics/claude-plugins-official`.
- Each enabled plugin adds skills/agents/MCP tools to context; enable per need, disable unused ones.

## Sources
- https://github.com/anthropics/claude-plugins-official (marketplace.json, 2026-12-10)
