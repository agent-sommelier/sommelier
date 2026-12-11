---
id: mcp-chrome-devtools
type: mcp
title: Chrome DevTools MCP (Google)
summary: "Official Google Chrome DevTools MCP: control/inspect live Chrome - performance traces, network, console, screenshots; --slim = fewer tools."
keywords: [chrome devtools, debugging, performance profiling, chrome, network requests, devtools, performance trace, network tab, console logs, slow page, inspect page, debug frontend, javascript errors, web vitals, debug website]
tags:
  activity: [debugging, frontend, testing]
  object: [browser, web-ui]
  technique: [browser-automation, verification]
status: active
alternatives: [mcp-playwright, skill-anthropic-webapp-testing, tool-playwright-cli]
related: [plugin-frontend-design]
superseded_by: none
source_url: https://github.com/ChromeDevTools/chrome-devtools-mcp
install: "claude mcp add chrome-devtools -- npx chrome-devtools-mcp@latest"
signals: {stars: 63280, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
Google's MCP server wrapping Puppeteer + DevTools protocol: navigation/input, performance trace recording and insights
(LCP, CLS), network request inspection, console messages, emulation, screenshots. Also `chrome-devtools-mcp@claude-plugins-official`.

## When to use / not
- Use for frontend debugging: why a page is slow, which request fails, console errors after a change.
- Not for Firefox/WebKit coverage or test-suite generation (use Playwright).

## Pros / Cons
- + Official, deepest Chrome introspection, `--slim` reduces tool surface, `--isolated`/`--headless` options.
- - Chrome only; full tool set is large (context cost); attaching to a real profile exposes cookies/sessions.

## vs alternatives
- mcp-playwright: cross-browser automation/testing; prefer for E2E flows.
- mcp-browser-use: agentic browsing incl. cloud browsers; prefer for task-level web automation.

## Notes
- Use `--isolated` to avoid touching your personal Chrome profile.
- Usage statistics collection is ON by default: add `--no-usage-statistics` to the server args to opt out.

## Measured (A/B, Opus 5.5)
Slow bakery page with 6 planted problems: both sides fixed all 6 (first paint 8.8 s -> <0.5 s). Difference is
evidence: with the MCP Claude measured in Chrome (first paint 1272 -> 8 ms, CLS 0); without it Claude argued from
file sizes and could not time the page. Verdict small; slightly less time and cost - worth it when you need proof.

## Sources
- https://github.com/ChromeDevTools/chrome-devtools-mcp (README telemetry flag, opened 2026-12-11)
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; 13-skill with/without A/B; [13:16]-[14:37])
