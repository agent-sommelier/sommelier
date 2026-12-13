---
id: skill-dev-browser
type: skill
title: dev-browser (Sawyer Hood)
summary: "CLI + skill (v1.0, Puppeteer/Bun) driving Chrome via scripts on persistent named pages. macOS/Linux only; native Windows unsupported."
keywords: [browser, dev browser, web debugging, browser automation, dev-browser, puppeteer, persistent pages, chrome scripts, sawyer hood, control chrome, test in browser, scrape page, click website]
tags:
  activity: [testing, debugging, frontend]
  object: [browser, web-ui]
  technique: [browser-automation]
status: active
os: [macos, linux]
alternatives: [skill-playwright-skill, tool-ego-lite]
superseded_by: none
source_url: https://github.com/SawyerHood/dev-browser
install: "npm install -g dev-browser && dev-browser install-skill --claude"
signals: {stars: 6776, last_commit: 2026-11-03, official: no}
last_verified: 2026-12-11
---
## What
v1.0 (released 2026-11-03; rc since 2026-09-04) replaced the Playwright/QuickJS 0.2 tool with the Bun binary
formerly called doobie. The agent pipes short JavaScript scripts to `dev-browser`; scripts get real Puppeteer Page
objects plus helpers (`page.snapshot()` accessibility tree with `ref/eN` refs, `page.shot()`, `waitForLoad()`).
Named pages persist in a warm daemon between calls. Launch an isolated Chrome profile (headless or not), or attach
with `--connect` to Chrome started by `dev-browser chrome` (dedicated profile) or any CDP endpoint. Also an MCP
server: `claude mcp add dev-browser -- dev-browser mcp --headless`.

## Platforms
macOS and glibc Linux only. README (checked 2026-12-11): "Windows and musl Linux are not yet supported" - so not
on native Windows; WSL2 (glibc Linux) is the only route there.

## When to use / not
- Use: long scripted browsing or debugging sessions on macOS/Linux where pages should stay open between calls.
- Not: native Windows, one-off runs (a plain script is enough), or logged-in personal profiles you do not trust the scripts with.

## vs alternatives
- skill-agent-browser: simpler CLI, bigger community, runs on Windows; prefer as the default.
- skill-playwright-skill: one-shot scripts; prefer for single runs.

## Notes
- The skill file comes from `dev-browser install-skill --claude` (~/.claude/skills/dev-browser). The old
  `/plugin marketplace add sawyerhood/dev-browser` path is listed in the README as legacy.
- 0.2 scripts must swap `snapshotForAI()`/`getByRef()` for `snapshot()`/`ref/eN`; state lives in ~/.dev-browser/v1.
- Each script runs in a `node:vm` context, which is not a security sandbox; attach mode exposes a real profile, so
  allow `Bash(dev-browser *)` only where you trust the scripts.
- Independent test (see Sources) was run on the pre-1.0 version; the 1.0 Puppeteer/Bun rewrite is not covered by it.

## Sources
- https://github.com/SawyerHood/dev-browser (README and releases v1.0.0-rc.1..v1.0.0, checked 2026-12-11)
- https://techstackups.com/comparisons/we-tried-different-ways-to-give-claude-code-access-to-a-web-browser/ (Kolawole Mangabo, Tech Stackups, 2026-01-07, updated 2026-05-31; one author, one docs app, ccusage tokens with 7-10% margin: dev-browser used about 33% fewer tokens than Anthropic's Chrome extension, 2-3 s startup, scripting needed, break-even near 15-20 actions; tested the pre-1.0 Playwright-based version)
