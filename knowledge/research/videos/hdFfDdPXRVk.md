# 39 Essential Claude Code Tricks in Just 17 Minutes — Nate Herk | AI Automation (2026-12-04, 17:32, 69,996 views) — https://www.youtube.com/watch?v=hdFfDdPXRVk
Trust: influencer/practitioner (AI-automation educator; sponsor Clay at [04:18]). Signal quality 3/5: mostly a well-sourced
roundup of official late-2026 docs/features (on-screen doc pages, changelog, Anthropic/ClaudeDevs tweets) plus a few
genuinely useful prompts and research citations; little that is original, a lot already in the ontology.
Screen context: Claude Code v2.1.330, Opus 5.5 · Claude Team, and Fable 5.2 (f_00126-f_00133).

## The 39 tricks (compact list, status)
Level 1 — Fix your setup
1. Auto mode (Shift+Tab; classifier blocks 89% dangerous vs 14% humans; /auto-mode-setup) — KNOWN feat-permission-modes
2. Match effort to task (start medium; high/xhigh overthinks and burns usage) — KNOWN feat-effort-levels
3. Context rot -> /clear after 2 failed corrections, or /rewind — UPDATE strat-rewind-instead-of-correcting (evidence below)
4. Auto-compact at 400k instead of default ~967k — UPDATE feat-context-compaction
5. Don'ts with reasons ("ask before deleting files", not "NEVER delete files") — UPDATE strat-anthropic-prompting-current-models
6. "When the instructions and the existing code disagree, the code wins." — NEW (paper-backed)
7. /doctor prompt-audit — KNOWN feat-doctor-prompt-audit
8. CLAUDE.md = only what Claude can't see (routing map to wikis/assets) — KNOWN strat-anthropic-claude-code-best-practices
9. Clay for lead data (sponsor) — SKIP (sponsor read)
10. cleanupPeriodDays: 365 + mine past sessions for repeated explanations — NEW
Level 2 — Talk to it better
11. Ask Claude Code how Claude Code works (hand it the docs) — KNOWN feat-subagents (built-in claude-code-guide)
12. "Ask me questions until you're 95% sure" / Grill Me skill — KNOWN skill-pocock-grill-me, strat-interview-driven-spec
13. Three plans from different angles, ask which is most likely to work and why — NEW (merged with 24)
14. "Be ambitious" + spell out what full looks like — UPDATE strat-anthropic-prompting-current-models
15. "You are the owner and long-term maintainer of this codebase..." — UPDATE strat-anthropic-prompting-current-models
16. "Why were you unable to find that without me telling you?" -> one-line Applied Learning rule — KNOWN strat-compound-engineering-loop
17. "No, you go do it" when Claude hands you manual steps — NEW (minor)
18. Publish as an artifact (live private link, can store data) — KNOWN feat-artifacts
Level 3 — Manage it like an employee
19. Brief like your newest hire: intent, what good looks like, good AND bad examples — KNOWN strat-anthropic-prompting-current-models
20. Make it prove its work (tell it your manual check + standard; hand back V10 not V1) — KNOWN strat-anthropic-claude-code-best-practices
21. Give it a way to check what it can't read (transcript + frame grid, Gemini vision) — KNOWN strat-video-to-notes-transcript-frames
22. /code-review (fresh agent) + OpenAI Codex plugin /codex review — KNOWN feat-code-review, strat-cross-model-review-codex
23. /ship (beta) — KNOWN feat-ship-steward
24. Review panel of subagent personas incl. a non-customer — NEW
25. Make it try to break in (3 subagents as user A, user B, admin) — NEW
26. "Find all the implicit state machines in my app..." — NEW
27. Deny rules / scoped keys (draft-not-send, archive-not-delete) — KNOWN strat-agent-trust-layers, strat-human-gate-irreversible-actions
28. Read third-party skills before installing; build skills from a real run — NEW (vetting part)
29. Quarterly setup audit by Fable + Codex against current docs — KNOWN strat-harness-subtraction-per-model
Level 4 — Scale it like Anthropic
30. One home folder / "Home Repo" (Matt Pocock) — NEW
31. Prompt cache (1 h on subscription; $3.50 cold vs $0.08 warm) — KNOWN strat-prompt-cache-friendly-sessions
32. Mods (Cache Keeper, Collision Guard, Goal Meter) — KNOWN feat-mods (Collision Guard idea is minor UPDATE)
33. Session Handoff skill — KNOWN strat-handoff-doc-fresh-session
34. /background, agents view, /fork, sessions messaging each other — KNOWN feat-agent-view-and-teams
35. /goal (separate model checks each turn) — KNOWN feat-loop-goal
36. Chunk with ultracode / workflows (20-min video -> 20 one-minute agents) — KNOWN feat-dynamic-workflows
37. /advisor fable — KNOWN feat-advisor-tool
38. Fable as manager-only orchestrator with Opus/Sonnet subagents — UPDATE model-claude-fable-5-2
39. Claude Code Projects (beta, Pro/Max/Ultra, rolling out) — KNOWN feat-cloud-sessions-projects

## Items (details for NEW / UPDATE)
- [NEW] strategy — "The code wins" precedence line for stale instruction files
  What: Add to global CLAUDE.md / AGENTS.md: "When the instructions and the existing code disagree, the code wins." Plus
  ask Claude to flag every discrepancy so the stale rule gets fixed. Cited paper: arXiv (submitted ~22 Oct 2026,
  cs.SE) "Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix" (authors on screen blurred,
  ~"Xiaonan Xu, Wenjing Wu" - uncertain). 40 Python projects where the instruction file asks for one convention and code
  uses another (e.g. print vs logging); Claude Code + Codex CLI, 320 runs. Without the line ~90%+ of choices followed
  the stale file; Claude Code pointed out the conflict in 79/80 runs and still followed the file; Codex rewrote existing
  code to match the file in 20/80 runs and the project's own tests then failed. With the line, agents followed the code
  ~91% of the time (Nate's figure).
  Caveat: this deliberately inverts precedence; only safe where the code is the trusted source (not for repos where
  CLAUDE.md records a deliberate migration away from the existing code). Pair with "escalate the discrepancy".
  Evidence: [03:17]-[03:44], f_00024 (arXiv page), f_00025 (`~/.claude/CLAUDE.md  # Precedence` box), f_00026.  Confidence: med (paper real per screen; numbers partly blurred)
  Proposed entry: id=strat-code-wins-over-stale-instructions, tags a:coding a:meta o:claude-code o:codebase t:memory t:prompting,
  keywords_ko [stale instructions, instruction conflict, code first, CLAUDE.md conflict, stale, rule priority], summary "Global CLAUDE.md line 'when instructions
  and existing code disagree, the code wins' + flag the conflict; paper: agents noticed stale rules 79/80 yet obeyed them."

- [UPDATE strat-rewind-instead-of-correcting] strategy — context rot from own failed attempts
  What: Adds evidence: a Sept 2026 test (source not named on screen; chart "Opus 5, tasks solved": no extra context vs
  +250K unrelated text vs +250K of its own earlier attempts) - unrelated filler barely hurt, but its own earlier
  attempts at the same problem cut solved tasks ~15%. Rule of thumb: corrected twice and still wrong -> /clear or
  /rewind, then push the lesson into the skill/CLAUDE.md, not the chat.
  Evidence: [01:39]-[02:13], f_00012/f_00013 chart.  Confidence: med (number from video; source unnamed)

- [UPDATE feat-context-compaction] feature — default auto-compact point and 400k practice
  What: Docs frame: "Sessions auto-compact at about 967K tokens by default" (1M window). `/autocompact 400k` prints
  "Auto-compact window for Opus 5.5 set to 400k tokens" (setting is per model). Nate lowers it to 400k for unattended
  long /goal or overnight runs to stay out of context-rot territory; when driving interactively he instead uses a
  handoff doc + fresh session. Trade-off: more compactions.
  Evidence: [02:13]-[02:46], f_00017 (docs), f_00019, f_00118, f_00126; "When I use which" slide f_00116.  Confidence: high (on screen)

- [UPDATE strat-anthropic-prompting-current-models] strategy — three phrases from the current Anthropic guides
  What: (a) Newer models read "never" as absolute and caps IMPORTANT makes Claude over-apply; write the allowed behavior
  with a reason ("ask before deleting files"), and put true never-events in permissions/hooks, not the prompt
  (docs frame "Be explicit about exceptions" in the "review prompts designed for earlier models" section).
  (b) "be ambitious": Claude reads requests conservatively and builds the smallest thing that satisfies it; say
  "be ambitious" and spell out full scope (empty states, error states, save flow wired) - this states scope, not
  effort. Docs frame shows example prompt "build the settings page from the mockup, be ambitious: empty and error states...".
  (c) Ownership sentence for Fable 5.2: "You are the owner and long-term maintainer of this codebase, and its design is
  up to you." Anthropic testing: duplicated-code consolidation went from <10% to ~75% of runs; output tokens rose
  ~70-80% and it made unrequested changes (new tests/docs, behavior changes). Leave it out for small fixes where the
  user owns the code. Source: platform.claude.com prompting guide "Say who owns the code", surfaced by Simon Willison.
  Evidence: [02:46]-[03:13] f_00021/f_00022; [06:14]-[06:36] f_00048; [06:56]-[07:18] f_00054-f_00057.  Confidence: high (docs on screen)

- [NEW] strategy — keep session history and mine it for repeated explanations
  What: Claude Code deletes session transcripts after 30 days by default; set `"cleanupPeriodDays": 365` in
  ~/.claude/settings.json. Then periodically have Claude read the last month of sessions and list what you keep
  re-explaining or correcting (Nate found he'd said "don't overwrite another chat's work" 7 times; also found ~1 in 5
  of his prompts are /goal) and turn those into skills/rules. Docs frame notes Desktop/Cowork-started sessions may keep
  their own retention, and a pre-v2.1.240 behavior difference (blurred).
  Evidence: [04:52]-[05:15], f_00035 (docs cleanupPeriodDays), f_00036 (settings.json); [15:20] f_00124.  Confidence: high
  Proposed entry: id=strat-mine-session-history-for-rules, tags a:meta o:claude-code t:memory t:context-management,
  keywords_ko [session history, keep conversation history, repeated explanations, session log analysis, cleanup period, retrospective], summary "Set cleanupPeriodDays (default 30) higher, then have
  Claude scan past sessions for things you keep re-explaining and turn them into skills or CLAUDE.md rules."

- [NEW] strategy — divergent plans + persona review panel ("roast room")
  What: (13) Ask for an original plan plus 2 more from different angles/perspectives, then ask which has the best chance
  of working and why. (24) Spin up subagents as your ideal customer, a skeptic, a competitor, and someone who is not your
  customer at all (catches what your bubble misses); use for business ideas, copy, launches.
  Evidence: [05:55]-[06:13], [10:40]-[10:55] f_00083 "Your review panel".  Confidence: med (practitioner habit)
  Proposed entry: id=strat-persona-review-panel-divergent-plans, tags a:planning a:product a:writing o:claude-code t:subagent t:prompting,
  keywords_ko [review panel, persona review, skeptic, competitor view, compare multiple plans, idea validation, roast room], summary "Generate 3 plans from different angles
  and pick by odds of success; review with subagent personas - ideal customer, skeptic, competitor, non-customer."

- [NEW] strategy — multi-account break-in test for vibe-coded apps
  What: Don't ask "is it secure?"; make Claude attack it. Launch 3 subagents logged in as user A, user B and an admin;
  try e.g. reading B's data as A, privilege escalation; require proof (request/response) for every hole, then fix all
  in one pass. Origin: @Voxyz_ai tweet ("have Opus 5.5 play the bad guy... these 14 attacks"); sibling tweet: 4
  subagents check 20 performance items (images to WebP/AVIF etc.). Only on your own app/test accounts.
  Evidence: [10:55]-[11:12], f_00085 (tweet), f_00086 (prompt "Launch 3 subagents logged in as user A, user B, and an admin.").  Confidence: med
  Proposed entry: id=strat-adversarial-multi-account-security-test, tags a:security a:testing a:coding o:web-app t:subagent t:verification,
  keywords_ko [security check, permission bypass, penetration test, multi-account, vibe coding security, data leak, attack simulation], summary "Have subagents log in as user A, user B
  and admin and try cross-account reads/escalation on your own app; require proof per hole, then fix all at once."

- [NEW] strategy — "find the implicit state machines" prompt
  What: Prompt (Vox, Nov 8 2026, claimed >1M views): "Find all of the implicit state machines in my app. Make the best
  decision that will elevate all three: the user experience (UX), developer experience (DX), and agent experience
  ... without breaking anything." Surfaces bugs in unplanned modes (loading, half-way through checkout, idle).
  Evidence: [11:12]-[11:29], f_00088 (tweet), f_00089.  Confidence: med (viral prompt, no eval)
  Proposed entry: id=strat-implicit-state-machine-audit, tags a:coding a:refactoring a:debugging o:codebase t:prompting,
  keywords_ko [state machine, implicit state, edge cases, refactoring prompt, UX improvement, bug hunting], summary "One-shot audit prompt: find every implicit state machine
  (loading, half-done checkout...) and improve them for UX, DX and agents without breaking behavior."

- [NEW] strategy — vet third-party skills before installing
  What: A skill is just a prompt. Before installing one from the internet, have Claude read it and flag hidden
  instructions or URLs it points to, then rebuild a clean version yourself. Best skills come from a real run: do the
  task once, then "turn this into a skill".
  Evidence: [11:59]-[12:15].  Confidence: high (sound practice; partially covered by skill-anthropic-skill-creator)
  Proposed entry: id=strat-vet-third-party-skills, tags a:security a:meta o:claude-code t:skills, keywords_ko [skill vetting, skill security,
  prompt injection, external skills, pre-install review, malicious skills], summary "Before installing a downloaded skill, have Claude read it and flag hidden instructions or
  external URLs; prefer rebuilding a clean version from your own successful run."

- [NEW] strategy — Home Repo (one folder for everything)
  What: One git repo holds .claude/skills, .claude/settings.json, your wiki, brand assets and projects/* (Nate's
  "Herk-2" AI OS); AGENTS.md/CLAUDE.md holds navigation pointers to other repos so the agent can open or clone them;
  push once, pull on any machine. Exception: client data in separate projects for privacy. Matt Pocock article "The
  Home Repo Pattern" (aihero, ~Nov 2026).
  Evidence: [12:58]-[13:27], f_00104 (Pocock page), f_00105 (folder tree).  Confidence: med
  Proposed entry: id=strat-home-repo-pattern, tags a:meta a:automation o:claude-code o:codebase t:memory t:skills,
  keywords_ko [home repo, personal repo, single folder, AI operating system, settings sync, skill repository], summary "Keep skills, settings, wiki and projects in one git 'home repo'
  with an AGENTS.md map to other repos; sync across machines; keep client data separate."

- [NEW] strategy (minor) — "No, you go do it"
  What: When Claude returns a list of steps for you (install X, fetch Y), push back: "you do it". It often can.
  Evidence: [07:49]-[08:05].  Confidence: high (trivial). Could fold into strat-anthropic-prompting-current-models rather than a new entry.

- [UPDATE model-claude-fable-5-2] model — Fable as manager-only orchestrator in a normal session
  What: Prompt for Fable main session: "You are the manager of this project. Don't build, code, research or execute
  anything. Your job is to orchestrate: plan, spin up subagents, drive the strategy, interpret what they bring back and
  help with verification." Subagents run Sonnet/Opus; main context stays clean and Fable usage stays low. Claude Code
  Projects is the productized form (Fable coordinator, Opus threads). Entry already notes the coordinator role; add the
  DIY prompt and the usage-saving rationale.
  Evidence: [16:09]-[16:38], f_00133.  Confidence: med (practitioner claim on usage)

- [UPDATE feat-mods] feature (minor) — community mod ideas
  What: Nate's free mods: Cache Keeper (keeps big chats' cache warm, shows rewrite cost and cache time left), Collision
  Guard (`/guard`: asks before Claude edits a file another open chat changed in the last 30 min), Goal Meter (`/goals`
  progress bar from Claude's task plan with ETA). Doc frame: mods need Claude Code 2.1.287+ and mods enabled for account.
  Evidence: [13:48]-[14:13], f_00112 (mods table), [15:25].  Confidence: med (distributed via his Skool, not vetted)

## Outdated / superseded claims
- Default auto-compact ~967K tokens is "too late" for long unattended runs (practitioner view, not official).
- "Check your work"/ALL-CAPS NEVER style rules are written for older models (consistent with official docs).
- Changelog frame (f_00135, blurred) mentions Opus 4.8 at 2.1.154 as default-high-effort and fast mode on Opus 4.8; that
  is historical (ontology: Opus 4.8 fast mode removed).

## Measurable claims
- Auto mode blocked 89% of dangerous commands vs ~14% caught manually (Anthropic testing; ontology entry says humans ~5% after 50+ prompts).
- Anthropic code changes ~2,500/day (May) -> >30,000/day (Sept 2026), per Lydia Hallie talk (vlfCjWuv4es, already a source).
- Long chat rewrite cold ~$3.50 vs ~$0.08 warm at API prices (Nate's own chat).
- Ownership sentence: duplicate consolidation <10% -> ~75%; +70-80% output tokens (Anthropic, Fable 5.2 guide).

## Notable quotes
- "If an agent can touch something, you have to assume that it eventually will." [11:42] (inside an embedded clip whose speaker is not named; story: an agent emailed ~150,000 people an unrequested discount code)
- "Don't let Claude hand you a V1, have it always hand you like a V10." [09:36]
