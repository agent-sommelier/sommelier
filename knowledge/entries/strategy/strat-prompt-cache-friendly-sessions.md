---
id: strat-prompt-cache-friendly-sessions
type: strategy
title: Prompt-cache-friendly sessions - set model and setup first, then only append
summary: "Cache is prefix-matched, per model: set model and fast mode before first message, then only append; send cheap side work to subagents."
keywords: [prompt cache, cache, cache hit, cache expiry, switch model, save tokens, cut costs, cache miss, cache friendly, cache read, costs jump, changed settings, mid conversation, cheaper sessions, token bill]
tags:
  activity: [meta, coding]
  object: [claude-code, claude-api, usage-cost]
  technique: [prompt-caching, context-management, model-selection, subagent]
status: active
alternatives: []
related: [strat-task-start-playbook]
superseded_by: none
source_url: https://code.claude.com/docs/en/prompt-caching.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
Every turn re-sends the whole context. The API reuses it only as an exact prefix match: system prompt + tools,
then CLAUDE.md/memory, then messages. A change anywhere re-bills everything after it. Caches are per model (and per
speed). Anthropic: "we build our entire harness around prompt caching" and declares SEVs when the hit rate drops.
Rules (verified in Claude Code docs, Dec 2026):
1. Pick the model, fast mode and connectors at the top of the session, then only append messages.
2. Don't switch the main model mid-task. In a 100k-token Opus session, asking Haiku costs more than letting Opus
   answer. For cheap side work, use a `model: haiku|sonnet` subagent (its own cache; the parent's stays warm) or a new
   session. `opusplan`, and skills/commands with a `model:` value, are model switches too.
3. Effort: changing it mid-session keeps the cache on Fable 5.1+, Opus 5.5, Sonnet 5.5, Haiku 5.5 (API key or
   subscription). It still re-reads uncached on Bedrock/Vertex/gateways, HIPAA orgs, older models.
4. Tools: with tool search on (default on supported models), MCP tools are deferred stubs, so connecting or dropping
   a server, or a bare deny rule, no longer breaks the cache. Without tool search, adding/removing tools re-bills all.
5. Cache-safe: editing files or CLAUDE.md (reloads only on /clear or /compact), permission/output-style changes,
   invoking skills, /recap, /rewind, /btw, spawning subagents, toggling /advisor.
6. Cache-breaking: model switch, fast-mode toggle, plugin MCP changes, /compact (one rebuild; cheap while warm,
   expensive after a long break), many images (oldest dropped in batches), a Claude Code upgrade.

## Cache lifetime (TTL)
- Subscription within plan usage: main conversation 1 h; subagents, workflows, compaction 5 min.
- API key, cloud provider, or usage credits past the plan limit: 5 min everywhere.
- Override: `promptCacheTtl` / `CLAUDE_CODE_PROMPT_CACHE_TTL` (`5m`|`1h`), `subagentPromptCacheTtl`; 1 h writes cost
  more (Opus 5.5: 5m write $5, 1h write $8, read $0.20 per MTok).
- Watch it: `/usage` shows a `Prompt cache (main)` line (hit ratio, warm/cold, likely cause of the last miss);
  status line `prompt_cache` fields; the VS Code prompt box has a built-in cache countdown clock.

## When to use / not
- Use: long sessions, big contexts, subscription limits, API cost control.
- Not a reason to never /clear: unrelated tasks still belong in fresh sessions (one long all-day session costs more).

## Notes
- Long-run data point (#4 FPS from scratch, Fable 5.2, creator claim): 8 h autonomous, no human feedback, 445M input
  tokens mostly cache hits, ~$550 API-equivalent - supports keeping a long build in one append-only session.
- Practitioner data: ~200:1 tokens read vs written on agentic Opus work (Nate Herk, 7 tasks); Claude Code's cache hit
  rate "usually runs in the 90s" (Brad Abrams, Anthropic).
- Keep-warm mods (Nate Herk "cache-keeper", Ben AI "Cache Clock") show the TTL countdown and send a small ping before
  expiry; claimed 400k rebuild ~$3.40 vs ~$0.08 to keep warm. Ben AI's pack (Haiku input router, effort optimizer,
  subagent model selector, 250k handoff, screenshot shrinker) is a closed zip behind an email sign-up: unreviewed
  code that sees every prompt (feat-mods) - don't install it; rebuild an idea with the plugin-authoring skill.
- Conflicts resolved: "start on Sonnet, escalate to Opus mid-task" re-bills the whole context - escalate effort
  first, or choose the model at session start (feat-effort-levels escalation order).

## Sources
- https://code.claude.com/docs/en/prompt-caching.md (opened 2026-12-11)
- https://claude.com/blog/lessons-from-building-claude-code-prompt-caching-is-everything (Thariq Shihipar, 2026-04-30)
- https://www.youtube.com/watch?v=0RF9ml43ups (Nate Herk, 2026-11-22; blog [02:12]-[03:35], TTL [04:34], mod [04:47]-[05:21], Abrams [06:17])
- https://www.youtube.com/watch?v=4d6OK7IGdBU (Ben AI, 2026-11-10; mods [00:37]-[01:43], Cache Clock [08:54]-[10:11])
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16; #4 [20:59]-[21:29]); per-case detail in research/videos/5xOdW1uoqLg-cases.md
