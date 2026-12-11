---
id: feat-code-mode
type: feature
title: Code Mode (experimental) - Claude writes JS that chains tool calls
summary: "Experimental (CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1): Claude writes JS that chains many tool/MCP calls in one step; v2.1.323+, terminal only."
keywords: [code mode, code execution, chain tool calls, repl, batch tool calls, save tokens, experimental feature, many tool calls, fewer round trips, script tool calls, javascript tool calls, repeated tool calls, slow mcp calls, fewer turns, programmatic tool calling]
tags:
  activity: [coding, meta]
  object: [claude-code]
  technique: [context-management, mcp, hooks, permissions]
status: watch
alternatives: []
related: [feat-dynamic-workflows, strat-anthropic-agent-and-tool-design, strat-harness-subtraction-per-model]
implements: [strat-scripted-batch-edits]
superseded_by: none
source_url: https://code.claude.com/docs/en/code-mode.md
install: "CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude   (or env block in ~/.claude/settings.json; ignored in project settings)"
signals: {official: yes}
stage: experimental
last_verified: 2026-12-11
---
## What
The `REPL` tool runs Claude-written JavaScript: parallel `$\`rg ...\`` commands, `edit()`, MCP tools, results
filtered before Claude reads them. You see the tool calls; `Ctrl+O` shows the code. Confirm once on first start.

## When to use / not
- Use: a change repeated across many files, searches whose results need filtering, independent commands in parallel.
- Not: VS Code panel, Desktop app, cloud sessions; gateways, HIPAA/ZDR orgs; Claude in Chrome or computer use.

## Requirements
v2.1.323+ (cloud providers v2.1.331+), native build, Opus 5.5 / Sonnet 5.5 / Haiku 5.5 / Fable 5.2, interactive
terminal session; Windows needs Git for Windows. Subagents with a `tools` list need `REPL` added.

## Notes
- Resume only with Code Mode on. Foreground code stops after 10 min; background code up to 2 h (auto/bypass modes).
- Auto-mode classifier reviews the code, not each call (it can't see runtime values): keep deny/ask rules and
  PreToolUse hooks per tool name; `ask: ["REPL"]` to approve each block; cover `Grep|Glob` in search hooks;
  PostToolUse hook on `REPL` can redact output. Org block: managed env `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=0`.
- CHANGELOG v2.1.339 added Remote Control, `/background` and `/fork` to Code Mode; the docs page still lists them
  as unavailable - check the current docs.
- Agent teams (verified in docs): before v2.1.326 Code Mode refuses to start with agent teams on ("can't be used
  together with agent teams yet"); v2.1.326+ runs teammates in Code Mode in in-process display mode (split panes
  start without it). Mods hooking tool calls need v2.1.327+. Remote Control is still listed unavailable.
- Measured (JeredBlu, v2.1.325, 420 MCP tools, n=1): startup context 19.6k vs 29.7k tokens; YouTube-MCP read task
  message tokens 23.5k vs 44.8k but 30 s vs 22 s; OpenRouter remote-connector task 5% vs 14% context, 39 s vs 44 s
  (filtered inside the script instead of 9 separate calls). Works on remote claude.ai connectors. Per-call results
  over 100,000 characters are not kept in the REPL.
- His verdict: clearly better for long read/filter tasks over MCP; write tasks were sometimes "wonky" (anecdotal,
  contrasts with the docs' multi-file-edit pitch). Pair read-only prompts with deny rules for billed MCP tools.

## Sources
- https://code.claude.com/docs/en/code-mode.md (opened 2026-12-11)
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md (2.1.339, 2.1.331)
- https://youtu.be/AnUH-wLTizU (AI Engineer, Schmid: "one tool that runs code" [13:58])
- https://www.youtube.com/watch?v=wSYqwfd5mV0 (JeredBlu, 2026-11-16; setup [01:01]-[01:30], startup [01:31]-[01:54],
  read task [01:54]-[02:36], connector task [04:27]-[06:16])
