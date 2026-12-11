---
id: mcp-playwright
type: mcp
title: Playwright MCP (Microsoft)
summary: "Microsoft's browser automation MCP: drives Chromium/Firefox/WebKit via accessibility snapshots for E2E checks, scraping and UI verification."
keywords: [playwright, browser automation, e2e test, browser testing, screenshot, playwright mcp, end to end, accessibility snapshot, ui verification, firefox webkit, automate browser, accessibility tree, click through site, microsoft playwright, test login flow]
tags:
  activity: [testing, frontend, automation]
  object: [browser, web-ui]
  technique: [browser-automation, verification]
status: active
alternatives: [tool-playwright-cli, skill-playwright-skill, skill-agent-browser, tool-ego-lite]
related: [plugin-frontend-design]
implements: [strat-verification-feedback-loop-browser]
superseded_by: none
source_url: https://github.com/microsoft/playwright-mcp
install: "claude mcp add playwright -- npx @playwright/mcp@latest"
signals: {stars: 40876, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
Vendor MCP server exposing ~20+ browser tools (navigate, click, type, snapshot, screenshot, network, tabs). Uses the
accessibility tree, so no vision model is needed. Also packaged as `playwright@claude-plugins-official`.

## When to use / not
- Use for verifying UI changes, reproducing user flows, filling test forms on localhost, cross-browser checks.
- Not for driving your logged-in daily Chrome (use Claude in Chrome built-in feature) or deep perf debugging (Chrome DevTools MCP).

## Pros / Cons
- + Official, cross-browser, headless or headed, isolated profiles.
- - Heavy context: tool schemas plus full page snapshots per step; long sessions burn tokens fast.

## vs alternatives
- mcp-chrome-devtools: Chrome-only but adds performance traces, console/network deep inspection; prefer for debugging.
- tool-playwright-cli: same engine via CLI + skill, keeps snapshots on disk; prefer for long or repeated runs to save tokens.
- mcp-browser-use: LLM-driven high-level browsing or your real Chrome; prefer for open-ended web tasks.

## Notes
- Claude Code defers MCP tool schemas via tool search, but snapshots still land in context.
- Browsing untrusted sites = prompt-injection surface; keep permission prompts on for form submits.

## Sources
- https://github.com/microsoft/playwright-mcp ; https://playwright.dev/agent-cli/introduction
