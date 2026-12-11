---
id: strat-verification-feedback-loop-browser
type: strategy
title: Give Claude a way to verify - browser and screenshot-driven iteration
summary: "Default check for any web app, game or 3D build: Claude runs, clicks and screenshots its output (Chrome/Playwright) and fixes until it passes"
keywords: [feedback loop, screenshot, browser testing, self verification, visual check, web game, browser game, screenshot loop, check in browser, verify visually, game screenshot, check it works, never looked at it, test it yourself, looks broken]
tags:
  activity: [testing, frontend, design, game-dev, creative-coding]
  object: [browser, web-ui, 3d]
  technique: [verification, browser-automation]
status: active
alternatives: []
superseded_by: none
source_url: https://www.infoq.com/news/2026/01/claude-code-creator-workflow
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
Boris Cherny calls a feedback loop the most important tip ("2-3x" better results). For UI:
1. Give Claude a runnable target: dev server + Chrome extension (`claude --chrome`), Playwright MCP/CLI, the desktop
   preview pane, or a simulator. For TUIs: `tmux send-keys` + `capture-pane` (ykdojo tip 9).
2. Prompt: "After each change, open the page, take a screenshot, compare with <mock/description>, fix, repeat until
   it matches and the console is clean."
3. Paste a mock/screenshot as the target (Ctrl+V image) for pixel comparison.
4. Ask for a final verification table (claim -> how verified -> result).

## When to use / not
- Use: any front-end, app or visual change; bug repro; flows with forms and state; every greenfield web game, 3D
  scene or creative-coding build (the default check; add a blind critic or measurement scripts only on top).
- Not: headless libraries (tests suffice); sites behind auth you don't want an agent driving.

## Pros / Cons
- Pros: catches the "compiles but looks broken" class; PRs arrive working; less human QA.
- Cons: screenshots cost tokens; slow loops; self-judging bias (add a blind critic for taste).

## vs alternatives
- strat-blind-critic-subagent: independent judge instead of the builder.
- strat-tdd-failing-tests-first: deterministic checks for logic.

## Notes
- Official framing (Claude Code best practices, "Give Claude a check to run"): a check that comes back pass/fail,
  e.g. "a browser screenshot next to the mockup"; ask for evidence (the command output or the screenshot). After
  Claude says it is done, the built-in `/verify` has it build, run and look at the app.
- Cheapest effective layer: one screenshot loop in the main session. It needs no subagent; motion/audio/perf need
  scripts (strat-instrument-unperceivable-quality).

## Sources
- https://code.claude.com/docs/en/best-practices (Give Claude a check to run; opened 2026-12-11)
- https://www.infoq.com/news/2026/01/claude-code-creator-workflow
- https://github.com/ykdojo/claude-code-tips
- https://marmelab.com/blog/2026/04/24/claude-code-tips-i-wish-id-had-from-day-one.html
