---
id: feat-context-compaction
type: feature
title: "Context window management: /context, /compact, auto-compact, /clear"
summary: "Inspect context with /context, summarize with /compact [focus] or rewind-summarize, tune /autocompact; /clear between unrelated tasks."
keywords: [context window, compact, summarize conversation, token usage, save tokens, long session, clear context, context full, context limit, autocompact, long conversation, conversation too long, forgets earlier, start fresh, out of context]
tags:
  activity: [meta]
  object: [claude-code]
  technique: [context-management, memory]
status: active
alternatives: []
related: [feat-subagents, strat-prompt-cache-friendly-sessions, model-claude-previous-gen]
implements: [strat-handoff-doc-fresh-session]
superseded_by: none
source_url: https://code.claude.com/docs/en/context-window.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- Context holds: system prompt, MEMORY.md, CLAUDE.md, rules, skill descriptions, MCP tool names, file reads, tool
  output, replies. `/context` shows a live breakdown.
- `/compact [focus]` replaces history with a summary; `/rewind` > "Summarize from/up to here" compacts part of it.
- `/autocompact 500k` (or `/config` "Auto-compact window") sets when auto-compaction fires. `/clear` starts fresh.
- Default window `auto` (checked 2026-12-11): on native-1M models (Fable, Opus 4.7+, Sonnet 5+, Haiku 5.5) it is
  400K, so compaction runs at ~367K; `/autocompact 1M` opts out (then ~967K). Size is saved per model version;
  `autoCompactWindow` / `modelSettings.<model>.autoCompactWindow`, `--autocompact`, `CLAUDE_CODE_AUTO_COMPACT_WINDOW`.
  Videos advising "lower it from ~967K to 400K for unattended runs" (Nate Herk, Dec 2026) describe what is now the default.
- Survives compaction: root CLAUDE.md, unscoped rules, auto memory, current plan, up to 5 recent files, invoked skill
  bodies (capped). Path-scoped rules reload on demand.
- Native 1M: Fable, Opus 4.7+, Sonnet 5+, Haiku 5.5; Opus/Sonnet 4.6 only via the `[1m]` variant (else compact at
  200K); Haiku 4.5 = 200K (model-claude-previous-gen). Matters on Bedrock/Vertex, where aliases may resolve to 4.x.

## When to use / not
- `/clear` between unrelated tasks (cheapest, best adherence). `/compact` with a focus when continuing the same task.
- Push bulky exploration into subagents; keep CLAUDE.md small; disable unused plugins/MCP servers.
- For very long agent runs, prefer a structured handoff file + fresh context over repeated compaction.
- Quick questions about the session: `/btw` (feat-btw-side-chat) answers without adding to context.
- Claude Code Projects manage context for you (threads auto-compact, coordinator uses recent messages + memory).

## Notes
- 1M context isn't free: long contexts cost more per turn and reduce adherence; Haiku 5.5 prices rise above 100k-token prompts.
- v2.1.341: /compact, auto-compact and /rewind write summaries directly (faster).
- Cache cost: `/compact` rebuilds the conversation cache once - cheap while warm, expensive after a break past the
  TTL (e.g. resuming an old session). `/rewind` returns to an already-cached prefix; `/recap` summarises without
  replacing history. Idle sessions on the 1 h TTL may be compacted automatically (`idleCompaction: false` to stop).
- Anthropic (relayed): one long all-day session costs more than the same work in several short ones; Claude Code's
  cache hit rate is usually 90%+, yet re-reading a whole day's context still adds up.

## vs alternatives
- feat-checkpointing-rewind: undo instead of summarize. feat-subagents: keep noise out in the first place.

## Sources
- https://code.claude.com/docs/en/context-window.md
- https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- https://code.claude.com/docs/en/prompt-caching.md (Compacting the conversation)
- https://www.youtube.com/watch?v=0RF9ml43ups (Nate Herk, 2026-11-22; [05:48]-[06:55])
- https://code.claude.com/docs/en/model-config.md (Default auto-compact thresholds, Compaction near 400K)
- https://www.youtube.com/watch?v=hdFfDdPXRVk (Nate Herk 2026-12-04; /autocompact 400k tip [02:13]-[02:46])
- https://www.youtube.com/watch?v=WH-CuZEQa_A (ByteGrad 2026-11-22; /context breakdown, /compact <focus> [19:49]-[21:14])
