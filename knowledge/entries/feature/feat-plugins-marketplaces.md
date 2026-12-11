---
id: feat-plugins-marketplaces
type: feature
title: Claude Code Plugins and Marketplaces
summary: "/plugin installs bundles of skills, agents, hooks, mods, MCP servers from marketplaces; official marketplace is claude-plugins-official."
keywords: [plugin, marketplace, install plugin, make a plugin, publish plugin, teammates, share with team, distribute, plugin bundle, plugin store, uninstall plugin, add extensions, bundle skills]
tags:
  activity: [meta]
  object: [claude-code]
  technique: [plugin, skill, mcp, hooks]
status: active
alternatives: []
related: [strat-vet-third-party-skills, plugin-claude-plugins-official, src-claude-plugin-directory, strat-ab-test-skill-before-adoption, feat-skills]
superseded_by: none
source_url: https://code.claude.com/docs/en/plugins/overview.md
install: "/plugin install <name>@<marketplace>"
signals: {official: yes}
last_verified: 2026-12-11
---
## What
A plugin = directory with `.claude-plugin/plugin.json` plus components: skills, agents, hooks, a hooks module (mod),
MCP servers, workflows. A marketplace = repo/dir with `.claude-plugin/marketplace.json` listing plugins.
Anthropic's official marketplace (`claude-plugins-official`) is auto-added on first interactive run; community
marketplace (`claude-community`) must be added. Everything else is third-party.

## Commands
- `/plugin` (Discover / Installed / Marketplaces / Built-in tabs), `/plugin install name@marketplace`,
  `/plugin install <git url|owner/repo>` (v2.1.337), `/plugin marketplace add <repo>`, `/reload-plugins`.
- Shell: `claude plugin install|disable|validate|configure|list --json`, `claude plugin eval` (eval suites).
- Dev: `claude --plugin-dir ./my-plugin`. Scopes: user, project (`.claude/settings.json`), local.

## When to use / not
- Use: get a ready setup in one command; share your own setup across projects/teams with versioning.
- Not: a single personal skill or MCP server works without a plugin.

## Notes
- Every enabled plugin's skill/agent descriptions sit in context every turn; check "Context cost" in /plugin and the
  "Not used recently" group; disable unused ones.
- Plugins run code as you: review third-party ones first (`claude plugin validate`).
- Cloud sessions don't load local plugins (they load repo `.claude/skills` and repo-declared plugins).
- Since v2.1.339 open sessions load newly installed plugins on their own (CHANGELOG: "instead of asking or waiting
  for /reload-plugins"); v2.1.337 already did this for installs from another terminal or a SessionStart hook.
  Videos and READMEs that say "run /reload-plugins after installing" (e.g. Nov 2026 skill A/B video, unslop README)
  describe older versions; `/reload-plugins` still exists for manual reloads.
- Popular pattern: paste "<github url> install this" and let Claude install it; review the repo first. Verify effect with
  strat-ab-test-skill-before-adoption before keeping a plugin enabled.

## vs alternatives
- feat-skills: lighter, no packaging. feat-mods: in-process JS that can draw UI. feat-mcp-connectors: external tools only.

## Sources
- https://code.claude.com/docs/en/plugins/overview.md
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md (2.1.339, 2.1.337; checked 2026-12-11)
- https://youtu.be/fuNsKrTZTEQ (install wording [00:52], description)
