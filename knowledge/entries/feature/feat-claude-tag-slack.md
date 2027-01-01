---
id: feat-claude-tag-slack
type: feature
title: Claude Tag (Claude in Slack channels)
summary: "Team/Enterprise: tag @Claude in Slack channels to hand off bugs, docs, data questions; runs in an ephemeral sandbox, billed by usage."
keywords: [claude tag, claude in slack, slack bot, tag claude, slack channel, team assistant, slack integration, at claude, hand work in slack, triage channel, channel watching, fix bugs from slack]
tags:
  activity: [automation, coding, meta]
  object: [claude-code]
  technique: [cloud-session, mcp]
status: active
alternatives: [feat-remote-control]
related: [feat-cloud-sessions-projects, feat-mcp-connectors]
superseded_by: none
source_url: https://claude.com/docs/claude-tag/overview
signals: {official: yes}
stage: ga
last_verified: 2027-01-02
---
## What
- Anyone in a paired Slack workspace mentions `@Claude` in a channel, thread or DM and hands it work (reproduce a bug
  and open a PR, turn a thread into a doc or tickets, answer a data question). It posts a checklist in the thread.
- Each task runs in an ephemeral sandbox (not on your computer), discarded when the conversation goes idle.
- Access: connectors, plugins and skills set by an Owner or Claude Tag admin for all of Slack, one workspace or one
  channel; repos via the Claude GitHub App; members may allow their own claude.ai connectors for their requests.
- Scheduled jobs, channel watching and triggers; channel memory.
- GA on Team and Enterprise (Claude Code v2.1.345 changelog), first-party only; not on Free, Pro, Max, Ultra or
  third-party deployments.

## When to use / not
- Use: team work in shared channels - alert triage, intake channels, decision threads to docs, status digests,
  bug reports to draft PRs - where no one should need a seat or a local session.
- Not: personal work on your own files (Claude Code or Cowork); individual plans; anything needing your local machine.

## Notes
- Publisher: Anthropic · Access: what admins connect (repos, trackers, warehouses), Slack content of the channel ·
  Main risk: anyone in a channel can trigger work on the connected systems; restrict who can use it and set a limit.
- Setup once by an Owner at claude.ai/admin-settings/claude-tag: `@Claude connect` in Slack gives a pairing code;
  set a monthly spend limit, add Claude to channels, launch.
- Billing: channel and group-DM work draws from the org usage balance under the spend limit (no per-seat charge);
  one-to-one DMs run on the sender's own claude.ai seat. Pilot with a limit and watch the per-channel usage page.
- Self-hosted Agent Proxy (public beta) needs Claude Tag: injects credentials for runners; no Git over SSH or
  GitHub GraphQL through it; not with HIPAA, CMEK or FERPA settings.

## vs alternatives
- feat-remote-control: drive your own local session from a phone; Claude Tag is shared, sandboxed and admin-governed.

## Sources
- https://claude.com/docs/claude-tag/overview (plans, billing, sandbox, setup, uses)
- https://code.claude.com/docs/en/self-hosted-agent-proxy.md (agent proxy beta and limits)
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md (2.1.345 GA on Team/Enterprise)
