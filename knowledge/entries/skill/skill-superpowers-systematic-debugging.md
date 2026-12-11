---
id: skill-superpowers-systematic-debugging
type: skill
title: systematic-debugging (obra/superpowers)
summary: "Four-phase root-cause process (investigate, pattern, hypothesis, fix) that blocks guess-and-patch fixes on any bug or test failure."
keywords_ko: [디버깅, 버그수정, 원인분석, 오류해결, 원인찾아, CI실패, CI로그, 빌드실패]
tags:
  activity: [debugging, coding]
  object: [codebase]
  technique: [verification]
status: active
alternatives: []
part_of: plugin-superpowers
superseded_by: none
source_url: https://github.com/obra/superpowers/tree/main/skills/systematic-debugging
install: "/plugin install superpowers@claude-plugins-official"
signals: {stars: 335899, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
"Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes". Includes
root-cause tracing and defense-in-depth references; escalates after 3 failed fixes to question the architecture.

## vs alternatives
- skill-pocock-diagnosing-bugs: phase-gated loop that also covers performance regressions; prefer outside Superpowers.
- skill-addyosmani-agent-skills (debugging-and-error-recovery): lighter checklist.

## Sources
- https://github.com/obra/superpowers
