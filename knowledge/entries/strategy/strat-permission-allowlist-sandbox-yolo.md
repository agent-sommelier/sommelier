---
id: strat-permission-allowlist-sandbox-yolo
type: strategy
title: Allowlist safe commands and keep skip-permissions inside a sandbox
summary: Use /permissions allowlists and auto mode for daily work; reserve --dangerously-skip-permissions for containers or VMs running long tasks.
keywords: [permissions, permission settings, allowlist, auto mode, sandbox, yolo mode, deny rules, permission prompts, allow commands, permission rules, safe commands, run in container, stop asking permission, too many prompts, skip permissions]
tags:
  activity: [security, meta]
  object: [claude-code]
  technique: [permissions, hooks]
status: active
alternatives: []
related: [strat-secrets-handling]
superseded_by: none
source_url: https://www.infoq.com/news/2026/01/claude-code-creator-workflow
signals: {evidence: high, official: no}
pending_proposal: [prop-2026-12-11-safety-layers-sandbox-deny-automode]
last_verified: 2026-12-11
---
## What
- Allowlist: `/permissions` (or `.claude/settings.json` `permissions.allow`) for build/test/lint/git-read commands;
  check it into the repo so the team shares it (Boris Cherny almost never skips permissions).
- `fewer-permission-prompts`-style scan of your transcripts to find the read-only commands worth allowlisting.
- Auto mode (Shift+Tab): a classifier approves routine actions and stops risky ones; it is the built-in starting
  mode for terminal/VS Code since v2.1.283 (ykdojo tip 31). `"defaultMode": "auto"` takes effect only in user/managed
  settings or `--settings` - in project `.claude/settings.json`/`.local.json` it is ignored (feat-permission-modes).
- Truly unattended loops: `--dangerously-skip-permissions` only in a container/VM/devcontainer with no prod
  credentials (ykdojo tip 19 `safeclaw`), or the built-in sandbox.
- Pair with deny rules/PreToolUse hooks for secrets and destructive commands.
- Knowledge, not yet this ontology's default (-> pending proposal
  proposals/2026-12-11-safety-layers-sandbox-deny-automode.md): Anthropic's layered setup and its test for what
  becomes a deny rule (Lydia Hallie, Nov 2026): "if Claude gets this wrong once, can I take
  it back?" Reversible (code/tests/docs edits, anything git reverts) -> leave to the model and auto mode. Not reversible
  (permanent deletes, exposing a secret, sending something outside) -> a rule, e.g.
  `"deny": ["Read(./.env)", "Read(~/.ssh/**)"]` (auto mode would otherwise allow reading `.env`). Deny rules are checked
  before the classifier, so they are the only guarantee in the harness; add the OS sandbox (feat-sandbox-bash) for
  what commands' child processes can reach. Force-push guard: `"Bash(git push --force*)", "Bash(git push * --force*)",
  "Bash(git push -f*)", "Bash(git push * -f*)"`.

## When to use / not
- Use: every regular setup.
- Not: never skip permissions on your main machine with real credentials, SSH keys or prod access.

## Pros / Cons
- Pros: far fewer prompts without losing the safety net; reproducible team settings.
- Cons: allowlists need upkeep; auto-mode classifier is not a security boundary (blocked 89% of swapped dangerous
  commands in Anthropic's study vs 13.6% for humans - better than clicking "allow", which Anthropic says doesn't work).

## vs alternatives
- strat-human-gate-irreversible-actions: domain-specific approvals (money, hardware, posting).
- strat-agent-trust-layers: full bound/watch/respond design incl. the six appropriate-trust settings.

## Sources
- https://www.infoq.com/news/2026/01/claude-code-creator-workflow
- https://github.com/ykdojo/claude-code-tips (tips 19, 31)
- https://code.claude.com/docs/en/settings
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, AIE 2026-11-12; deny rules [06:03]-[07:12])
- https://www.youtube.com/watch?v=_uyN-ie7L9g (CJ Avilla, AIE 2026-11-10; click-allow [19:22])
- https://www.youtube.com/watch?v=O7DN7V65F4k (Maddy Zhang 2026-12-06; deny list on screen [05:30]-[05:48])
