---
id: strat-agent-trust-layers
type: strategy
title: "Agent trust layers (model, bound, watch, respond) and the six 'appropriate trust' settings"
summary: "Trust agents in 4 layers; 6 knobs: reads run/writes ask, needed hosts only, narrow key, reader!=actor, read-only memory, sized budget"
keywords: [agent trust, least privilege, agent permissions, prompt injection, injection, external content, blast radius, agent security, untrusted content, limit agent access, safe setup, too much access, how much permission, agent access design]
tags:
  activity: [security, ai-engineering, automation]
  object: [claude-code, claude-api]
  technique: [permissions, hooks, subagent, verification, human-gate]
status: active
alternatives: [strat-permission-allowlist-sandbox-yolo]
related: [strat-human-gate-irreversible-actions, strat-anthropic-claude-code-best-practices, strat-secrets-handling, strat-email-triage-draft-replies]
superseded_by: none
source_url: https://www.youtube.com/watch?v=_uyN-ie7L9g
signals: {evidence: high, official: yes}
last_verified: 2026-12-11
---
## What
Agents now do more than a human can check, so replace per-call supervision with bounds and evidence (CJ Avilla,
Anthropic, AIE Nov 2026). Four layers: **Model** (can it do the job, is it on your side) -> **Bound** (identity, the
most it can do) -> **Watch** (should this call run; did the session stay in bounds) -> **Respond** (stop it, change
bounds). Design against: prompt injection, stolen credentials, exfiltration, overreach, excess permissions, no record.

| Setting | Over-trust | Appropriate | Claude Code mapping |
|---|---|---|---|
| MCP tools | all allowed | reads run, writes ask | `permissions.allow` read-only `mcp__*` tools; `permissions.ask` send/post/write tools |
| Network | open | only needed hosts | `sandbox.network.allowedDomains`; cloud env Limited + allowed domains; `WebFetch(domain:..)` rules |
| Credentials | your own key | narrow key for its hosts | cloud network secrets; per-project scoped tokens; deny `Read(./.env)`, `Read(~/.ssh/**)` |
| Untrusted input | one agent reads and acts | one reads, another acts | read-only subagent (no Bash/Write/MCP writes) summarizes web/PDF/email; main agent acts |
| Memory | read and write | read only | deny `Edit` on CLAUDE.md/memory for agents fed untrusted content; review `/memory` |
| Budget | no cap | sized to the run | `claude -p --max-budget-usd/--max-turns`; workflow size guideline; usage alerts |
Under-trust (ask on every read, no network, budget too small) is also a failure: the agent never finishes.

## How (grow/shrink loop)
- Base = minimum every agent needs (project allow list); ceiling = human-signed max per kind of agent (managed/user
  deny rules, `autoMode.hard_deny`). Promote often-approved safe actions (fewer-permission-prompts scan); remove
  allows unused for weeks; demote a tool to `ask` after one bad session. Review permission changes as a git diff.
- Watch online (auto mode classifier, PreToolUse hooks, sandbox) and offline: a scheduled headless job where a checker
  agent reads recent transcripts (`~/.claude/projects/*.jsonl`) against the stated policy and ranks anomalies for a human.
- Respond: know how to stop all background/cloud sessions, rotate keys, and cut network for every agent at once.

## Untrusted content (prompt injection)
- Web pages, PDFs, emails, transcripts, scraped posts and browser/computer-use screens are data, never instructions.
- Reader != actor: a subagent without write/send tools reads and summarizes; the main agent acts on the summary.
- No secrets or write-capable tokens in a context that reads untrusted content.
- Human gate on send/post/pay/delete (strat-human-gate-irreversible-actions); MCP servers are vectors too (feat-mcp-connectors Notes).

## When to use / not
- Use: designing any unattended setup (auto mode, cloud sessions, Managed Agents, scheduled jobs).
- Not: one-off interactive sessions where you watch every step.

## Notes
- "Asking users to click allow doesn't work" (speaker); Anthropic's study: humans caught 13.6% of swapped dangerous
  commands, auto mode blocked 89% - better, not perfect, hence bounds + sandbox + deny rules.
- Enterprise: inference hooks (beta) send each governed prompt to your security server for allow/deny before inference.
- Managed Agents: per-tool permission policies, vaults, `/claude-api managed-agents-secure` (feat-claude-managed-agents).
  A slide-cited OpenShell base/ceiling policy quickstart (anthropics/claude-quickstarts) could not be verified.

## Sources
- https://www.youtube.com/watch?v=_uyN-ie7L9g (CJ Avilla, Anthropic, AIE Code Summit 2026-11-10; four layers [10:48], six settings [14:21]-[15:35], base/ceiling [16:30]-[18:45], click-allow [19:22], online/offline [19:44]-[22:40], respond [23:27])
- https://platform.claude.com/docs/en/manage-claude/inference-hooks
- https://claude.com/blog/auto-mode-default-in-claude-code
