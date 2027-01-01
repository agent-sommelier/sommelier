---
id: feat-effort-levels
type: feature
title: "Effort levels and model selection in Claude Code (/effort, /model)"
summary: "Effort low|medium|high|xhigh|max steers thinking depth/cost on adaptive-thinking models; prefer it over 'think harder'; /model picks alias."
keywords: [effort level, thinking depth, model selection, switch model, ultrathink, reasoning effort, change model, xhigh, max effort, think harder, reasoning depth, better reasoning, smarter answers, smarter model]
tags:
  activity: [meta, coding]
  object: [claude-code, claude-api]
  technique: [model-selection, effort, prompting]
status: active
alternatives: [feat-fast-mode]
related: [strat-prompt-cache-friendly-sessions, feat-usage-costs-limits, strat-cost-reduction-checklist, strat-task-start-playbook]
superseded_by: none
source_url: https://code.claude.com/docs/en/model-config.md
signals: {official: yes}
pending_proposal: [prop-2026-12-11-subagent-model-effort-rule]
last_verified: 2026-12-26
---
## What
- Effort: `low`, `medium`, `high`, `xhigh`, `max` via `/effort`, `--effort`, `effortLevel` setting,
  `CLAUDE_CODE_EFFORT_LEVEL`; per skill/subagent `effort:` frontmatter. `ultracode` is a separate toggle (auto
  workflows). Admins: `lockedEffortLevel`. `ultrathink` always adds a deeper-reasoning instruction for that turn
  (session effort unchanged); it also raises the turn to xhigh only in the terminal (v2.1.311+, rainbow word), VS Code
  chat and the desktop Code tab local session (v2.1.316+). Not on Bedrock/Agent Platform/gateway - set effort there.
- Claude Code defaults: Fable 5.2, Opus 5.5 and later, Sonnet 5.5 and later, Haiku 5.5 = medium; Opus 4.7 = xhigh; other models high.
  Opus/Sonnet 4.6 have no xhigh (falls back to high).
- API defaults: Fable 5.2 high, Opus 5.6/5.5 medium, Sonnet 5.6 medium (Sonnet 5.5 high), Haiku 5.5 medium. Thinking is
  adaptive and can't be disabled on Fable, Opus 5.5+ and Sonnet 5.6 (Sonnet 5.5 allows `between_tools`).
- v2.1.354: effort and auto-compact values saved for a 5.5 model don't carry over to 5.6 (set them again with
  `/effort`, `/autocompact`); Shift+Up/Down changes effort (Apple Terminal: Ctrl+X then = or -).
- Model aliases: `default`, `best`, `fable` (Fable 5.2, may need usage credits), `opus` (Opus 5.6), `sonnet`
  (Sonnet 5.6), `haiku` (Haiku 5.5), `opusplan`, `[1m]` variants. Set via `/model`, `--model`, `ANTHROPIC_MODEL`, `model`.
  Default: Opus 5.6 on Pro/Max/Ultra/Team/API (Enterprise: Opus 5.5 until the org allows 5.6; Sonnet 5.6 on Foundry
  and for setup-token CI logins). Pin: `/model claude-opus-5-5` or `ANTHROPIC_DEFAULT_OPUS_MODEL`. Bedrock/Vertex aliases may resolve to older models.

## When to use / not
- Start at the model default; raise to xhigh/max only when evals/tasks measurably improve; lower effort first to cut
  cost/latency before trimming prompts. Use effort instead of IMPORTANT/MUST/"think harder" (Anthropic guidance).
- Subagents (API effort doc, per model): Haiku 5.5 - start `medium`; `low` only for short tool tasks, because "In long
  agent prompts, the model is more likely to skip a search, stop early, or skip a check at `low`". Sonnet 5.5 -
  `medium` for well-specified agentic tasks, `high` for harder or longer ones. A subagent on another model does not
  inherit the session effort (v2.1.317): set `effort` in its definition or `CLAUDE_CODE_SUBAGENT_EFFORT`.
  Claude may set a subagent's `effort` only when the user or an instruction asks (harness rule),
  so without such a word it stays unset.
- Escalation order (official, Nov 2026): Opus 5.5 medium -> raise effort (keeps the prompt cache; a model switch
  re-reads the conversation uncached) -> only then switch to Fable 5.2.

- By how in-the-loop you are (Thariq Shihipar, Anthropic, relayed): low = fast back-and-forth you check each answer;
  medium = everyday work with a clear goal; high = things easy to miss (bugs in code you didn't write); max = hard
  problems Claude works through alone, can overthink. Creator heuristic: build on low, verify on high.
- Official Claude Code table: low = quick exchanges you review; medium = day-to-day work with a clear scope; high =
  "verification matters or edge cases are likely, such as fixing a bug in an existing codebase"; max = hard problems
  worked through alone, "prone to overthinking". "Opus 5.5 at `medium` matches or exceeds Opus 5 at `high`".
- Official: defaults are "good enough to leave alone" until a task costs too much - run `/usage` before changing.

## Notes
- Higher effort = more thinking tokens and usage. /model hides retired models (v2.1.336).
- Statusline field `effort.level` shows the current level.
- Practitioner data points (creator claims, Fable 5.2 showcase): with a complete prompt, low/medium effort is
  usually enough even for big one-prompt builds (#48 voxel engine tip); #47 (~$13) and #11 ran at medium; a
  rewritten prompt beat a sloppy one at the same High effort - prompt quality mattered more than effort.
- Cache (docs, Dec 2026): changing effort mid-session keeps the prompt cache on Fable 5.1+, Opus 5.5, Sonnet 5.5,
  Haiku 5.5 with an API key or subscription; on other models/providers it re-reads uncached (Claude Code asks first).
  Fast mode and model switches always start a fresh cache (strat-prompt-cache-friendly-sessions).
- Practitioner (Ben AI): high/max on simple tasks makes Claude wander and double-check; low asks you instead. His
  "effort optimizer" mod has Sonnet suggest a level per prompt - an idea to rebuild, not a pack to install.

## vs alternatives
- feat-fast-mode: same intelligence, faster, premium price. feat-advisor-tool: consult a stronger model only at key decisions.

## Sources
- https://www.youtube.com/watch?v=Jz4QT0vH-MU (Eric Tech 2026-11-22; effort by loop [07:20]-[08:12])
- https://code.claude.com/docs/en/best-practices.md (Change a default)
- https://code.claude.com/docs/en/model-config.md
- https://platform.claude.com/docs/en/about-claude/models/overview
- https://platform.claude.com/docs/en/build-with-claude/effort (per-model recommendations; checked 2026-12-11)
- https://code.claude.com/docs/en/best-practices.md
- https://www.youtube.com/watch?v=C33hJGt-ySg (Claude, "Fable 5.2 or Opus?" 2026-11-11; [00:12]-[00:43])
- https://youtu.be/5xOdW1uoqLg (#48 [01:14]-[01:27], #47 [01:37]-[01:55], #11 [17:22]-[17:28], bonus [25:43])
- https://code.claude.com/docs/en/prompt-caching.md (Changing effort level)
- https://www.youtube.com/watch?v=GWydKZ8udfo (Office Worker AI Playbook 2026-11-28; five levels, Opus 5.5 default medium, when high/low/max [04:36]-[06:30])
- https://www.youtube.com/watch?v=4d6OK7IGdBU (Ben AI, 2026-11-10; effort optimizer [04:53]-[06:16])
