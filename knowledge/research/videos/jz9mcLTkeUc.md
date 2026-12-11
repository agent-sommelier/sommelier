# STOP Wasting Claude Usage: Master Harness Engineering in 14 Mins — Parker Prompts (2026-11-17, 14:14, 36,927 views) — https://www.youtube.com/watch?v=jz9mcLTkeUc
Trust: influencer (educator, Skool community seller); signal quality 3/5 — mostly a clean, correct walkthrough of
known Claude Code basics (CLAUDE.md, skills, hooks, /clear, /compact, model/effort), demoed live in Claude Desktop
(Opus 5.5 Medium) on a toy "Orbit Gadgets" store. Value-add: cites two external studies on screen (LangChain harness
result, ETH Zurich AGENTS.md paper), a Claude Code docs section on CLAUDE.md size limits, the `/btw` side chat, and
three third-party token savers with repos shown (Ponytail, RTK, Graphify). Free "Harness Engineering Playbook" PDF
(parker-prompts.com/engineeringplaybook) and Skool pitch skipped. "Harness" = everything around the model that is
re-sent every turn: instruction file, skills list, tools, chat history [00:26-01:25].

## Items
- [NEW] measurable — LangChain: harness-only changes moved their coding agent from top 30 to top 5 on Terminal Bench 2.0
  What: same model, only harness changed (self-verification and tracing helped most): 52.8% -> 66.5%. Source on screen:
  LangChain blog "Improving Deep Agents with harness engineering", Vivek Trivedy, Feb 17 2026. Evidence: [01:42-01:58],
  sheet_001 frame 9, sheet_002 frame 1  Confidence: high (blog on screen; numbers from speech)
  Proposed: add as evidence to strat-anthropic-long-running-harness or a new src entry; id=src-langchain-harness-
  engineering, tags a:ai-engineering / o:claude-code / t:verification t:context-management, keywords_ko [harness engineering,
  harness, Terminal-Bench, agent performance, self-verification], summary "LangChain: changing only the harness (self-verify, traces) took
  their agent 52.8%->66.5% on Terminal Bench 2.0 - harness matters as much as model."
- [NEW] measurable/anti-pattern — ETH Zurich study: LLM-generated context files raise cost >20% and do not help
  What: arXiv 2602.11988 "Evaluating AGENTS.md: Are Repository-Level Context Files Helpful for Coding Agents?"
  (Gloaguen, Mündler-Sasahara, Müller, Raychev, Vechev; v3 29 Sep 2026). Abstract on screen: context files "do not
  generally improve task success rates, while increasing inference cost by over 20%"; holds for LLM-generated and
  developer-committed files; unnecessary requirements make tasks harder; repository overviews not helpful; recommend
  only non-standard tooling/specifics. Creator's takeaway: don't let AI write your CLAUDE.md; write it by hand, short.
  Evidence: [03:40-03:53], sheet_003 frame 5  Confidence: high (paper on screen)
  Proposed: UPDATE strat-lean-claude-md-agents-import — add this paper as evidence + rule "don't auto-generate
  CLAUDE.md (e.g. raw /init output) - hand-write only what Claude can't infer"; note tension with feat-memory-claude-md
  `/init`.
- [UPDATE feat-memory-claude-md] feature — Docs: CLAUDE.md size warnings, per-file limits, /doctor trims
  What (Claude Code docs "My CLAUDE.md is too large", on screen): files over 200 lines consume more context and may
  reduce adherence; Claude Code skips files over 4 MiB; warning at startup and in `/status` when an instruction file is
  over the recommended length, and when files within it add up past a combined limit at session start (each CLAUDE.md,
  rules file and @path import counts separately); `@path` imports organise but don't reduce context; the `/doctor`
  checkup proposes trims (cuts what Claude can derive from the codebase: directory layouts, dependency lists,
  architecture overviews; keeps pitfalls, rationale, conventions differing from tool defaults); subdirectory CLAUDE.md
  and path-scoped rules files over a per-file size limit are truncated - Claude gets only the start plus a note to Read
  the rest. Docs sidebar also has a "Prompt caching" page under Core concepts. Evidence: [03:09-03:16], f_00021
  Confidence: high  Add these specifics (startup/status warnings, 4 MiB skip, per-file truncation, /doctor trims).
- [KNOWN strat-lean-claude-md-agents-import] strategy — Hand-written ~30-line CLAUDE.md template
  What: sections `# Project` one-liner, `## Commands` (run/build), `## Check your work` (run build after every change),
  `## Design` (accent colour, mobile first, system fonts, CSS vars, inline SVG images), `## Conventions` (all products in
  src/data/products.js, ask before adding packages, smallest change, don't touch unrelated files), `## Replies` (2-3 line
  summary), `## Corrected twice` (append anything corrected twice). Don't repeat CLAUDE.md content in prompts.
  Evidence: [04:09-04:56], sheet_003 frame 9  Confidence: high. Optional: add the "Corrected twice" section idea.
- [KNOWN strat-anthropic-prompting-current-models] anti-pattern — ALL CAPS / IMPORTANT emphasis makes current models
  overdo things; plain sentences suffice. Evidence: [03:21-03:36]  Confidence: high
- [KNOWN feat-skills] feature — Move occasional checklists into a skill (only loads when used); can be hidden from
  Claude until you invoke it (`disable-model-invocation`); his add-product skill = 86 lines kept out of every turn;
  Desktop: Settings > Customize > Add > Upload Skill. Evidence: [05:36-06:50], sheet_005 frame 2 (skills docs)
- [KNOWN feat-mcp-connectors] feature — Per project, switch off connectors the project doesn't use (Gmail, Calendar,
  Slack). Evidence: [07:11-07:27], sheet_005 frames 7-8. (Note: context panel shows MCP tools mostly deferred - 204.9k
  deferred vs 18.3k loaded, f_00053 - so savings are smaller than implied; ties to strat-deprecated-prune-mcp-for-tokens.)
- [KNOWN strat-stop-hook-quality-gate] strategy — Stop hook runs `npm run build`; silent on pass, returns only error
  lines on fail so Claude must fix before stopping; then delete the "check your work" line from CLAUDE.md. Prompt used:
  "Add a Stop hook to this project's .claude/settings.json that runs npm run build whenever you try to finish. If the
  build passes, it should say nothing. If it fails, send back only the error lines..." Docs on screen: "Enforce the rules
  that can't have exceptions - if something has to happen every time, make it a hook, a deny rule, or a managed
  setting." Demo: broken import caught. Evidence: [07:32-09:00], extra t_520, sheet_006 frames 5-6  Confidence: high
  Optional add: the exact prompt + "only error lines" (token-cheap hook output).
- [KNOWN feat-hooks] feature — More hook ideas: SessionStart hook injecting a list of latest changes; post-edit formatter;
  block deleting files / touching .env. Evidence: [09:00-09:23]
- [KNOWN feat-context-compaction] feature — `/clear` per new task (CLAUDE.md, skills, hooks stay loaded; "costs
  nothing"), `/compact <what to keep>` at a stopping point (demo: "compact keep cart and product data", "saved 76.4k
  tokens"). Context panel: Messages 119.9k of 178.5k/1M used. Evidence: [09:37-11:17], f_00053, sheet_008 frame 1
- [NEW] feature — `/btw` side question that doesn't enter the main conversation
  What: while Claude works, `/btw <question>` opens a side-chat tab that answers from the conversation so far without
  interrupting the main task; the Q&A is not appended to the main chat, so it isn't re-sent every turn. Demo: "how many
  products are there on the website?" answered in a side tab. Evidence: [10:20-10:46], extra t_640  Confidence: high
  (shown working in Desktop) Proposed entry: id=feat-btw-side-question, tags a:meta a:coding / o:claude-code /
  t:context-management, keywords_ko [side question, tangent question, btw, mid-task question, context saving], summary "/btw <question>
  asks a side question answered from current context without interrupting or adding to the main conversation."
  (Verify CLI availability/version in changelog.)
- [KNOWN feat-effort-levels / model entries] model guidance — Fable for hardest/longest tasks (may bill to extra usage
  credits on subscriptions), Opus complex reasoning, Sonnet everyday coding, Haiku quick tasks; "start on Sonnet, switch
  up to Opus when tricky, Fable only for big jobs"; effort low for renames, medium for everyday, raise for hard bugs
  (thinking can be tens of thousands of tokens per request). Docs on screen "Work with Fable": no Fable model is the
  account default; `/model fable` or `claude --model fable` (Fable 5.2); Fable 5.1 by ID. Evidence: [11:17-11:56],
  sheet_007 frame 7  Confidence: med. CONFLICT: "switch up to Opus mid-task" contradicts Anthropic cache guidance
  (0RF9ml43ups: model switches re-bill the whole context); prefer choosing the model at session start or delegating to a
  subagent.
- [NEW] plugin — Ponytail (DietrichGebert/ponytail, ponytail.dev)
  What: "Makes your AI agent think like the laziest senior dev in the room; the best code is the code you never write" -
  before writing anything Claude must ask "do I really need this?" and "does the project already have something that
  does it?" (YAGNI). Adjustable strictness levels, can be switched off per task. Claims (their tests): output tokens
  almost halved, each task ~25% cheaper. Repo on screen: MIT, ~188.2k stars, 10.5k forks, v5.3.3 (2 weeks before
  recording), plugins for Claude Code, Codex, Cursor, Devin, Grok, Kimi, Kiro, OpenCode, Qoder, Windsurf, OpenClaw.
  Evidence: [12:19-12:55], f_00068  Confidence: med (repo real/popular; savings self-reported)  Proposed entry:
  id=plugin-ponytail, tags a:coding a:meta / o:claude-code o:codebase o:usage-cost / t:plugin t:prompting t:skill,
  keywords_ko [ponytail, prevent over-implementation, YAGNI, code reduction, output token saving, minimal change], summary "YAGNI plugin: before writing
  code Claude asks 'do I need this / does it already exist?'; claims ~half output tokens, ~25% cheaper tasks; levels."
  Compare with strat-writer-reviewer-simplify-pass and built-in /simplify.
- [UPDATE strat-compress-command-output-rtk] tool — RTK (rtk-ai/rtk, www.rtk-ai.app)
  What: already covered (status watch). Adds: repo shows "CLI proxy that reduces LLM token consumption by 60-90% on
  common dev commands. Single Rust binary, zero dependencies", Apache-2.0, ~86.1k stars, v1.2.0 (2 days before
  recording), active `develop` branch; limitation restated: cleans command output only, not files Claude opens.
  Evidence: [12:55-13:17], f_00070  Confidence: high  Update popularity/version signals; consider status watch -> active.
- [NEW] tool — Graphify (Graphify-Labs/graphify, www.graphify.com)
  What: "Turn any codebase, with SQL schemas, configs, and docs into a queryable knowledge graph"; `/graphify` skill for
  Claude Code, Cursor, Codex, Gemini CLI; local deterministic AST parsing (tree-sitter), "every edge explained, no vector
  store"; MCP server (Streamable HTTP) also present. Claude looks things up in the map instead of opening file after
  file; mapping runs locally so it doesn't consume model usage; worth it on large, long-lived projects; some setup.
  Repo on screen: Apache-2.0 (relicensed from MIT), ~145.5k stars, 13.9k forks, v0.9.105, 2,948 commits.
  Evidence: [13:17-13:51], f_00074  Confidence: med (repo on screen; savings unquantified)  Proposed entry:
  id=tool-graphify, tags a:coding a:research / o:codebase o:claude-code o:usage-cost / t:skill t:mcp
  t:context-management, keywords_ko [Graphify, code map, knowledge graph, codebase map, cheaper file exploration, large project],
  summary "Local AST knowledge graph of a codebase (+SQL, configs, docs) queried via /graphify skill or MCP so Claude
  looks up structure instead of reading many files." Compare with mcp-serena (LSP symbols).

## Outdated / superseded claims
- "Write a full project rundown (folders, files, architecture) in CLAUDE.md" — Claude reads this itself; docs' /doctor
  cuts it; ETH Zurich found overviews unhelpful.
- "Let AI write CLAUDE.md" — ETH Zurich: >20% cost, no success gain (creator's framing; paper covers context files
  generally).
- "Use IMPORTANT/ALL CAPS when Claude misses a rule" — older-model habit; current models over-apply it.
- "Instruction in CLAUDE.md for must-run checks" — replace with a hook.

## Notable quotes (<=15 words each, at most 2)
- "If something has to happen every time, make it a hook, a deny rule, or a managed setting." — Claude Code docs (on screen, sheet_006)
- "Increasing inference cost by over 20%" — Gloaguen et al., arXiv 2602.11988 abstract (on screen)
