---
id: strat-adversarial-multi-account-security-test
type: strategy
title: Multi-account break-in test for your own app (user A, user B, admin subagents)
summary: "Subagents log in as user A, user B and admin, try cross-account reads and privilege escalation on your own app; proof per hole, then fix"
keywords: [security check, permission bypass, penetration test, multi-account, vibe coding security, data leak, attack simulation, security test, privilege escalation, cross-account access, hack my app, idor, another user, access control, app vulnerabilities]
tags:
  activity: [security, testing, coding]
  object: [web-ui, codebase]
  technique: [subagent, verification, browser-automation]
status: watch
alternatives: []
superseded_by: none
source_url: https://www.youtube.com/watch?v=hdFfDdPXRVk
signals: {evidence: low, official: no}
last_verified: 2026-12-11
---
## What
Instead of asking "is it secure?", make Claude attack the app it built. Prompt shape:
"Launch 3 subagents logged in as user A, user B and an admin. Try to read or change B's data as A, reach admin
pages/APIs as a user, replay or tamper with IDs and tokens. For every hole, show the request and response that
proves it. Then fix all of them in one pass and re-run the attacks."
- Catches broken object-level authorization (IDOR), missing server-side role checks, leaky list endpoints - the
  usual gaps in vibe-coded apps that a code read misses.

## When to use / not
- Use: before launching a multi-user app; after adding roles, sharing or billing.
- Only against your own app on local/staging with test accounts and test data - never third-party systems.
- Not a substitute for a real security review on regulated or high-value apps.

## Pros / Cons
- Pros: proof-required findings (few false positives); cheap to rerun after each change.
- Cons: viral-tweet origin, no eval; coverage depends on the attacks the model thinks of - add a checklist
  (OWASP API Top 10) for breadth.

## vs alternatives
- feat-code-review / plugin-claude-security: static review of the diff/repo; this exercises the running app.
- skill-trailofbits-skills: professional audit methods (Semgrep/CodeQL, variant analysis).

## Sources
- https://www.youtube.com/watch?v=hdFfDdPXRVk (Nate Herk 2026-12-04, relaying an X post by @Voxyz_ai; [10:55]-[11:12])
