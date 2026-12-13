---
id: skill-anthropic-app-provided-skills
type: skill
title: Other Anthropic app-provided skills (memory, browser, computer use, setup)
summary: "Installed anthropic-skills: consolidate-memory, import-memory, built-in-browser, chrome-browser, computer-use, setup-claude; usable now."
keywords: [built-in skills, consolidate memory, browser, chrome, computer use, import memory, installed skills, built-in browser, chrome browser skill, setup claude, merge duplicates, stale facts, tidy memory, control my computer, click on screen]
tags:
  activity: [meta, automation]
  object: [claude-app, browser, desktop]
  technique: [memory, browser-automation]
status: active
related: [skill-anthropic-skill-creator, skill-anthropic-morning]
superseded_by: none
source_url: https://claude.ai
signals: {official: yes}
last_verified: 2026-12-13
---
## What
Skills the Claude desktop app ships under `anthropic-skills:`:
- consolidate-memory: reflective pass over memory files - merge duplicates, fix stale facts, prune the index.
- import-memory: import a memory export from another assistant, additively, content treated as data.
- built-in-browser: read before using the in-app browser pane (`mcp__Claude_Browser__*`): sign-ins, tabs, preview_start.
- chrome-browser: read before using Claude in Chrome (`mcp__claude-in-chrome__*`): load tools in one ToolSearch, new tab.
- computer-use: read before controlling desktop apps; access flow, app tiers, safety rules.
- setup-claude: guided setup - role-matched plugins, connectors, a first skill.
- Also in the same set (own entries): morning, docs, google-workspace, deep-research, explain-usage, skill-creator, pdf, docx, xlsx, pptx.

## When to use / not
- Use: these trigger automatically from their descriptions; check here before installing a third-party skill that
  does the same (e.g. a browser skill when built-in-browser/chrome-browser already exist).

## Sources
- Session skill listing (Claude desktop, 2026-12-11).
- https://support.claude.com/en/articles/12123587-importing-and-exporting-your-memory (official; the memory import that import-memory handles is experimental, may drop personal details unrelated to work)
- https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome (official; Claude in Chrome: paid plans, Chrome only, needs many permissions incl. debugger, "still risky")
- No official page lists these skills by name; the help center only describes Anthropic-made skills for Excel, Word, PowerPoint and PDF (https://support.claude.com/en/articles/12512176).
