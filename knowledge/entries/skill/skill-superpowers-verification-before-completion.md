---
id: skill-superpowers-verification-before-completion
type: skill
title: verification-before-completion (obra/superpowers)
summary: "Forces the agent to run verification commands and read the output before claiming anything is done, fixed or passing."
keywords_ko: [검증, 완료확인, 자체검증, 테스트실행]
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
