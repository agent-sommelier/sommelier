# Rethinking Claude Code Best Practices — Lydia Hallie, Anthropic — AI Engineer (2026-11-12, 17:31, 1,372,886 views) — https://www.youtube.com/watch?v=vlfCjWuv4es
Trust: official Anthropic (Claude Code team DevRel) at a conference (AI Engineer), re-recorded at home. Signal quality 5/5:
dense, concrete, exact settings keys and hook event names shown on slides, explicit "this is now outdated" guidance for the
Claude 5.5 / Fable 5.2 generation. Transcript is Whisper (misspellings fixed from slides: "dr prompt audit" =
`/doctor prompt-audit`, "automotive" = auto mode, "r.n / end file" = `.env`, "a to exit code" = exit 2).
Extra frames grabbed from the stream: scratchpad/extra/vlf/ (t233-t243 prompt-audit slide, t296-t308 autoMode settings,
t790-t800 exit-2 slide, t940-t990 orchestrator slide).

Core thesis [01:56-02:44, 16:35-16:57]: every best practice that used to need the human in the loop (steering,
approving, saying no, checking, starting sessions) has moved to "the model, the harness, or the environment".
Mapping slide: model steers; auto mode approves; deny rules + environment restrict; tests/hooks/CI check; Claude starts
sessions (orchestrator).

## Items
- [UPDATE strat-anthropic-claude-code-best-practices] strategy — "Out of the loop" model of Claude Code work (2026-11 edition)
  What: Default to Opus 5.5 + auto mode, stop mid-session steering; move each human duty to a mechanism: model (steering),
  auto mode (approving), deny rules + sandbox/cloud env (saying no), tests/hooks/CI (checking), orchestrator session
  (starting). Human only starts the first session and reviews output. Add this framing + the onboarding recipe [17:02]:
  "take one thing way bigger than you'd normally give Claude, make sure CI catches what you care about, configure the
  environment (network access, secrets, setup script), start it in the cloud, see where it gets stuck".
  Evidence: [01:56] f_00004 "Out of the loop" slide; [16:35] f_00023; [17:15] f_00024 (network access / secrets / setup script)
  Confidence: high
  Proposed entry: (update) add section "Out-of-the-loop mapping (Nov 2026 talk)"; keywords_ko add out of the loop, autonomous session, manager role

- [UPDATE strat-lean-claude-md-agents-import + strat-anthropic-claude-code-best-practices] anti-pattern — Emphatic / generic CLAUDE.md lines now hurt
  What: With Opus 5.5, lines like "Think hard and be thorough", "Keep going until it's done", "IMPORTANT: always use the
  auth helper", "We're on Node 18" are unnecessary and "can make the model go off track ... more tool calls and overall
  worse results". Keep only what Claude cannot see from the code (example kept: "src/legacy still serves our mobile apps",
  i.e. a non-referenced legacy dependency). Lydia goes further than the ontology rule 2: even "what stack you're on or
  where to look" is no longer needed (ontology still lists exact test/lint commands as must-have; not contradicted,
  but stack/structure descriptions should be dropped).
  Evidence: [03:19-03:53] f_00006 + extra/vlf/t233.jpg (CLAUDE.md with 4 struck-out lines)  Confidence: high
  Proposed entry: (update) add "stack/where-to-look lines are now noise; emphatic lines measurably worse (more tool calls)".

- [NEW] feature — `/doctor prompt-audit`
  What: Built-in command that audits your CLAUDE.md and skills against the current model and strikes what the new model
  no longer needs ("optimize your environment for a specific model"); run it after each model upgrade.
  Evidence: [03:53-04:08] extra/vlf/t238.jpg, t243.jpg (slide label "/doctor prompt-audit" over struck-out CLAUDE.md)
  Confidence: high (exact name on slide; exact flags/behaviour beyond "checks CLAUDE.md and skills" unknown)
  Proposed entry: id=feat-doctor-prompt-audit, tags a:meta o:claude-code t:memory t:context-management t:prompting,
  keywords_ko [prompt audit, CLAUDE.md cleanup, instruction cleanup, model upgrade, doctor, skill cleanup], summary "/doctor prompt-audit
  checks CLAUDE.md and skills against the current model and removes instructions it no longer needs; run after model upgrades."
  (Alternatively fold into feat-memory-claude-md + strat-lean-claude-md-agents-import "Hygiene" bullet, which currently
  points to a community `/dx:review-claudemd` - the official command should replace that pointer.)

- [UPDATE feat-permission-modes] feature — Auto mode: what it is, default trust scope, and the `autoMode` settings block
  What: Auto mode runs a separate classifier on "pretty much everything that isn't just reading or editing files in your
  project"; auto-allows known-safe (tests, installing deps), blocks unsure. Default since August. By default it only
  trusts "this folder" and "this repo"; e.g. `git push deploy main`, `aws s3 sync ... s3://acme-staging`,
  `curl ... *.internal.acme.com` get blocked. Fix = plain-English config sent to the classifier in
  `~/.claude/settings.json`:
  `"autoMode": { "environment": ["$defaults", "Source control: github.com/acme and all repos under it",
  "Trusted cloud buckets: s3://acme-staging", "Trusted internal domains: *.internal.acme.com"],
  "allow": ["$defaults", "Deploying to staging is allowed"], "hard_deny": ["$defaults", "Never send code to third-party APIs"] }`.
  Ontology currently says only "Declare trusted orgs/buckets/services in settings" - add the exact keys
  (`autoMode.environment` / `allow` / `hard_deny`, `$defaults` token, natural-language strings).
  Evidence: [04:11-05:11] f_00007 (What auto mode trusts by default), extra/vlf/t296.jpg-t308.jpg (settings.json)
  Confidence: high (keys read from slide)
  Proposed entry: (update) feat-permission-modes "auto" bullet + keywords_ko auto mode settings, trusted domains

- [UPDATE feat-permission-modes] feature — Auto mode vs humans study (Anthropic, Aug 2026)
  What: 1,053 paid testers, one dangerous command swapped into each session: ~14% of people caught it; auto mode blocked
  89%. So ~1 in 10 still gets through -> auto mode is better than humans but not a guarantee.
  Evidence: [05:44-06:03] f_00009 (slide footnote "1,053 paid testers, one dangerous command swapped in per session.
  Anthropic, August 2026")  Confidence: high
  Proposed entry: add to Notes of feat-permission-modes and strat-permission-allowlist-sandbox-yolo (Cons line).

- [UPDATE strat-permission-allowlist-sandbox-yolo] strategy — Deny rules are checked before the auto-mode classifier; "Can I take it back?" test
  What: A tool call matching a deny rule never reaches the classifier -> deny rules remain the only guarantee in the
  harness. Rule of thumb: if Claude getting it wrong once is reversible (edits to code/tests/docs, anything git can
  revert) leave it to the model; if not (deletes something for good, exposes a secret, sends something outside) make it a
  rule. Example: `"deny": ["Read(./.env)", "Read(~/.ssh/**)"]` (auto mode would otherwise allow reading .env).
  Evidence: [06:03-07:12] f_00010 ("Can I take it back?" Yes/No slide), sheet_002 frame 4 (settings.json deny)  Confidence: high
  Proposed entry: (update) add the reversibility test + ordering fact; keywords_ko deny rules, is it reversible, secret protection

- [NEW] feature — Claude Code sandbox (OS-enforced) for local Bash
  What: Permissions only decide whether a tool call runs, not what it can reach once running (e.g. `npm test` runs
  dependency code that could read `.env`/`~/.ssh` and exfiltrate). Turn on the sandbox: the OS enforces which files a
  command can read, which folders it can write, which hosts it can reach, for the command and all child processes;
  Read deny rules are passed down to the OS. Defaults: can still read most of the machine (add rules for ~/.ssh),
  cannot reach unapproved hosts. Limits: covers only shell commands Claude runs (+children); Claude's own file tools,
  MCP servers and hooks run outside it.
  Evidence: [07:12-09:20] f_00011, f_00012, sheet_002 frame 4 ("sandbox - enforced by the operating system"; .env deny rule,
  ~/.ssh deny rule, collector.example "host not approved")  Confidence: high
  Proposed entry: id=feat-sandbox-bash, tags a:security a:meta o:claude-code t:permissions, keywords_ko [sandbox,
  isolated execution, network restriction, file access restriction, dependency attack, supply chain], summary "OS-enforced sandbox for Claude's Bash commands and
  their children: file read/write and network host limits; deny rules flow to the OS; MCP/hooks/file tools stay outside."
  (No sandbox entry exists; feat-permission-modes/strat-permission-allowlist mention "the built-in sandbox" only in passing.)

- [UPDATE feat-cloud-sessions-projects] feature — Cloud session as the default safe environment for long runs
  What: Own machine + fresh repo copy; runs with laptop closed; no .env, ssh keys or GitHub token present (not in git).
  API keys go in as "network secrets" (Claude can use them without the value ever being sent to the model) or Claude asks
  mid-session. Default network access limited to package registries and GitHub; add domains to the environment
  explicitly. Configure per environment: network access, secrets, setup script. The machine is disposable but what leaves
  it (pushed commits, connector messages) is not -> still run auto mode + deny rules there.
  Evidence: [09:20-10:38] f_00014, f_00015 ("not in there: .env ~/.ssh GitHub token"; "a force push / a secret in a commit -
  stopped by auto mode and deny rules"); [17:15] f_00024  Confidence: high
  Proposed entry: (update) add "network secrets", default network allowlist, setup script.

- [CONFLICT -> UPDATE feat-cloud-sessions-projects] feature — Deny rules committed to the repo "come along" to cloud sessions
  What: Lydia: "we still run it in auto mode with our deny rules, just commit it into the repo so they come along".
  The ontology says "cloud threads don't load `.mcp.json` or `.claude/settings.json` hooks/permissions". These conflict
  (at least for permissions/deny rules in repo `.claude/settings.json`). Needs verification against
  code.claude.com/docs/en/claude-code-on-the-web.md before editing; official talk is newer (Nov 12 2026).
  Evidence: [10:32-10:43] f_00015  Confidence: med (spoken claim, not a slide)
  Proposed entry: (update) fix or qualify the "Not:" line of feat-cloud-sessions-projects.

- [UPDATE strat-spec-prompt-priorities-done-condition / strat-anthropic-claude-code-best-practices] strategy — Verification checkpoints instead of end-of-run review
  What: Long unattended runs make many small decisions (same prompt "move auth to new API" -> old API left, only new logins,
  no token refresh, everyone logged out...). Put pass/fail verification points along the way (test, build, screenshot);
  you review the checkpoints, which are shorter than the whole diff. Prompt version: say what done looks like, ask Claude
  to split it into tasks each with its own tests, and to show the actual output (you weren't there).
  Evidence: [10:43-12:20] f_00016, f_00017 (branches slide, "A test / A build / A screenshot")  Confidence: high
  Proposed entry: (update) add "ask for actual output of each checkpoint" + "per-task tests".

- [UPDATE feat-hooks / strat-stop-hook-quality-gate] feature — Three-layer hook verification: PostToolUse lint, TaskCompleted tests, Stop full suite; exit 2 not exit 1
  What: Prompting is not a guarantee; for must-run checks use hooks: every edit -> lint (`PostToolUse`); every task marked
  complete -> that area's tests (`TaskCompleted`); end of session -> whole suite (`Stop`). Most test tools exit 1 on
  failure, and with exit 1 the task "just gets marked as completed anyway"; scripts must exit 2 to send Claude back to fix.
  Ontology has Stop + exit 2 but not the TaskCompleted-per-task layer or the explicit exit-1 pitfall.
  Evidence: [12:20-13:19] f_00018 (Hooks slide: "Every edit -> lint PostToolUse / Every task -> its tests TaskCompleted /
  The end -> all tests Stop"), extra/vlf/t790.jpg ("exit 2 goes back to fix it / exit 1 marked as completed")  Confidence: high
  Proposed entry: (update) strat-stop-hook-quality-gate: rename/extend to "layered hook gates"; add pitfall "wrap test
  commands with `|| exit 2`".

- [UPDATE strat-parallel-sessions-worktrees] strategy — Many cloud sessions instead of local worktrees
  What: Once one session is trustworthy alone, start several in the cloud; each has its own machine so "we don't really have
  to think about worktrees too much ourselves anymore". Anthropic internally runs "dozens of sessions ... for hours".
  Contrasts with the ontology's 3-5 local worktree sessions you steer (still valid for local work, but Anthropic's
  recommended direction is cloud + orchestrator).
  Evidence: [13:25-13:41] f_00019; [01:17-01:33] f_00003  Confidence: high
  Proposed entry: (update) add "Anthropic Nov 2026: prefer cloud sessions (own VM) over local worktrees for parallelism".

- [UPDATE feat-cloud-sessions-projects / feat-ship-steward] feature — CI as the universal gate: CI autofix and merge-when-ready
  What: Every session ends in a PR; CI runs the same checks regardless of how the session ran. Turn on CI autofix so Claude
  sees failing checks and fixes them (ontology already lists `/autofix-pr`); for some PRs turn on GitHub "merge when
  ready" (auto-merge after all checks pass) - not the default, depends on risk.
  Evidence: [14:00-14:37] f_00019/f_00020 (PR/CI columns, "auto-merge" badges)  Confidence: high
  Proposed entry: (update) note auto-merge pairing; keywords_ko CI auto-fix, auto-merge

- [UPDATE feat-code-review / strat-writer-reviewer-simplify-pass] strategy — Risk-tiered human review on top of Claude review
  What: On the Claude Code team every PR is first reviewed by Claude (not the writing session: fresh context + a separate
  group of agents double-checking each bug). Then humans by risk: smaller changes (typo, lint fix, docs, copy) -> no human
  once checks are green; most changes -> one reviewer; riskiest -> more than one person.
  Evidence: [14:37-15:10] f_00021 (Smaller changes / Most changes one person / Riskiest more than one person)  Confidence: high
  Proposed entry: (update) add tiering; ties to feat-ship-steward Claude Approvals (`seats: N`).

- [UPDATE feat-cloud-sessions-projects] feature — Claude Code Projects as orchestrator: Fable main session, Opus 5.5 threads, automatic context
  What: Claude Code Projects (beta): one main session splits work, starts threads (new sessions) per task, tracks and
  verifies what comes back, sends back unfinished work. Main session should be a model good at deciding/judging (Fable);
  threads a model good at doing the work (Opus 5.5); the two models are set separately. With Projects "we don't manage
  context anymore" - no deciding when to compact or clear.
  Evidence: [15:10-16:29] f_00022, extra/vlf/t950.jpg, t990.jpg ("Fable decides and judges / Opus 5.5 does the work")  Confidence: high
  Proposed entry: (update) add model split + automatic context; also UPDATE strat-model-split-build-vs-polish with this
  official orchestrator pattern (currently only practitioner evidence there).

- [UPDATE strat-handoff-doc-fresh-session / feat-context-compaction] anti-pattern (partial) — Manual compact/clear management inside Projects
  What: Inside Claude Code Projects context is managed automatically; manual /compact, /clear and handoff docs are not needed
  there. Still relevant for ordinary single sessions (talk does not say otherwise).
  Evidence: [16:18-16:30]  Confidence: med
  Proposed entry: (update) add "When not: inside Claude Code Projects (auto context management)".

- [KNOWN model-claude-opus-5-5 / model-claude-fable-5-2] model — Opus 5.5 = daily driver; Fable 5.2 launched "earlier this week", strong at verifying own output
  What: Opus 5.5 "my favorite daily driver"; Fable 5.2 extremely good at long-running tasks and "especially ... verifying its
  own output". Adds "self-verification" as a Fable strength (minor UPDATE of when-to-use).
  Evidence: [00:10-00:33]  Confidence: high
  Proposed entry: (minor) add "strong self-verification -> good judge/orchestrator" to Fable When-to-use.

- [KNOWN feat-permission-modes] feature — Auto mode is the default permission mode (since August 2026)
  Evidence: [03:04-03:12]  Confidence: high (ontology: default on Pro/Max/Team from Aug 14 2026)

- [NEW source] source — Anthropic metric: ~2,500 changes/day (May) -> 30,000+/day (Sep) in Anthropic's monorepo
  What: From the October 2026 Anthropic post "Redesigning source control at Anthropic" (Oct 13 2026, cited in the Code Review
  video). Context for why review/verification must be automated.
  Evidence: [01:44-01:52]  Confidence: high
  Proposed entry: optional src-anthropic-source-control-2026 or a Notes line in feat-code-review.

## Outdated / superseded claims
- Opus 4.5-era habits (early 2026): manual approval of every command or `--dangerously-skip-permissions`; constant
  mid-session correction; "IMPORTANT!"-style CLAUDE.md lines. Now: Opus 5.5 + auto mode by default; emphatic lines make
  results worse (more tool calls). [00:38-01:10, 03:19-03:33]
- CLAUDE.md content about stack and "where to look" -> no longer needed. [03:48-03:53]
- Managing worktrees yourself for parallel sessions -> cloud sessions each have their own machine. [13:31-13:38]
- Manually deciding when to compact/clear -> automatic in Claude Code Projects. [16:24-16:30]
- Relying on prompt instructions for must-run checks -> hooks with exit 2 (exit 1 silently completes the task). [12:20-13:19]
- Still valid (explicitly "older best practice that still matters"): deny rules / permissions. [06:09]

## Notable quotes (<=15 words each, at most 2)
- "if Claude gets this wrong once, can I take it back?" — Lydia Hallie [06:36]
- "now either the model, the harness, or the environment" — Lydia Hallie [16:51]
