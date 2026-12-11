---
id: skill-caveman
type: skill
title: Caveman (token-reduction skill + local proxy)
summary: "Makes agents answer in terse caveman style (~65% fewer output tokens); v5 adds a local proxy that also trims what is read."
keywords: [save tokens, cut costs, concise answers, caveman, shorter replies, terse answers, fewer output tokens, too verbose, concise mode, reduce token usage, wordy answers, less output, cheaper answers]
tags:
  activity: [meta]
  object: [claude-code]
  technique: [context-management]
status: watch
alternatives: [skill-ponytail]
related: [strat-cost-reduction-checklist]
superseded_by: none
source_url: https://github.com/JuliusBrussee/caveman
install: "npx @caveman-ai/cli@latest"
signals: {stars: 126006, last_commit: 2026-12-08, installs: 674300, official: no}
last_verified: 2026-12-11
---
## What
Started as a SKILL.md style rule ("why use many token when few token do trick"); v5 installs a CLI + local
proxy wrapping `claude`, Codex, Gemini CLI and 30+ agents, plus a hosted "Caveman Cloud".

## When to use / not
- Use: cost-sensitive long sessions where prose output dominates spend.
- Not: user-facing explanations/reports (terse output hurts readability, esp. Korean reports per house rules).

## Pros / Cons
- + Large, measurable output-token savings; viral (126k stars).
- - v5 proxy sits between you and the API (inspect before installing; keys pass through it).
- - Style may lower clarity; not endorsed for reports to the user.

## Notes
Status `watch`: the shift from plain skill to proxy/cloud product changes the trust profile.

## Sources
- https://github.com/JuliusBrussee/caveman ; https://skills.sh/
