---
id: feat-permission-modes
type: feature
title: "Permission modes: auto mode, plan mode, acceptEdits, dontAsk, bypass"
summary: "Shift+Tab cycles modes; auto mode (classifier-reviewed, default since v2.1.283) replaces skip-permissions; plan mode = read-only planning."
keywords: [permissions, permission mode, auto mode, plan mode, approval prompts, trusted domains, accept edits, stop asking permission, too many prompts, shift tab, bypass permissions, plan before editing, without touching files, read only mode, keeps asking]
tags:
  activity: [meta, security, planning]
  object: [claude-code]
  technique: [planning-mode, permissions]
status: active
alternatives: [feat-sandbox-bash]
related: [strat-anthropic-claude-code-best-practices, strat-parallel-sessions-worktrees, strat-secrets-handling, feat-settings-what-claude-can-change]
implements: [strat-permission-allowlist-sandbox-yolo]
superseded_by: none
source_url: https://code.claude.com/docs/en/permission-modes.md
signals: {official: yes}
pending_proposal: [prop-2026-12-11-plan-mode-guidance]
last_verified: 2026-12-11
---
## What
- `default` (alias `manual`): asks before edits, shell, network.
- `acceptEdits`: auto-approves edits and common fs commands in working dirs (asks before `mv` since v2.1.340).
- `plan`: Claude reads and proposes a plan; edits blocked until you approve (ExitPlanMode). `opusplan` model alias
  uses Opus in plan mode, Sonnet for execution.
- `auto`: a classifier reviews each action and blocks risky ones; built-in starting mode for terminal/VS Code since
  v2.1.283 (default on Pro/Max/Team from Aug 14 2026; Oct 22 2026 update: rolling out as the default for new
  sessions in most Claude apps on Pro/Max/Team). Needs a supported model. If the classifier blocks 3 actions in a
  row or 20 in total, auto mode pauses and Claude Code prompts again (not configurable; approving resumes it;
  after 3 in a row you have 2 minutes to answer). In `-p` runs a blocked action is skipped and the run continues.
- `dontAsk`: denies anything not pre-approved (locked-down CI). `bypassPermissions`: only in isolated containers/VMs.
Switch: `Shift+Tab`, `--permission-mode <mode>`, Desktop/VS Code mode selector.

## When to use / not
- auto: long tasks, fewer prompts, safer than `--dangerously-skip-permissions`. Broad allow rules (`Bash(*)`) are
  dropped in auto mode, narrow ones carry over (`autoMode.classifyAllShell: true` sends those to the classifier too).
- Auto mode trusts only the working dir and the repo's remotes configured at session start. Teach it the rest with
  prose in `autoMode` (read from `~/.claude/settings.json`, managed settings or `--settings` - never from project
  files): `environment` (e.g. "Source control: github.com/acme and all repos under it", "Trusted cloud buckets: ..."),
  `allow`, `soft_deny`, `hard_deny`. Put `"$defaults"` in every list you set or the built-in rules are lost.
  `/auto-mode-setup` drafts entries from the project and recent sessions; `claude auto-mode defaults|config|critique|reset`;
  `/permissions` > Auto mode / Recently blocked tabs.
- plan: docs' best fit is "exploring a codebase before changing it". Mechanism: edits via file tools are blocked
  until you approve, but shell commands still run (classifier-reviewed when auto mode is available). Boris Cherny
  (HN, ~Sep 2026): plan mode is "a little reminder" added to each message and never changed the toolset (prompt
  cache); with Fable and Opus 5.5 he no longer uses it - planning happens interactively in chat. The Nov 2026
  best-practices page no longer recommends plan mode; for unclear WHAT it suggests an interview -> SPEC.md ->
  fresh session. Still useful when you want a hard gate before any edit. This knowledge base still
  recommends plan mode for unfamiliar or multi-file changes.
- default: sensitive repos. dontAsk + allowlist: headless CI.

## Notes
- From 2027-02-16 auto mode requires server-side safety checks: Claude Code 2.1.345+, Desktop 19.9903.1+, Agent SDK
  0.3.345+ (TS) / 0.2.192+ (Python), GitHub Actions @v1 or v1.0.298+; remove `CLAUDE_CODE_AUTO_MODE_SERVER=0`.
- Deny/ask rules can match one MCP tool parameter, e.g. `mcp__github__create_pull_request(repo:acme*)` (2.1.352).
- Auto mode classifier requests count toward usage on Enterprise/API. It reduces prompts but is not a guarantee:
  Anthropic study (Aug 2026, 1,053 paid testers, one dangerous command swapped in per session) - humans caught 13.6%,
  auto mode blocked 89%; humans fell to ~5% after 50+ prompts. ~1 in 10 still gets through -> keep deny rules + sandbox.
- Order: allow/ask/deny rules resolve before the classifier; `permissions.deny` blocks in every mode and neither the
  classifier nor user intent overrides it. A boundary stated only in chat can be lost to compaction - make it a rule.
- `claude -p`/SDK end with `is_error: true` when auto mode can't check an action (v2.1.337).
- Admins: `permissions.disableAutoMode`. Workflow first launch asks once in auto mode.
- Since v2.1.317 Claude Code asks before a web or shell tool call sends your account email address to the network
  (adjusted in 2.1.321/2.1.325/2.1.334).

## vs alternatives
- feat-hooks: deterministic per-tool allow/deny logic on top of any mode.

## Sources
- https://claude.com/changelog/auto-mode-changes-february-16 (2026-12-18)
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (2.1.352)
- https://code.claude.com/docs/en/permission-modes.md (fallback thresholds, plan mode mechanics; checked 2026-12-11)
- https://news.ycombinator.com/item?id=49850929 (bcherny: "plan mode was useful, and is no longer useful")
- https://www.youtube.com/watch?v=O7DN7V65F4k (Maddy Zhang 2026-12-06; plan mode post [04:45]-[05:11], fallback + Oct 22 update [05:17]-[05:59])
- https://www.anthropic.com/engineering/claude-code-auto-mode
- https://code.claude.com/docs/en/auto-mode-config.md
- https://claude.com/blog/auto-mode-default-in-claude-code (study numbers)
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, AIE 2026-11-12; auto mode [04:11]-[06:03])
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
