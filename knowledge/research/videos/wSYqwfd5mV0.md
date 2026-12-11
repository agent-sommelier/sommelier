# Claude Code Finally Got MCP Code Mode (Setup + Test) — JeredBlu (2026-11-16, 6:46, 13,817 views) — https://www.youtube.com/watch?v=wSYqwfd5mV0
Trust: practitioner/influencer (hands-on demo, two terminal sessions side by side, numbers read off `/context`).
Signal 3/5: real side-by-side measurements with on-screen evidence, but n=1 per task, two tasks only, and write-task
claims are anecdotal ("could have been my mistake"). Setup on screen: Claude Code v2.1.325, Opus 5.5, Claude Max,
auto mode on, 420 MCP tools across connectors (claude.ai connectors incl. a YouTube MCP and OpenRouter), 97 skills
(10k tokens), macOS terminal.
Scope: concept/limits of Code Mode were already captured from docs (notes/AnUH-wLTizU.md -> entry feat-code-mode). Only
hands-on setup/test results and measured numbers are added here. Transcript "Cloud Code"/"clod" = Claude Code.

## Items
- [UPDATE feat-code-mode] feature — Measured: Code Mode vs normal session, startup context
  What: `/context` right after start, same repo, same MCP/skills: Code Mode 19.6k tokens (2%) vs normal 29.7k (3%).
  The ~10k gap = the normal session's "System tools 4.7k" + "MCP tools 5.4k" (420 deferred tools "loaded on-demand");
  in Code Mode MCP tools show "420 tools · 0 tokens" and no system-tools line at start. Everything else equal
  (system prompt 2.9k, MCP server instructions 4.4k, skills 10k, memory 1.6k, custom agents 798).
  Evidence: [01:31]-[01:54] f_00014 (zoomed, both panes)  Confidence: high (on screen)
  Proposed entry: add a "Measured (JeredBlu, v2.1.325)" bullet to feat-code-mode: startup -10k tokens with 420 MCP tools.

- [UPDATE feat-code-mode] feature — Measured: read-heavy MCP task (YouTube MCP, "tell me about my best video")
  What: normal: 2 tool calls, 22 s, total 69.4k (7%), Messages 44.8k; Code Mode: 30 s, total 45k (4%), Messages 23.5k.
  -> ~48% fewer message tokens, ~35% less total context, but 8 s slower on this tiny task.
  Evidence: [01:54]-[02:36] f_00015 (zoomed)  Confidence: high (on screen), n=1

- [UPDATE feat-code-mode] feature — Measured: remote-connector MCP task (OpenRouter MCP), and why it wins
  What: prompt "Using only my OpenRouter MCP (read-only lookups, don't call send-message, generate-* or any billed tool):
  find models with >=1M context that support tool calling, take the 5 cheapest by prompt price, look up each one's
  provider endpoints, report cheapest provider + uptime, one compact table". Code Mode 39 s, 5% context (50.2k, Messages
  28.7k) vs normal 44 s, 14%. Normal session: "Called Openrouter 9 times", a large result was saved to a file and it ran
  a shell command on the saved file; Code Mode did it "in one go", listing and filtering models inside the script before
  anything entered context. Verbose view (Ctrl+O) showed the MCP calls made from code, incl. one marked
  "[Result not kept here: it is over the 100,000 characters kept for one call.]" (a per-call cap on what the REPL keeps).
  Works on remote claude.ai connectors, not only local MCP servers (he had assumed local-only from the docs).
  Evidence: [04:27]-[06:16] f_00027 (39 s vs 44 s), f_00031 (50.2k / 5%, "Called Openrouter 9 times", "from saved
  file", "Ran 1 shell command"), f_00032 (verbose, 100,000-char note), f_00033-34  Confidence: high (on screen), n=1

- [UPDATE feat-code-mode] feature — Setup gotcha: will not start while agent teams is enabled
  What: first attempt failed because the experimental agent teams feature was on; turn it off in settings.json, then
  `claude update` and `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude`. Startup banner: "Code Mode (experimental) is on ·
  this session can be resumed only with Code Mode on · Remote Control isn't available in Code Mode (experimental) yet,
  so this session isn't connected. To use Remote Control, quit Claude Code and start it again with
  CLAUDE_CODE_EXPERIMENTAL_CODE_MODE set to 0." (v2.1.325 — the entry notes CHANGELOG 2.1.339 later added Remote
  Control; re-check). Terminal only (not Desktop, mobile, VS Code extension, web). The current entry lists no agent-teams
  conflict -> add it (and cross-link feat-agent-view-and-teams).
  Evidence: [01:01]-[01:30] f_00009/f_00012/f_00014 banner, [03:55]-[04:26] f_00023-24; description box
  Confidence: high (stated + description); agent-teams conflict not verified in docs by me

- [UPDATE feat-code-mode] feature — When to use: better on long read/filter tasks, "wonky" on write tasks
  What: after a few days of use: clearly better for long read-heavy tasks (big MCP/connector results to filter);
  write tasks sometimes tripped up, which he attributes to the model writing the JavaScript. Use it for read/aggregate
  over MCP/connectors; keep normal mode for edit-heavy sessions until it matures.
  Evidence: [02:36]-[02:53], [04:27]  Confidence: low-med (anecdotal; contrasts with docs pitching it for repeated
  multi-file edits — flag as a disagreement to test)

- [KNOWN strat-scripted-batch-edits / feat-code-mode] strategy — "If you already use CLIs, you already have code mode"
  What: CLIs let Claude Code/Codex pipe commands and filter output before it enters context; Code Mode brings the same
  to MCP/connectors you don't control. Evidence: [03:46]-[03:55], [06:01]-[06:16]. Confidence: med.

- [KNOWN strat-lean-claude-md-agents-import / strat-deprecated-prune-mcp-for-tokens] strategy — Context engineering
  still matters: prune and trim old MCP servers, skills and CLAUDE.md files rather than deleting them wholesale (he calls
  "throw away your CLAUDE.md and skills" advice "BS"); tool search (Jan 2026) fixed tool-definition cost, Code Mode
  targets the other half, tool results. Evidence: [00:31]-[00:59], [02:53]-[03:46]. Confidence: med (opinion).

- [NEW, low value] strategy — Constrain MCP calls to read-only/unbilled tools in the prompt for exploratory queries
  What: his prompt names forbidden tool families ("don't call send-message, generate-* or any billed tool") and the
  model reported "I only used the read-only list-models and list-model-endpoints lookups, nothing billed". A prompt is
  not enforcement — for real safety use permission deny/ask rules on those MCP tool names (which still apply per tool
  inside Code Mode per feat-code-mode). Evidence: f_00031/f_00027. Confidence: med.
  Proposed entry: none — add as a one-line tip to feat-mcp-connectors or feat-code-mode ("pair a read-only prompt with
  deny rules for billed/side-effect MCP tools").

## Outdated / superseded claims
- "Code Mode only works with local MCP servers" — shown working on remote claude.ai connectors (OpenRouter) [06:01].
- "Tool search solved the MCP context problem" — only the definition half; tool results still pile up (Code Mode's
  target). Consistent with the ontology's deprecation of prune-MCP-for-tokens.

## Notable quotes (<=15 words each, at most 2)
- "it was much better for long read tasks, but ... didn't perform as well for write tasks" [02:36] (paraphrase-trimmed)
- "If you built your own CLIs then you already have code mode" [03:46]
