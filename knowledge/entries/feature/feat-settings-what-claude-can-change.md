---
id: feat-settings-what-claude-can-change
type: feature
title: "Settings Claude may change after a yes vs only the user (setup advisor facts)"
summary: "Which Claude Code/Desktop settings Claude may apply after the user's yes, which only the user can, and exact steps for the user-only ones."
keywords: [recommend settings, change settings, settings checkup, preferences, computer use, chrome extension, permission settings, setup, setup advisor, adjust preferences, toggle setting, enable setting, turn on for me, configure claude code, settings advice]
tags:
  activity: [meta, security]
  object: [claude-code, claude-app]
  technique: [settings, permissions]
status: active
alternatives: []
related: [feat-subagents, strat-task-start-playbook]
superseded_by: none
source_url: https://code.claude.com/docs/en/permission-modes.md
signals: {official: yes}
last_verified: 2026-12-13
---
## What
"Settings rules are enforced by the client regardless of what Claude decides to do"; CLAUDE.md (and this
ontology) is context, "not enforced configuration" (memory doc). So the only things that bind Claude are settings, permission prompts,
approval cards - and, in bypass mode, its own policy (protected-path writes to `.claude`, `.git`, `.mcp.json`,
`.claude.json` are allowed there without a prompt; `permissions.allow` can never pre-approve them).
Rule of thumb for every mode: Claude edits settings, agent files or hooks only after the user's explicit yes in chat.

## Claude may apply, one item at a time, after an explicit yes
- Desktop Code-tab preferences via `ccd_settings.set_setting` (`get_settings` is read-only and lists ~13 keys:
  notifications, auto-archive, branch prefix, output style, keep-awake, prompt suggestions, Remote Control *off*).
  Each change also shows the user an approval card. Observed tool text 2026-12-11.
- A claude.ai connector on/off via `set_session_connector_enabled`, only when the request needs it (account-wide).
- Non-security keys in `~/.claude/settings.json` via the `update-config` skill, merged, never replacing objects:
  `effortLevel`, `workflowSizeGuideline`, `autoCompactWindow`, `outputStyle`, `statusLine`, `env` values such as
  `CLAUDE_CODE_SUBAGENT_EFFORT`, hooks that add checks.
- Agent files (`~/.claude/agents/Explore.md` with `model: haiku`), skills, saved workflows; installing a
  plugin/skill/MCP (show source and permissions first); scheduled tasks (standing config).
- Its own session model/effort only when the user asks for that change (cost/speed questions -> propose and wait).

## Only the user (Claude explains the exact steps)
- Computer use (Desktop, macOS + Windows; Pro/Max/Ultra, Team/Enterprise beta with an Owner enabling it):
  Settings > Capabilities > Computer use > "Enable computer use" (Windows: immediate; macOS: also grant Accessibility
  and Screen Recording). CLI (macOS 14+ only): `/mcp` > computer-use > Enable. Then per session, per app: "Allow for
  this session" / "Deny"; Settings > Denied apps rejects apps without prompting.
- Claude in Chrome: install the "Claude" extension from the Chrome Web Store (v1.0.36+), sign in to the same
  claude.ai organization as Claude Code (`/status` shows it); CLI `claude --chrome` or `/chrome` > enable by default
  (costs context every session). The Desktop Browser pane needs no install.
- Permission mode: Desktop mode selector under the prompt box (Shift+Tab in CLI). Bypass needs Settings > Code
  "Allow bypass permissions mode" (Pro/Max/Ultra). Auto appears when available (no toggle). Default for new sessions:
  `permissions.defaultMode` in `~/.claude/settings.json` (`auto`/`bypassPermissions` are ignored in project files).
- Dynamic workflows: on Pro turn them on in `/config`; size via `/config` > Dynamic workflow size or
  `/config workflowSizeGuideline=small|medium|large|unrestricted` (default medium; small on Pro). Claude may instead
  write the settings key after a yes (a settings-file value hides the `/config` row).
- Connector/MCP sign-in (`/mcp`, OAuth), API keys and tokens, enabling Remote Control, answering any approval card.

## Never, even when asked (weakens Claude's own controls)
Raising its own permission mode, broad `permissions.allow` rules or `autoMode` allow lists, turning off sandbox,
deny rules or safety hooks, approving a permission prompt for the user. Gray zone: the bundled
`fewer-permission-prompts` skill adds read-only allow rules and is user-invoked by design - Claude only points to it.

## Detect before recommending (read-only, no approval)
Deferred tool list (computer-use, claude-in-chrome, scheduled-tasks, connectors), `ccd_settings.get_settings`,
`session_connectors_status`, `inventory/<PC>.md`, reading `~/.claude/settings.json`. Anthropic's own pattern:
`/usage` > `f` applies `/effort` rows itself and asks Claude to "show you each change before making it" for the rest.

## When to use / not
- Use: before proposing or applying any settings, permission, connector or plugin change, and when answering "turn X on for me".
- Not: ordinary file edits inside the project, or questions about what a setting does (read the docs for that).
- Permission-modes page re-read 2026-12-13: protected paths are writable in bypass mode, and `auto` or `bypassPermissions`
  as `defaultMode` in project settings files has no effect (the session starts in Manual mode).

## Notes
- Which of these keys are set differs per setup (check `/config` and the settings files).
- Desktop tool texts are session-observed facts; re-check them in a local session (the cloud job cannot see them).

## Sources
- https://code.claude.com/docs/en/permission-modes.md (Protected paths, bypass warning, defaultMode)
- https://code.claude.com/docs/en/desktop.md (computer use toggle, mode selector, bypass setting)
- https://code.claude.com/docs/en/computer-use.md ; https://code.claude.com/docs/en/chrome.md
- https://code.claude.com/docs/en/workflows.md (Pro enable, size guideline) ; https://code.claude.com/docs/en/costs (/usage f)
- https://code.claude.com/docs/en/memory.md (CLAUDE.md is guidance, settings are enforced)
- Claude Desktop session tool descriptions (ccd_settings, set_session_*, Agent tool), observed 2026-12-11
