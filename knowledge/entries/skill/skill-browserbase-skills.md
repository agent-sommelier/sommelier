---
id: skill-browserbase-skills
type: skill
title: Browserbase skills (official)
summary: "Vendor skills for cloud browsers: natural-language browse, fetch, search, and ui-test that adversarially tests a diff in a real browser."
keywords: [cloud browser, browser automation, web scraping, ui testing, browserbase, remote browser, ui test diff, adversarial ui test, headless cloud browser, hosted browsers, browserbase browsers, fetch pages, test my web app, verify ui change]
tags:
  activity: [automation, testing, research]
  object: [browser]
  technique: [browser-automation]
status: active
alternatives: [skill-playwright-skill]
superseded_by: none
source_url: https://github.com/browserbase/skills
install: "npx skills add browserbase/skills"
signals: {stars: 3763, last_commit: 2026-11-17, official: yes}
last_verified: 2026-12-13
---
## What
Skills: browser (Stagehand-based NL automation), fetch (HTML/JSON/headers), search, ui-test (generates
adversarial UI tests from git diffs and runs them in a Browserbase session).

## When to use / not
- Use: remote or parallel browser sessions, proxies, CAPTCHA/anti-bot handling, or adversarial UI tests generated from a git diff.
- Not: local, free browsing (README: `--local` starts an isolated local browser; remote sessions still need Browserbase), or pages you must not send to a third-party cloud.

## vs alternatives
- skill-agent-browser: local, free, no account; prefer by default.
- Use Browserbase when you need remote/parallel sessions, proxies or anti-bot handling.

## Notes
Requires a Browserbase API key (paid beyond free tier); page content goes to a third-party cloud.
- README (checked 2026-12-13) now lists about 19 skills (browser, functions, browser-trace, autobrowse, ui-test, search, fetch...); only part of the set is covered above.

## Sources
- https://github.com/browserbase/skills ; https://github.com/VoltAgent/awesome-agent-skills
