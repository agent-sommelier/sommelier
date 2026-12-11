---
id: skill-trailofbits-skills
type: skill
title: Trail of Bits security skills
summary: "Security-firm audit skills: static-analysis (Semgrep/CodeQL), variant-analysis, differential-review, insecure-defaults, supply-chain risk"
keywords: [security, vulnerability, security audit, secure coding, static analysis, trail of bits, semgrep, codeql, variant analysis, supply chain risk, insecure defaults, find vulnerabilities, security bugs, audit my code, is my code safe]
tags:
  activity: [security, code-review]
  object: [codebase, github]
  technique: [plugin]
status: active
alternatives: [strat-adversarial-multi-account-security-test]
superseded_by: none
source_url: https://github.com/trailofbits/skills
install: "/plugin marketplace add trailofbits/skills"
signals: {stars: 8755, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
40+ plugins from Trail of Bits: static-analysis, semgrep-rule-creator, variant-analysis, differential-review,
insecure-defaults, sharp-edges, supply-chain-risk-auditor, agentic-actions-auditor (GitHub Actions),
property-based-testing, mutation-testing, constant-time-analysis, building-secure-contracts, yara-authoring.

## When to use / not
- Use: security review of a diff or repo, writing Semgrep rules, auditing CI workflows and dependencies.
- Not: general code style review.

## vs alternatives
- plugin-claude-security: security plugin bundle; compare scope before stacking both.
- skill-addyosmani-agent-skills (security-and-hardening): checklist-level guidance; prefer for app devs without audit tooling.
- Built-in `/security-review` is the no-install first pass.

## Notes
Lower star count than hype repos but highest credibility (professional security firm). Some skills call external tools (semgrep, codeql).

## Sources
- https://github.com/trailofbits/skills ; https://www.shareuhack.com/en/tools/claude-skills-ranking
