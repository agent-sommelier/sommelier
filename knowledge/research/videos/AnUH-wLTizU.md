# I deleted 90% of my harness (And It Got Better) — AI Engineer (Philipp Schmid, Google DeepMind) (2026-12-07, talk given 2026-11-11 at AI Engineer Code Summit, 15:59, 167,306 views) — https://www.youtube.com/watch?v=AnUH-wLTizU
Trust: conference talk by a Google DeepMind staff member (vendor, not Anthropic). Signal quality 4/5: his own eval
(~350 tasks: coding, terminal, office work, 4 harnesses) with tokens, cache hit and $/task tables shown on slides, plus
recorded side-by-side traces. Caveats he states himself: each task run once (score noise), all numbers on Gemini models
(Gemini 4 Argon / 4 Carbon / 3.5 Flash), not Claude. Gemini launch content in the first 1:30 (Gemini 4 Carbon,
Gemini Decisions API) is vendor promo and skipped. The transferable part is the method and the direction, not the
exact numbers.

Reading notes: transcript is Whisper; fixed from slides: "PyHarness"/"pie" = the **pi** coding agent CLI (demo header
"pi 1.5.0", command `pi --model google/gemini-3.5-flash --thinking medium "..."`) [09:14, f_00016]; "Gemini for
Carbon/Argon" = "Gemini 4 Carbon/Argon"; "DeepSVE" = "DeepSWE 1.1"; "search crap" = grep; "riptrap" = rg (ripgrep).
All 26 frames were read; slides are fully legible at 1280px, no extra grabs needed.

## Slide transcriptions (load-bearing numbers)
- [02:04 f_00004] "Two paths to the same reward" - task "Rename amount to amount_cents in charge_customer and update
  every caller." Path A, file tools, 10 turns (grep, 3x read, 4x edit, bash "ruff check && pyright && pytest", final),
  ~60k input tokens because each turn re-sends the context. Path B, bash, 2 turns: one `python3 <<'PY'` heredoc that
  edits 4 files with assert-guarded replace, then `ruff check src tests; pyright; pytest -q`; ~7k input tokens.
  "Illustrative example. Token counts are estimates."
- [03:36 f_00007] "Four rebuilds: each time the model ate another layer": Feb 2025 workflow, 4 fixed steps (code picks
  the order) -> Oct 2025 ReAct agents, 10+ tools incl. planning and todo list plus 6 MCP servers = 47k tokens of tool
  definitions ("model ate: the fixed order") -> Dec 2025 coding agent, ~10 tools (read/edit/search/run) ("model ate:
  planning, todo lists, retrieval") -> Aug 2026 1-tool agent, bash plus an image viewer, under 600 tokens at turn 0
  ("model ate: file and search tools").
- [04:21 f_00008] "A 1-tool agent: a computer instead of a toolbox". Whole tool list: `bash`; description: run a command
  in the workspace; each call a clean subshell; a command still running after 120 s moves to the background and returns
  pid + log path (inspect with tail, stop with kill); output keeps 400 head + 400 tail lines, full output saved to a
  file. Params: command, description (short summary), async_after_ms (default 120000). "Reading, searching, editing
  and testing are just commands."
- [05:06 f_00009] "Subagents, background work, memory: bash and files": long-running work = backgrounded build + `tail
  -n 20 .ga/tasks/<id>.log`; subagents = the agent CLI calling itself (`ga run "Review src/auth for race conditions" >
  notes/review.md`, backgrounded); plans/memory = `cat >> notes/plan.md` checklists.
- [05:51 f_00010] "Every dot is 100 tokens the model reads before your prompt" (system prompt + tool definitions, o200k
  tokens, from published prompts and local installs): Coding agent mid-2025, 16 tools = 12.4k; Open-source coding
  agent 2026, 8 tools = 8.5k; Vendor coding CLI 2026, prompt tuned to its own model, 5 tools = 3.0k; Minimal coding
  agent 2026, 4 tools = 1.0k; 1-tool agent (his) bash + image viewer = 574. Products not named.
- [06:36 f_00011] "Same model, same task: 47 model calls or 18": DeepSWE 1.1 task (aiomonitor snapshots), Gemini 4
  Carbon medium thinking, both runs pass: 8 structured tools (read, edit, grep, todo...) 47 calls 4.2M tokens vs bash
  only 1 tool 18 calls 1.7M tokens. Structured run: reads parallel at the start, then one edit per turn.
- [07:15 f_00012] "Scores land within 6 points. Tokens differ by 39%." (Gemini 4 Argon, 350+ tasks, score averaged over
  three benchmarks, baseline Bash+media):
  | Harness | Tools | Score | Tokens/task | vs base | Cache hit | $/task |
  | Bash + media | bash, view_media | 72.7% | 3.82M | 1.0x | 89% | $2.33 |
  | Bash only | bash | 74.9% | 5.30M | 1.39x | 72% | $5.33 |
  | Structured tools A | 8 file tools | 69.4% | 5.19M | 1.36x | 76% | $4.68 |
  | Structured tools B | 7 file tools | 72.7% | 5.01M | 1.31x | 84% | $3.01 |
  Why bash-only is worse than bash+media: `cat screenshot.png` floods context with binary and the model can't see it.
- [11:12 f_00019] "How bash pays off with 4 Carbon": per-task model calls/tokens default tools -> bash only. 3.5 Flash
  gains 0.95-1.7x (about 1x on rename/rebrand/bisect, up to 1.7x on data tasks); 4 Carbon gains 1.4-3.0x (rename a
  parameter 65.3k -> 21.5k = 3.0x; incident report 333k -> 164k = 2.0x). Commands per bash call: Carbon 2.2-3.7 vs
  Flash 1.3-1.8.
- [11:57 f_00020 / 12:42 f_00021] Default tools: 15 tool calls in 5 model calls (one edit per file). Bash: one model call
  edits all four files with a Python heredoc, shows the diff and runs ruff/pyright/pytest. Flash bash-only: 21 bash calls,
  31 commands (1.5/call), 112.7k tokens; Carbon bash-only: 6 bash calls, 13 commands (2.2/call), 28.9k tokens; Carbon
  used `rg -n` + `head` instead of reading whole files.
- [13:08 f_00023] "Models will keep eating the harness. 2027 is about tokens per solved task": -34% tokens/task from a
  better model (same bash-only harness, Argon -> Carbon); +39% tokens/task from the harness alone (same model, heaviest
  vs leanest harness).
- [13:58 f_00024] "What comes after bash? One tool that runs code": 1-tool harnesses evolve (bash for files and
  processes, exec(code) for everything else); MCP comes back, typed (input and output schemas so code can chain
  results); security at the proxy (keys and policy stay on the host, never in the sandbox). Code sample: typed MCP
  tools (`tools.linear.list_projects`, `list_issues`, `archive_issue`) run in a sandbox with Promise.all; "only this line
  enters the context": `text(\`Archived ${stale.length} issues\`)`.
- [15:23 f_00025] Closing: "Build to delete your code before the model does." 1) Give the model a computer, not a
  toolbox: bash and a file system. 2) When a new model ships, rebuild, delete a layer, and run your evals. 3) Measure
  tokens per solved task, not only accuracy. Links: philschmid.de/superhuman-bash, philschmid.de/code-mode.

## Items
- [NEW] strategy — Re-subtract the harness on every model upgrade ("build to delete")
  What: After each new model (Opus 5.5 Sep 2026, Fable 5.2 Nov 2026...), remove one layer of scaffolding (CLAUDE.md
  rules that compensate for old weaknesses, "always make a todo list" instructions, extra skills/MCP servers, custom
  slash commands that wrap things the model now does unprompted) and re-run a small eval set; keep only what measurably
  helps. Transfer to Claude Code: audit global + project CLAUDE.md, enabled MCP servers/plugins and skills after each
  model release; deterministic hooks and test commands (the verifier) stay. Anthropic's own `/claude-api harness-audit`
  is the official tool for API harnesses.
  Evidence: [02:52-05:42], [15:00] f_00007, f_00025. Confidence: high (as advice); numbers are Gemini-only.
  Proposed entry: id=strat-harness-subtraction-per-model, tags a:meta a:ai-engineering o:claude-code o:claude-api
  t:context-management t:memory t:model-selection, keywords_ko [harness cleanup, harness shrink, model upgrade, instruction cleanup,
  CLAUDE.md cleanup, fewer tools, subtracting], summary "When a new model ships, delete one harness layer (rules, tools,
  skills) and re-run evals; models absorb planning/todo/file tools, so extra scaffolding costs tokens."

- [UPDATE strat-lean-claude-md-agents-import] strategy — Turn-0 context budget numbers + re-audit trigger
  What: Add measured evidence: system prompt + tool definitions read before your prompt ranged 12.4k (mid-2025 agent,
  16 tools) -> 3.0k (vendor CLI, 5 tools) -> 1.0k (minimal, 4 tools) -> 574 tokens (bash + image viewer); the
  leanest harness had the highest cache hit (89%) and lowest $/task. Add "re-prune after each model release" as a
  trigger in Hygiene. Every always-loaded line (CLAUDE.md, @imports, SessionStart injections, always-on skills
  descriptions) is in this budget; move procedures to skills that load on demand.
  Evidence: [05:51] f_00010, [07:15] f_00012. Confidence: med (measured on other harnesses, o200k tokenizer).
  Proposed entry: (update only) add bullet "Evidence (Schmid, AIE Nov 2026): 12.4k -> 574 turn-0 tokens; re-prune on
  every model release."

- [NEW] strategy — Measure tokens (and $) per solved task, not just pass rate
  What: Harnesses scored within 6 points but differed 39% in tokens/task and 2.3x in $/task ($2.33 vs $5.33); the
  difference is invisible if you only look at accuracy. Track: model calls, tool calls, tokens/task, cache hit rate,
  $/task. Claude Code transfer: when comparing setups (skills vs MCP, subagents vs not, CLAUDE.md variants, Code Mode
  on/off) record `/cost`/`/context`, ccusage per session or OTel `tool_decision`/token metrics alongside pass/fail; run
  each task more than once (he ran once and flags noise).
  Evidence: [07:15-09:07] f_00012-f_00014, [13:10] f_00023. Confidence: high (method), med (numbers).
  Proposed entry: id=strat-measure-tokens-per-solved-task, tags a:ai-engineering a:testing a:meta o:usage-cost
  o:claude-code t:verification t:context-management, keywords_ko [token efficiency, tokens per task, cost measurement, harness evaluation, cache hit,
  eval, evaluation], summary "Evaluate harness/setup changes by tokens, cache hit and $ per solved task, not only accuracy:
  same-score harnesses differed 39% in tokens and 2.3x in cost."

- [NEW] strategy — Batch mechanical multi-file edits into one script call (and search before reading)
  What: Strong models given bash write one Python heredoc / sed script that edits all call sites, then runs
  `lint && typecheck && test` in the same call: 2 turns / ~7k input tokens vs 10 turns / ~60k with per-file
  read+edit; Carbon chained 2.2-3.7 commands per call and used `rg -n`/`head` instead of reading whole files. Claude
  Code transfer: for renames/rebrands/mass replacements ask for a single scripted edit with assertions + one combined
  check command; or use Code Mode (below). Caveat for Claude Code: edits made via Bash are NOT tracked by checkpoints
  /rewind (feat-checkpointing-rewind) - commit first or use git as the undo; weaker/cheaper models (Flash, likely Haiku
  -class) gain little (0.95-1.7x).
  Evidence: [02:04] f_00004, [10:44-13:08] f_00018-f_00021. Confidence: med.
  Proposed entry: id=strat-scripted-batch-edits, tags a:coding o:codebase
  t:context-management t:prompting, keywords_ko [bulk edit, mass edit, script editing, renaming, token saving, rename],
  summary "For repetitive multi-file edits have Claude write one assert-guarded script + one combined lint/test command
  instead of per-file edits: ~3x fewer tokens on strong models; commit first (no rewind)."

- [NEW] feature — Claude Code Code Mode (experimental) = the Claude-side version of his "one tool that runs code"
  What: Verified in docs (code.claude.com/docs/en/code-mode.md, 2026-12-11): Claude writes JavaScript (REPL tool) that
  makes several tool calls in one step (parallel `$\`rg ...\``, `edit()`, MCP tools), returning only what it needs to
  read. Enable `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1` (shell or user settings env; ignored in project settings),
  confirm once; v2.1.323+ (cloud providers v2.1.331+); models Opus 5.5/Sonnet 5.5/Haiku 5.5/Fable 5.2; terminal only
  (not VS Code/Desktop/cloud); native build; Windows needs Git for Windows. Subagents: add `REPL` to `tools`. Limits:
  resume only with Code Mode on; auto-mode classifier reviews the code not each call; 10-min foreground cap (2 h in
  background, auto/bypass modes); no Remote Control, Claude in Chrome, computer use, Desktop move or background
  /fork. Control: deny/ask rules and PreToolUse hooks still apply per tool name; `ask: ["REPL"]` to approve each code
  block; PostToolUse hook on `REPL` can redact output; cover `Grep|Glob` in hooks since code can search without Bash.
  Ctrl+O shows the code. Use for repeated edits across many files, filtered searches, parallel independent commands.
  Evidence: video [13:58] f_00024 (concept); docs page (facts). Confidence: high (docs).
  Proposed entry: id=feat-code-mode, tags a:coding a:meta o:claude-code t:context-management t:mcp t:hooks
  t:permissions, keywords_ko [code mode, code execution, bundling tool calls, REPL, batch tool calls, token saving], summary "Experimental
  CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1: Claude writes JS that chains many tool/MCP calls in one step and returns only the
  needed output; v2.1.323+, terminal only."

- [UPDATE strat-anthropic-agent-and-tool-design] strategy — Fewer, more general tools; image viewer is the one extra
  What: Adds third-party measurement to rule 3 ("few high-impact tools, merge chained operations"): bash + view_media
  beat 7-8 structured file tools on cost at equal score; bash alone lost on images (binary to context). Also: MCP
  output schemas let code chain typed results; put credentials/policy in a host-side proxy, not in the sandbox.
  For Agent SDK builders: start with Bash + file system + image view, add tools only when evals show a gap.
  Evidence: [07:15] f_00012, [13:58] f_00024. Confidence: med.
  Proposed entry: (update) add "Evidence: Schmid AIE 2026-11 - 1-tool bash+media harness 2.3x cheaper at equal score;
  typed MCP output schemas + code execution; secrets at proxy."

- [KNOWN feat-headless-agent-sdk / feat-subagents] strategy — Agent CLI invoking itself for subagents; background
  commands with log files; plans/memory as markdown files
  What: His 1-tool agent gets subagents via `<cli> run "..." > notes/review.md` and memory via notes/plan.md. Claude
  Code already has `claude -p`, Bash `run_in_background` + `/tasks`, and file-based plans (skill-planning-with-files).
  Nothing to add except the framing that these need no dedicated tools.
  Evidence: [05:06] f_00009. Confidence: high.

- [KNOWN strat-cli-skills-vs-mcp-choice] strategy — Tool-definition token tax
  What: 47k tokens of tool definitions for a 10-tool + 6-MCP harness (Oct 2025). Claude Code's deferred tool search
  already addresses this; the entry is consistent. Optional note: tool *count* also changes behaviour (more turns, one
  edit per turn), not only upfront tokens.
  Evidence: [03:36] f_00007, [06:36] f_00011. Confidence: med.

- [NEW] tool — pi coding agent (minimal multi-provider coding-agent CLI)
  What: The harness used for all demos: `pi` v1.5.0, `pi --model google/gemini-3.5-flash --thinking medium "<task>"`;
  "makes it super simple to define what tools you want to use" (tool set switchable: default tools vs bash only).
  Identity not shown beyond the name; most likely Mario Zechner's pi (pi-mono) minimal coding agent - verify before
  adding. Relevance: low for Claude users (alternative harness), useful only for harness experiments across models.
  Evidence: [09:14] f_00016. Confidence: low (identity), high (name/version on screen).
  Proposed entry: id=tool-pi-coding-agent (status watch), tags a:ai-engineering a:coding o:codebase t:cli,
  keywords_ko [Pi, minimal agent, harness experiments, coding agent], summary "Minimal open coding-agent CLI with switchable
  tool sets and many model providers; used for harness ablations (bash-only vs default tools)."

- [NEW] anti-pattern — Judging a harness/setup by accuracy alone; tool-per-action harnesses with one edit per turn
  What: 2025-style harness (10-20 tools, dedicated planning/todo tools, long do/don't rules in the system prompt)
  works but costs ~1.3-2.3x tokens/$ for the same score; "if your harness is more complex to use, the model will work
  around it ... but needs more turns and more tokens". Fold into strat-harness-subtraction-per-model.
  Evidence: [02:52-03:30], [13:45-13:58]. Confidence: med.
  Proposed entry: (merge into strat-harness-subtraction-per-model; optionally strat-deprecated-heavy-tool-harness).

- [NEW, low priority] model-guidance — Harness simplification pays off only on strong models
  What: Bash-only cut tokens 1.4-3.0x on the strong model but ~1x on the small fast model (fewer commands chained per
  call). Implication for Claude: lean/Code-Mode style setups matter most on Opus 5.5/Fable 5.2 main sessions; for
  Haiku-class subagents doing simple steps, extra structure costs little and may not save anything. Inference from
  Gemini data; untested on Claude.
  Evidence: [11:12] f_00019, [12:19-13:08] f_00020-21. Confidence: low.
  Proposed entry: add as a note to strat-harness-subtraction-per-model rather than a separate entry.

## Outdated / superseded claims
- 2025 coding-agent harness design (10-20 tools, dedicated planning/todo tools, many system-prompt rules, ~12k turn-0
  tokens) is presented as superseded by 1-tool (bash + image view) harnesses for frontier models [03:08-04:21].
- Bash-only is itself presented as transitional: next step is "one tool that runs code" with typed MCP (Code Mode)
  [13:58-14:56]; Claude Code already ships this experimentally (feat-code-mode above).
- He predicts "MCP will come back" (typed, with output schemas) - consistent with the ontology's existing
  deprecation of "prune MCP for tokens" (strat-deprecated-prune-mcp-for-tokens).

## Notable quotes (<=15 words each, at most 2)
- "Give your model a computer, not a toolbox." [15:03]
- "Models will keep eating the harness. 2027 is about tokens per solved task." [13:08, slide]
