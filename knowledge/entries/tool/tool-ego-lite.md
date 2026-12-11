---
id: tool-ego-lite
type: tool
title: ego lite (citrolabs) - agent browser with your logged-in state
summary: "Free Chromium for agents; imports Chrome/Edge logins into separate task Spaces, doesn't take your mouse; vendor: faster than agent-browser."
keywords: [ego, ego browser, agent browser, stay logged in, browser automation, logged-in browser, ego lite, browser spaces, use my logins, already signed in, import chrome logins, browser profiles]
tags:
  activity: [automation, testing]
  object: [browser]
  technique: [browser-automation, skill]
status: watch
alternatives: []
superseded_by: none
source_url: https://github.com/citrolabs/ego-lite
install: "download from https://lite.ego.app"
signals: {stars: 27333, last_commit: 2026-12-10, license: MIT, official: no}
last_verified: 2026-12-11
---
## What
Repo: "The fastest browser for AI agents ... built for sharing your logged-in browser state with your AI agents,
like Codex or Claude Code, without disturbing you." Imports your Chrome/Edge profile; agents work in their own
Spaces; Claude Code drives it via an `/ego-browser` skill that writes one JS snippet doing all steps in one pass.
Vendor benchmark (31 tasks, sponsor segment): 398 s avg vs agent-browser 605 s / playwright-cli 648 s; success 93.5%
vs ~63%; $1.64 vs $2.66 per task - unverified.

## When to use / not
- Use: agent tasks on sites where you are logged in, while you keep using your own browser.
- Not: when Claude in Chrome (feat-browser-chrome) already covers it; untrusted tasks near banking/admin sessions.

## Pros / Cons
- Pros: logged-in state without handing over your main Chrome; popular (27k stars), MIT.
- Cons: copies your session cookies into a third-party app; numbers are the vendor's own.

## vs alternatives
- feat-browser-chrome: official, uses your real Chrome. skill-agent-browser: headless, clean profile, token-efficient.

## Sources
- https://github.com/citrolabs/ego-lite (checked 2026-12-11)
- https://www.youtube.com/watch?v=S2bgAvhOync (Eric Tech, 2026-11-26; sponsor segment [06:21]-[08:12]; detail in research/videos/S2bgAvhOync.md)
