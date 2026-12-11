# 15 Life-Changing Claude Tips For Developers (That Will Change How You Code) — ByteGrad (2026-11-22, 22:33, 17,134 views) — https://www.youtube.com/watch?v=WH-CuZEQa_A
Trust: practitioner (web-dev course author; every tip demoed live on a small "Bookmark Box" app; sponsor Fish Audio
[09:49]-[12:26]). Signal quality 4/5: concrete, reproducible demos with readable SKILL.md / settings / CLI flags on
screen (Claude Code 2.1.308-2.1.323, Opus 5.5 Medium in Desktop). Most features are known; the value is in exact
recipes (hermetic `claude -p`, Storybook MCP, show-me skill, Desktop Code-tab affordances).

## Items
- [NEW] feature — Claude Desktop Code tab affordances (roundup)
  What: Built-in browser pane previews the app (can be minimized to a draggable corner preview); pin any answer as a
  chapter (horizontal bars for jumping in long chats); session rail > Changes opens a diff viewer where you click a
  line and leave an inline comment that becomes part of your next prompt; Cmd+; opens a side chat that sees the
  conversation without cluttering it; header buttons: keep computer awake while you step away, built-in iOS Simulator
  (uses the Xcode-installed simulator); environment menu (This computer / repo / branch, "Save as environment", Remote
  Control toggle, Context %, Connectors, Commit changes); "Import N Claude Code CLI sessions" on the start screen.
  Evidence: [00:23]-[02:10], sheet_001 (f_00002-f_00009), f_00011.  Confidence: high (demoed)
  Proposed entry: id=feat-claude-desktop-code-tab, tags a:coding a:frontend a:mobile o:claude-code o:desktop-app t:verification t:context-management,
  keywords_ko [Claude Desktop, Code tab, desktop app, pinned chapters, side chat, diff comments, iOS simulator, keep awake, preview], summary "Desktop Code tab:
  preview pane, pinned chapters, inline diff comments into the prompt, Cmd+; side chat, keep-awake, iOS Simulator, saved environments."
  (Relation: feat-btw-side-chat covers /btw in CLI; feat-browser-chrome covers the preview pane; this entry would hold the rest.)

- [KNOWN strat-slash-command-precomputed-context] strategy — `!`command`` injects live output into a skill (Lydia Hallie tip)
  What: Demo `.claude/skills/release-prep/SKILL.md`: frontmatter `disable-model-invocation: true`,
  `allowed-tools: Read, Bash(git:*), Bash(npm test:*)`; body "Current code changes: !`git diff -- src`", "Current API
  test results: !`npm test`", then "write a release note in at most two sentences, the checks that actually ran and one
  useful review step; under 100 words". Reusable checklist + fresh data each run.
  Evidence: [02:10]-[03:50], f_00012.  Confidence: high

- [KNOWN strat-headless-cron-pipelines] strategy — @claude in GitHub issues via /install-github-app
  What: Run `/install-github-app` in Claude Code (repo admin; direct Anthropic API path - Bedrock/Vertex/Foundry see
  docs), pick repos; tag @claude in an issue with repro + expected behavior; it runs in GitHub Actions (~48 s here),
  pushes a `claude/issue-N-...` branch and offers a PR. Repo: anthropics/claude-code-action (solutions: PR review,
  path-specific reviews, triage/labeling, doc sync, security reviews, scheduled maintenance).
  Evidence: [03:52]-[05:30], f_00014, f_00015, f_00016.  Confidence: high

- [KNOWN feat-skills] feature — `context: fork` + `agent: Explore` research skill keeps file reads out of the main chat
  What: Docs example `deep-research` skill (frontmatter `context: fork`, `agent: Explore`, body "Research $ARGUMENTS
  thoroughly: Glob/Grep, read, summarize with file references"); the subagent's reads stay in its own context, only the
  summary returns.
  Evidence: [05:31]-[06:56], f_00017, f_00018.  Confidence: high

- [NEW] mcp — Storybook MCP (component reuse)
  What: Storybook's MCP lets Claude look up your existing components, their docs and stories in each state before
  building UI, so it imports the existing `BookmarkForm` (incl. its "Failed Save" story and error message) instead of
  writing a new form. Tools seen: `storybook: get storybook story instructions`, `docs list`, `docs show <component-id>`.
  Source: https://storybook.js.org/blog/storybook-mcp-for-react/ (React). Install line not shown.
  Evidence: [06:57]-[08:24], f_00020, f_00021 (tool calls), f_00022.  Confidence: high (demoed)
  Proposed entry: id=mcp-storybook, tags a:frontend a:design o:react o:design-system o:claude-code t:mcp,
  keywords_ko [Storybook, component reuse, design system, component library, UI components, React], summary "Storybook's MCP lets Claude list and read your
  components' docs and stories (all states) so new screens reuse the design system instead of re-creating components."

- [UPDATE feat-headless-agent-sdk] feature — hermetic, schema-validated `claude -p` call from a script
  What: Exact flags on screen: `claude -p --model sonnet --safe-mode --setting-sources '' --strict-mcp-config
  --tools '' --no-session-persistence --output-format json --json-schema <schema>`; prompt via stdin; script checks
  `is_error` and reads `structured_output` from the JSON envelope (example: classify build-log failures into
  {project, category enum[typecheck|dependency|test], summary}, passing lines excluded). This combination ignores
  user/project settings, MCP, hooks/mods (--safe-mode) and tools, and leaves no session file - a cheap, reproducible
  "LLM as a function" call. Entry already lists --json-schema; add the hermetic flag set and `structured_output` field.
  Evidence: [08:28]-[09:47], f_00025 (docs "Get structured output"), f_00026 (script), f_00027 (JSON result).  Confidence: high

- [SKIP] tool — Fish Audio TTS (sponsor): Claude writes a <50-word narration with a "[warm, calm and clear]" delivery
  tag, a script posts it to Fish Audio's text-to-speech endpoint (model "Drama 3", claimed open weight) -> MP3 for
  product walkthroughs. Sponsor read; only noting the pattern (Claude drafts narration, TTS API voices it).
  Evidence: [09:49]-[12:26].

- [KNOWN strat-interview-driven-spec] strategy — "Before implementation, interview me using AskUserQuestion. Ask exactly
  three multiple-choice questions... then save a concise spec with acceptance checks to BOOKMARK_NOTE_LIVE_SPEC.md, at
  most 30 lines... leave implementation for a fresh session." Credited to Thariq (Shihipar) "formerly Claude Code at
  Anthropic" (creator's wording - status uncertain). Desktop then offers a card to start implementation in a fresh session.
  Evidence: [12:26]-[13:34], f_00032, f_00033.  Confidence: high

- [KNOWN feat-advisor-tool] feature — `claude --model sonnet --advisor opus ...`; prompt "Consult your advisor before
  reviewing this proposal... give a verdict and one regression test in under 100 words"; transcript shows "Advising
  using Opus 5.5 - Advisor has reviewed the conversation and will apply the feedback". Uses extra tokens; reserve for
  decisions where the check is worth it.
  Evidence: [13:34]-[14:31], f_00034, f_00035.  Confidence: high

- [KNOWN strat-verification-feedback-loop-browser] strategy — give Claude a real user journey incl. the failure path
  What: Prompt drives the built-in browser: add a bookmark, the first save is forced to return 503 (`?api=fail-once`),
  screenshot, report whether error shows and fields stay, wait for "retry", then verify 201 + form cleared. "Include
  what should happen when something goes wrong - that's where the interesting bugs live."
  Evidence: [14:31]-[15:40], f_00037, f_00038, f_00040.  Confidence: high

- [NEW] skill — show-me (visual code explanations)
  What: Skill `show-me` ("Help the user understand the current topic visually with concise diagrams, code-shape
  sketches, and focused HTML artifacts"; `disable-model-invocation: true`): pseudocode for logic, call trees for
  runtime control flow, file trees, before/after comparisons instead of paragraphs. Invoked as `/show-me <question>`;
  demo produced a call tree from form click -> api.js -> server 503/201 -> state resets, and a diff-annotated tree for a
  proposed duplicate-URL check. Repo: github.com/humanlayer/skills (plugins/show-me); video says "inspired by Matt
  Pocock" - attribution uncertain.
  Evidence: [15:43]-[17:34], f_00041 (SKILL.md), f_00042, f_00043.  Confidence: high (skill text on screen)
  Proposed entry: id=skill-humanlayer-show-me, tags a:learning a:coding a:documentation o:codebase t:visualization t:skills,
  keywords_ko [code explanation, visual explanation, call tree, diagram, code understanding, show me], summary "Slash skill that explains the current code topic visually -
  pseudocode, call trees, file trees, before/after sketches or a small HTML artifact - instead of long prose."
  (Alternative already in ontology: skill-visual-explainer = heavier HTML pages/decks.)

- [KNOWN feat-checkpointing-rewind] feature — /rewind menu: restore code and conversation / conversation / code /
  summarize from / up to here; "Restore code" keeps the discussion of the failed experiment. Restored files lose later
  edits; Bash changes are not tracked. Evidence: [17:36]-[18:20], f_00046.  Confidence: high

- [KNOWN strat-stop-hook-quality-gate] strategy — Stop hook running `tsc`; exit 2 blocks finishing and feeds compiler
  errors back; demo: Claude introduces a type error, hook blocks, Claude fixes it. Choose a fast, reliable check.
  Evidence: [18:23]-[19:46], f_00049, f_00050.  Confidence: high

- [KNOWN feat-context-compaction] feature — /context breakdown (Desktop: Messages, System tools, MCP tools, System
  prompt, Skills, MCP server instructions, Memory files, Autocompact buffer 33k, Free space; deferred MCP/system tools
  listed separately) and `/compact <what to preserve>` (90.2k -> 79k). Heavy "MCP tools" = too many servers.
  Evidence: [19:49]-[21:14], f_00051, f_00052.  Confidence: high

- [UPDATE feat-skills] feature — bundled `/batch` for parallel multi-part changes
  What: `/batch plan migration of src/ from JavaScript to TypeScript` researches the repo and proposes work units that
  run in parallel, one worktree each, non-overlapping file sets (HTTP client, BookmarkCard, BookmarkForm + story...),
  each runs its own checks and reports; plan card offers Reject / Revise / Accept / "Accept and use auto mode". Entry only
  lists /batch by name; add what it does and when (independent parts of a codebase), vs feat-dynamic-workflows for
  larger fan-out.
  Evidence: [21:14]-[22:14], f_00053, f_00054.  Confidence: high

- [KNOWN feat-context-compaction] feature (minor) — session "recap" line after a turn ("recap: Goal: ... Next action:
  ...; disable recaps in /config"), seen in CLI 2.1.323. Evidence: sheet_006 f_00046/f_00048.

## Outdated / superseded claims
- None explicit. Implicitly: copying build logs into chat by hand -> `claude -p` with a JSON schema.

## Notable quotes
- "Eventually you are the reminder system." [18:25] (on repeatedly asking Claude to run the type checker)
