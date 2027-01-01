---
id: feat-cloud-sessions-projects
type: feature
title: "Claude Code in the cloud (claude.ai/code, --cloud, teleport) and Projects"
summary: "Run sessions on Anthropic VMs from web/app/CLI (claude --cloud), pull back via --teleport; Projects coordinate many cloud threads over days."
keywords: [cloud session, web coding, teleport, cloud projects, long-running task, remote execution, network secrets, parallel sessions, claude.ai/code, run in cloud, cloud vm, close my laptop, browser coding, keep running offline, from any device]
tags:
  activity: [coding, automation]
  object: [claude-code, github, mobile-app, claude-app]
  technique: [cloud-session, subagent]
status: active
stage: beta
alternatives: [feat-remote-control]
related: [feat-scheduled-tasks-cloud, feat-sandbox-bash, strat-parallel-sessions-worktrees]
implements: [strat-local-cloud-handoff-teleport, strat-orchestrator-workstream-delegation]
superseded_by: none
source_url: https://code.claude.com/docs/en/claude-code-on-the-web.md
signals: {official: yes}
last_verified: 2027-01-02
---
## What
- Cloud sessions: start at claude.ai/code, Claude app Code tab, Desktop (Cloud env), or `claude --cloud "<task>"`
  (`--remote` deprecated). Follow up `claude -p "msg" --cloud <id>`; bring locally with `claude --teleport [id]` / `/tp`.
  GitHub via Claude GitHub App or `/web-setup`; local repo without GitHub is uploaded as a bundle (<100 MB).
  `/autofix-pr` turns on PR auto-fix.
- Projects (public beta): one ongoing conversation at claude.ai/code or Desktop; Claude spins parallel "threads"
  (cloud, or your PC via Remote Control), keeps project instructions (16k chars) and `MEMORY.md`. Project settings >
  General sets the **Coordinator** model and the **Threads** model/effort separately (Anthropic: Fable decides and
  judges, Opus 5.5 does the work). Threads compact automatically and the coordinator works from recent messages,
  threads and project memory, so you don't manage /compact or /clear there. Threads run in auto mode.
- Environment (per cloud environment): network **None / Limited (default: package registries, GitHub, cloud SDKs +
  your allowed domains) / Full**; env vars (readable by anyone using the env); **network secrets** (key attached by
  Anthropic's proxy to requests for listed hosts - the session never sees it); setup script (cached if < ~5 min).
  Git credentials stay outside the VM (scoped proxy). Uncommitted `.env`, `*.pem`, `id_rsa` are left out of uploads.

## When to use / not
- Use: long or parallel work that should continue with the laptop closed; mobile kickoff; multi-week efforts (Projects).
- Not: user-level MCP servers/plugins/settings or `~/.claude` config. Local-only files: a cloud session can use a
  folder on your computer through Desktop (Pro/Max/Ultra: Desktop v5.11492.5+ macOS/Linux, v19.28495.0+ Windows;
  Team: v19.28495.0+ plus Owner toggles).
- `/big-bets` (public beta) starts large cloud efforts.
- What loads (verified 2026-12-11): a single-repo cloud session reads the repo's committed `.claude/settings.json`
  (permission/deny rules, hooks, env) and `.mcp.json` - so commit deny rules and they come along (Anthropic advice).
  Project threads and multi-repo sessions do NOT apply repo permission rules, hooks, env or `.mcp.json`: use
  server-managed settings or the cloud environment there. User `~/.claude/*` and `settings.local.json` never load.
- Anthropic out-of-the-loop recipe (Nov 2026): give one bigger-than-usual task, make CI catch what you care about,
  configure network/secrets/setup script, start it in the cloud, see where it gets stuck. The VM is disposable but
  pushes and connector messages are not - keep auto mode and deny rules on.

## Notes
- Plans: Pro, Max, Ultra, Team, Enterprise (a seat that includes Claude Code). Usage counts toward plan; no VM charge.
- Not available with ZDR/HIPAA/CMEK or Bedrock/Vertex/Foundry. Idle VMs are reclaimed; workflows' results persist.
- Cloud sessions load repo `.claude/skills` but not your local user plugins.
- Independent confirmation (Factory "Workstreams", Nov 2026): same coordinator/threads design; practitioners keep the
  coordinator from doing any work itself, tell it their situation so it propagates constraints to threads, and
  cascade from the strongest model down. Rules: strat-orchestrator-workstream-delegation.

## vs alternatives
- feat-remote-control: keep running locally, steer remotely. feat-agent-view-and-teams: local background sessions.

## Sources
- https://code.claude.com/docs/en/claude-code-on-the-web.md
- https://code.claude.com/docs/en/cloud-environments.md
- https://code.claude.com/docs/en/settings.md (Settings in cloud sessions)
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, AIE 2026-11-12; cloud [09:20]-[10:43], Projects [15:10]-[16:30], recipe [17:02])
- https://code.claude.com/docs/en/claude-projects.md
- https://code.claude.com/docs/en/agents.md
- https://www.youtube.com/watch?v=OU0iA4Xo3Xw (Factory/Dex Horthy 2026-11-10; orchestrator slides [13:30]-[14:30], [35:28]-[36:07])
