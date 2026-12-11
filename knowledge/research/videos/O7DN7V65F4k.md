# I Wasted 1000+ Hours using Claude Code Wrong. Here's What I'd Do Instead — Maddy Zhang (2026-12-06, 11:45, 41,428 views) — https://www.youtube.com/watch?v=O7DN7V65F4k
Trust: practitioner (senior SWE, ex-Google) in a paid partnership with Anthropic ("Thank you to Anthropic for partnering
with me"; Max-plan referral link). Signal quality 3/5: tightly aligned with Anthropic's Nov 2026 guidance (Lydia Hallie talk
vlfCjWuv4es + code.claude.com best-practices page shown on screen), so mostly KNOWN, but it adds a few concrete artefacts:
a working PostToolUse/TaskCompleted hook config, a Boris Cherny quote on plan mode, the auto-mode denial fallback
thresholds, `/voice`, and a scheduled-task PR-review prompt. Sponsored framing -> no critical comparison with alternatives.
Transcript is Whisper: "Cloud Code" = Claude Code, "Quad" = Claude, "dips" = diffs, "Anthropix" = Anthropic.

## Items
- [UPDATE feat-permission-modes / strat-anthropic-claude-code-best-practices] anti-pattern — "Plan mode is no longer useful" (Boris Cherny, Sep 2026)
  What: On-screen post quoting Boris Cherny (HN, 26 Sep 2026): plan mode was always just a prompt reminder appended to each
  user message ("you're in plan mode, please don't code yet"); it never changed the toolset because that would break the
  prompt cache. With early Fable he stopped using it ("the model just got it"; planning became interactive and iterative);
  "With Opus 5.5, I feel Opus has gotten to that point too." Same post: for complex diffs he asks Claude for an artifact
  (diagrams, interactive demos) explaining the change and attaches it to the PR so others and future Claudes have context.
  Maddy's rule: skip plan mode when you know WHAT you want and only HOW is open; still plan first (brainstorm, explore,
  propose) when you don't yet know what you want. Ontology still says "Plan mode for unfamiliar or multi-file changes";
  add the mechanism fact (plan mode = per-message reminder, same tools) and the Sep 2026 "no longer needed" position.
  Evidence: [04:45-05:11] f_00041 (post text, "news.ycombinator.com/item?id=498400..." truncated)  Confidence: med-high
  (quote is a screenshot of a third-party X post relaying an HN comment; wording consistent with Boris's style)
  Proposed entry: (update) feat-permission-modes Notes: "plan mode = system reminder, not a tool restriction; Boris (Sep
  2026): not needed with Fable/Opus 5.5 when the goal is clear"; keywords_ko add plan mode unnecessary, planning mode

- [UPDATE strat-spec-prompt-priorities-done-condition] strategy — One big brief instead of tiny steps: goal / constraints / definition of done / context Claude can't see
  What: Old advice "break work into small easy-to-review steps" is outdated for Opus 5.5/Fable; give everything up front.
  Example: "Add per-user rate limiting to the public API. Use the existing cache client in lib/cache. Don't touch the auth
  middleware and keep the response shape of every endpoint the same. Done means a new test proves a user gets a 429 after
  100 requests in a minute, the full suite passes and the type check is clean. Context: we previously tried a global limit
  last quarter and it throttled our own internal jobs, so this has to be scoped per user."
  Adds the 4th element "context Claude can't infer: why, decisions made, what failed before" + a good worked example.
  Evidence: [03:24-04:45] f_00037-f_00039  Confidence: high
  Proposed entry: (update) add the 4-part brief and example; keywords_ko add brief, one-shot instruction, work order

- [UPDATE feat-permission-modes] feature — Auto mode fallback thresholds and Claude-apps rollout
  What: If the classifier blocks 3 actions in a row or 20 in one session, Claude Code falls back to asking you. Checkpoints
  still taken before every change -> `/rewind` without touching git. Anthropic article "Auto mode is now the default in
  Claude Code for Pro, Max, Ultra, and Team plans" (Aug 7 2026) carries an "Update, October 22, 2026: Auto mode is rolling
  out next week as the default for new sessions in most Claude apps on Pro, Max, and Team plans" (i.e. beyond Claude Code).
  Ontology lacks the 3/20 fallback and the Oct 22 expansion.
  Evidence: [05:17-05:59] f_00047 (article, Aug 7 2026 + Oct 22 update), f_00049 (deny rules), f_00053 (Checkpointing docs)
  Confidence: med-high (3/20 is spoken, not on a docs slide; verify in code.claude.com permission-modes doc)
  Proposed entry: (update) feat-permission-modes "auto" bullet: "falls back to prompts after 3 consecutive / 20 total denials".

- [KNOWN strat-permission-allowlist-sandbox-yolo] strategy — Deny rules run before the classifier; deny .env reads and force pushes
  What: `.claude/settings.json` `"permissions": {"deny": ["Read(./.env)", "Read(./.env.*)", "Bash(git push --force*)",
  "Bash(git push * --force*)", "Bash(git push -f*)", "Bash(git push * -f*)"]}` — the force-push patterns are a handy
  addition to the ontology's .env example (minor UPDATE if you want the snippet).
  Evidence: [05:30-05:48] f_00049 (settings.json)  Confidence: high

- [UPDATE strat-stop-hook-quality-gate] strategy — Concrete hook config: ESLint on each edit, `vitest related` on each completed task, exit 2
  What: Working `.claude/settings.json` shown:
  PostToolUse matcher `Edit|Write`: `f=$(jq -r '.tool_input.file_path // .tool_response.filePath'); case "$f" in
  *.js|*.jsx|*.ts|*.tsx|*.mjs|*.cjs) cd "$CLAUDE_PROJECT_DIR" && ./node_modules/.bin/eslint "$f" 1>&2 || exit 2;; esac`
  (timeout 60, statusMessage "Linting…").
  TaskCompleted: cd to project, skip if no vitest, collect changed+untracked JS/TS files
  (`git diff --name-only HEAD; git ls-files --others --exclude-standard`), then
  `xargs -0 ./node_modules/.bin/vitest related --run --passWithNoTests 1>&2 || exit 2` (timeout 180, "Running related tests…").
  Exit 2 sends Claude back; exit 1 only warns. Ontology has the 3-layer pattern + exit 2; this adds a copy-paste JS/TS
  implementation (only tests related to changed files, so per-task gates stay fast).
  Evidence: [06:39-07:01] f_00061 (settings.json)  Confidence: high
  Proposed entry: (update) add as "JS/TS example" block.

- [KNOWN feat-loop-goal] feature — `/goal` with a falsifiable condition and a turn cap
  What: Evaluator reads only the transcript -> vague goals end early. Example: "/goal every test in test/auth passes, the type
  check is clean, and no file outside src/auth was modified. Stop after 20 turns." Already in ontology (20-turn bound,
  transcript-only evaluator); the scope clause "no file outside src/auth modified" is a nice extra example.
  Evidence: [07:01-07:37] f_00063-f_00065  Confidence: high

- [KNOWN feat-code-review] feature — `/code-review` before every PR; `/ultrareview` (= `/code-review ultra`) for high-risk changes
  What: Docs page "Find bugs with ultrareview" on screen: cloud session, fleet of reviewer agents in a remote sandbox,
  every finding independently reproduced; billed to usage credits beyond free runs; `/ultrareview` is an alias.
  Evidence: [07:48-08:21] f_00070/f_00071 docs  Confidence: high

- [KNOWN strat-verification-feedback-loop-browser / feat-browser-chrome / feat-computer-use] strategy — Make Claude use the thing
  What: Web apps -> Desktop live preview (browser pane: screenshots, DOM inspect, click through, on by default); desktop apps ->
  computer use. Evidence: [02:23-02:41], [07:37-07:50] sheet_003 (browser pane "localhost:3000")  Confidence: high

- [NEW] feature — Voice mode (`/voice`, hold Space to talk) in Claude Code
  What: Run `/voice` once, then hold the spacebar and speak. Claim: speaking a task naturally includes the context you skip
  when typing (why, what you tried, what worries you) - exactly what the model needs. Desktop composer shows "Listening..."
  with a waveform.
  Evidence: [02:41-03:04] sheet_003 frame 7 ("Listening..." in Desktop composer)  Confidence: med (command spoken, not shown typed;
  verify on code.claude.com — no ontology entry mentions voice input)
  Proposed entry: id=feat-voice-mode, tags a:meta a:planning o:claude-code t:prompting, keywords_ko [voice mode, voice input,
  instruct by speaking, dictation, voice], summary "/voice enables push-to-talk (hold Space) in Claude Code; talking a task through adds
  the why/tried/worries context typed prompts omit."

- [KNOWN feat-worktrees / strat-parallel-sessions-worktrees] feature — Desktop app: Cmd+N new session + Worktree toggle -> isolated worktree per session (~5 agents on one repo)
  Evidence: [02:02-02:23] sheet_003 (composer "This computer / jewelry-jar / Worktree", "Opus 5.5 Medium Auto")  Confidence: high

- [KNOWN feat-remote-control] feature — Remote Control: continue local sessions from phone/browser; account and agents follow you across desktop, claude.ai/code, phone, IDE
  Evidence: [03:04-03:19] sheet_004 docs "Continue local sessions from any device with Remote Control"  Confidence: high

- [KNOWN strat-lean-claude-md-agents-import] strategy — CLAUDE.md = only what Claude can't see; skills = lazy system prompt; hooks = context at the exact moment
  What: Drop stack/folder layout; keep the unreferenced legacy service, the command that looks safe but isn't, a mistake Claude
  made twice. Old "100-200 lines" rule superseded by "only what's always true and invisible in code"; everything else -> skill or hook.
  Evidence: [08:25-09:29] f_00073-f_00081  Confidence: high (matches Anthropic talk)

- [KNOWN strat-compound-engineering-loop] strategy — On every mistake, have Claude write what went wrong + the lesson into CLAUDE.md or a dedicated skill
  Evidence: [09:29-09:46]  Confidence: high

- [KNOWN feat-doctor-prompt-audit] anti-pattern — Delete ALL-CAPS IMPORTANT/NEVER lines; "never" -> deny rule or hook, preference -> plain language
  Evidence: [09:46-10:04] f_00083  Confidence: high

- [UPDATE strat-deprecated-prune-mcp-for-tokens / feat-mcp-connectors] strategy — "More is less" tool audit day
  What: Prune MCP servers you don't use but wire in the ones you need; audit method: spend one full day without leaving Claude
  and log every time you copy-paste something in or switch tools -> those are the missing connectors. The audit-day trick is a
  new, cheap heuristic for which MCPs/connectors to add (the deprecated entry is about token cost; this is about relevance).
  Evidence: [10:04-10:23] f_00084; best-practices doc "Connect the tools Claude needs" (sheet_007 frame 3: "turning off the
  ones you don't need" is official wording)  Confidence: med
  Proposed entry: (update) feat-mcp-connectors "When to use": add "tool-audit day" heuristic; keywords_ko tool audit, connector selection

- [KNOWN feat-scheduled-tasks-cloud] feature — Scheduled tasks (formerly routines): prompt + repos + connectors on Anthropic cloud; schedule / API / GitHub-event triggers
  What: Her examples: PR-review task on PR open (reads diff, runs tests, comments) and a daily priorities briefing. On-screen
  prompt (Fable 5.1, Auto, hourly): "1. Read the PR description and full diff (`gh pr diff <number>`), plus enough surrounding
  code to understand context. Check out the PR branch (`gh pr checkout <number>`) for testing. 2. Install deps and run the
  repo's existing tests and linter. If they can't run, say why - don't guess. 3. Look for, in priority order: correctness
  bugs, security issues (injection, secrets, missing auth), behavior changes not mentioned in the description, missing or
  empty ..." Note dialog warning: "For this task, Claude will work and use connectors without pausing for approval."
  Evidence: [10:26-11:10] f_00087-f_00091  Confidence: high
  Proposed entry: (optional) add the PR-review prompt as an example in feat-scheduled-tasks-cloud.

- [KNOWN model-claude-opus-5-5] model — Opus 5.5 default on paid plans since Sep 2026; ~40% cheaper than Opus 5, >30% faster, ~Fable-tier on most work
  Evidence: [01:29-01:48] sheet_004 (Anthropic "Claude Opus 5.5 — September 22, 2026"; "Claude Fable" page: Fable 5.2 Nov 4 2026,
  Fable 5.1 Sep 1 2026)  Confidence: high

- [KNOWN src (vlfCjWuv4es)] measurable claim — Anthropic monorepo ~2,500 merges/day (May) -> 30,000+/day (Sep)
  Evidence: [01:09-01:22]  Confidence: high

## Outdated / superseded claims
- "Always use plan mode" -> plan only when the WHAT is unclear (Boris Cherny: plan mode no longer useful with Fable/Opus 5.5). [00:05, 04:45-05:11]
- "Treat your context window like it's about to run out" -> outdated (no detail given; consistent with auto-compaction). [00:05-00:09]
- "Break everything into tiny steps" -> one full brief with goal, constraints, definition of done, context. [03:28-03:46]
- "Approve every single command" -> auto mode + deny rules. [00:09, 05:11]
- "Keep CLAUDE.md lean, 100-200 lines" -> only what Claude can't see from code; rest into skills/hooks. [08:25-09:24]
- ALL-CAPS IMPORTANT/NEVER lines -> push Claude off track; use deny rules/hooks for hard rules. [09:46-10:01]
- Terminal-only use -> Desktop app (parallel worktree sessions, live preview, voice). [01:55-03:04]

## Notable quotes (<=15 words each, at most 2)
- "Plan mode was useful, and is no longer useful." — Boris Cherny (via on-screen post, 26 Sep 2026) [04:47]
- "If it should never happen, make it a deny rule or a hook." — Maddy Zhang [09:57]
