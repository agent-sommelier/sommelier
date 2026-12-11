---
id: skill-agent-browser
type: skill
title: agent-browser (Vercel Labs)
summary: "Skill for Vercel's agent-browser CLI: headless browser driven by compact accessibility snapshots with element refs; token-efficient."
keywords: [browser automation, web automation, headless browser, crawling, agent-browser, vercel agent-browser, element refs, token efficient browsing, fill web forms, click through website, accessibility snapshot, browser cli]
tags:
  activity: [automation, testing, research]
  object: [browser]
  technique: [browser-automation]
status: active
alternatives: [skill-dev-browser, skill-playwright-skill, skill-browserbase-skills, skill-anthropic-webapp-testing, tool-playwright-cli, tool-ego-lite]
related: [strat-reference-image-first-build]
superseded_by: none
source_url: https://github.com/vercel-labs/agent-browser
install: "npx skills add vercel-labs/agent-browser"
signals: {stars: 56043, last_commit: 2026-12-10, installs: 2000000, official: no}
last_verified: 2026-12-11
---
## What
`agent-browser open|snapshot|click @e3|fill|screenshot` - a Rust CLI over Chromium. The skill teaches the
snapshot-ref loop. #2 on skills.sh (2.0M installs).

## When to use / not
- Use: agent-driven navigation, form filling, scraping, UI checks from any agent without MCP.
- Not: when Claude in Chrome / the desktop Browser pane is available and you need your logged-in sessions.

## vs alternatives
- mcp-playwright: Microsoft Playwright MCP; prefer where MCP is standard, costs more context per step.
- tool-playwright-cli: Microsoft's CLI (ships its own skill); prefer for Playwright-native recording/codegen.
- skill-dev-browser: keeps named pages alive and lets the agent script them; prefer for long dev/debug loops.
- skill-playwright-skill: full Playwright scripts; prefer for complex, repeatable flows.
- skill-browserbase-skills: cloud browsers (stealth, CAPTCHA-heavy sites, scale); prefer for remote/parallel.

## Notes
Installs a native binary + Chromium. Vercel Labs = experimental arm of Vercel.
CLI install: `npm install -g agent-browser` then `agent-browser install` (downloads Chrome for Testing once).
Design-reference use: "study this site's design and build something similar" - it scrolls, takes full-page
screenshots and can record video so the agent sees animations (see strat-reference-image-first-build).

## Sources
- https://github.com/vercel-labs/agent-browser ; https://skills.sh/
- https://www.youtube.com/watch?v=-bv2xKQzZio (AI LABS, 2026-11-12; [02:48]-[03:27])
