---
id: skill-superpowers-verification-before-completion
type: skill
title: verification-before-completion (obra/superpowers)
summary: "Forces the agent to run verification commands and read the output before claiming anything is done, fixed or passing."
keywords: [verification, verify completion, self-check, run tests, verify before done, evidence before completion, prove it works, claims done, never ran the tests, claims fixed, said it works, false success, not actually fixed, check before claiming]
tags:
  activity: [testing, coding]
  object: [codebase]
  technique: [verification]
status: active
alternatives: []
part_of: plugin-superpowers
superseded_by: none
source_url: https://github.com/obra/superpowers/tree/main/skills/verification-before-completion
install: "/plugin install superpowers@claude-plugins-official"
signals: {stars: 335899, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
"Evidence before assertions always": no "should work now" without fresh command output; applies before commits/PRs.

## When to use / not
- Use: any agent that tends to over-claim success; cheap and broadly useful.
- Not: needed if your own CLAUDE.md rules already enforce the same.

## vs alternatives
- skill-anthropic-webapp-testing: actually drives a browser to verify web apps; complementary.

## Sources
- https://github.com/obra/superpowers
- https://www.mejba.me/blog/superpowers-plugin-claude-code-review (Engr Mejba Ahmed, 2026-04-14, revised 2026-08-14; weekly user of Superpowers 6.3.0, no benchmarks; names it the one skill to keep if limited to one: evidence before assertions)
