---
id: skill-playwright-skill
type: skill
title: playwright-skill (lackeyjb)
summary: "General-purpose Playwright automation: the agent writes and runs custom JS Playwright scripts for testing, scraping and screenshots."
keywords: [playwright, browser automation, e2e test, scraping, playwright script, playwright automation, playwright scraping, playwright-skill, screenshot script, automate website, scrape website, test my website, screenshot websites]
tags:
  activity: [testing, automation]
  object: [browser, web-ui]
  technique: [browser-automation]
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/lackeyjb/playwright-skill
install: "npx skills add lackeyjb/playwright-skill --skill playwright-skill --global --yes"
signals: {stars: 3360, last_commit: 2026-12-01, official: no}
last_verified: 2026-12-11
---
## What
Model-invoked skill with a runner that executes ad-hoc Playwright scripts (visible browser by default),
auto-detects dev servers, saves screenshots to /tmp.

## vs alternatives
- mcp-playwright: MCP tools instead of generated scripts; prefer for step-by-step interactive control.
- skill-anthropic-webapp-testing: official, Python, local apps only; prefer for trust.
- skill-agent-browser: persistent browser with compact snapshots; prefer for multi-step interactive tasks (fewer tokens).
- skill-dev-browser: persistent pages + scripting; prefer for long debugging sessions.

## Notes
Executes arbitrary generated code with network access; keep it away from logged-in profiles.

## Sources
- https://github.com/lackeyjb/playwright-skill
