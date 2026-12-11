---
id: skill-anthropic-webapp-testing
type: skill
title: webapp-testing (Anthropic official)
summary: "Official skill to test local web apps with Python Playwright: start servers, screenshot, read console logs, verify UI behavior."
keywords: [web app, webapp testing, test automation, e2e test, playwright, ui verification, screenshot, local web app, test locally, browser console logs, ui check, dev server, button works, check my website, click through ui]
tags:
  activity: [testing, frontend]
  object: [web-ui, browser]
  technique: [browser-automation, verification]
status: active
alternatives: [skill-playwright-skill, skill-testmu-agent-skills]
related: [skill-superpowers-verification-before-completion]
superseded_by: none
source_url: https://github.com/anthropics/skills/tree/main/skills/webapp-testing
install: "/plugin install example-skills@anthropic-agent-skills"
signals: {stars: 206664, last_commit: 2026-12-04, official: yes}
last_verified: 2026-12-11
---
## What
Helper `with_server.py` manages dev-server lifecycle; agent writes native Playwright Python scripts
(reconnaissance-then-action pattern) to click through and assert on a local app.

## When to use / not
- Use: verifying your own web app after a change; quick E2E checks.
- Not: maintaining a real test suite in JS/TS (use the project's runner) or browsing the open web.

## vs alternatives
- mcp-chrome-devtools: DevTools MCP for performance traces/console/network; prefer for debugging rather than test flows.
- skill-playwright-skill: JS Playwright, model writes and runs arbitrary automation; prefer for general automation.
- skill-agent-browser: CLI with snapshot refs, far fewer tokens per step; prefer for interactive exploration.
- skill-testmu-agent-skills: framework-specific test authoring (Cypress, Jest, pytest...); prefer for test suites.

## Notes
Requires Python + playwright installed. In the Claude desktop app the built-in Browser pane / preview tools may be simpler.

## Sources
- https://github.com/anthropics/skills
