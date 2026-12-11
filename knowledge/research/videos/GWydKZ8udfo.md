# "How to use Claude Code has completely changed | Latest usage per Anthropic's Nov 25 official docs" (Korean video) — AI Secret Weapon | Office Worker AI Playbook (2026-11-28, 18:01, 130,514 views) — https://www.youtube.com/watch?v=GWydKZ8udfo
Trust: influencer (Korean office-worker channel) re-narrating the official doc; signal quality 2/5 — faithful paraphrase of
https://code.claude.com/docs/{ko,en}/best-practices (screenshots of the Korean page shown on screen), almost nothing beyond
the doc. Value: (a) confirms the ontology's best-practices entry, (b) a doc cross-check surfaced two small ontology gaps
(effort defaults in Claude Code; where `ultrathink` actually raises effort). Video's "all-in-one diagnose prompt" is behind a
blog link (implaytips.com/go/claude-code) and not shown - not extracted.

## Doc cross-check (en best-practices.md + model-config.md fetched 2026-12-11)
| Video claim | Official doc | Verdict |
|---|---|---|
| Doc started as Boris Cherny's blog post, now Anthropic-maintained, updated Nov 25 [00:31] | Page exists; date not on en page | plausible (ko page date per description) |
| "Stop doing" table exists [01:19] | "What you can stop doing" table, 7 rows | match |
| IMPORTANT/caps -> over-applies rule; unbendable rules -> hook/deny rule; lost line -> shorten file [01:30] f_00003 | same, row 2 | match |
| Prompt/CLAUDE.md/skills = requests; hooks/deny rules = enforcement [02:53] f_00005 | "Non-deterministic vs deterministic" section | match |
| Delete hooks for mere preferences (report-tone hook) [03:43] f_00006 | TIP: "if you have hooks for things that are only preferences, delete them" | match |
| "think hard / be thorough" are plain text, effort is the control [04:15] | row 5 | match |
| ultrathink still works for one turn [04:43] | "requests deeper reasoning on that turn without changing your session effort"; raises to xhigh only in terminal (>=2.1.311), VS Code and desktop Code tab (>=2.1.316) | match, video omits the surface nuance |
| Effort has 5 levels low/medium/high/xhigh/max [04:36] | same (Opus/Sonnet/Haiku 5.5, Fable); 4.6 models lack xhigh | match |
| "keep going / loop until done / don't be lazy" -> over-work [05:00] f_00008 | row 6; doc adds: say `continue`, unattended runs use `/goal` or a `Stop` hook | match (video skips /goal + Stop) |
| Default effort = medium on Opus 5.5 [05:41] | Claude Code: Fable 5.2, Opus 5.5, Sonnet 5.5, Haiku 5.5 all default medium | match; contradicts ontology's "Fable 5.2 high" if read as Claude Code default |
| high for easy-to-miss cases; low for quick back-and-forth; max can overthink, cost more, no better than high [05:50]-[06:30] f_00009 | same (doc also names xhigh with high) | match |
| CLAUDE.md: no folder/file-layout description [06:57] | row 7 | match |
| Two-question test for each CLAUDE.md line: "can Claude learn it by reading files?" + "will it look it up when needed?" -> if both yes, delete [07:49] | en doc phrases it as one rule: only what Claude can't find by reading the repo or would otherwise rediscover every session | paraphrase, not a verbatim doc test (maybe ko wording); spirit matches |
| Specific prompt = what / where / what done looks like; hand over files and screenshots instead of describing [09:46]-[10:26] | "Write a specific prompt" | match |
| "Be ambitious" still helps (Claude builds the smallest thing) [10:38] | same | match |
| "Interview me until you could write the spec", multiple-choice questions, then build in a fresh session [11:20]-[12:05] f_00017 | same, writes SPEC.md | match |
| "Claude stops when it looks done" -> give pass/fail check; ask for evidence (command + output, screenshot) [12:18]-[14:20] f_00019 | same | match |
| Esc stops and keeps work; Esc Esc on empty prompt or /rewind rolls back code, conversation or both [14:50]-[15:25] | same | match |
| After two failed corrections -> /clear + better prompt [15:27] | same | match |
| Most models have 1M tokens and auto-summarize; still /clear between unrelated tasks [16:13] | row 1 ("Most current models have a 1M-token window") | match |
| Watch the first minute [14:42] | "Watch the first minute, press Esc the moment Claude drifts" | match |
| Omitted by the video | rows "Use subagents to protect context" and "Delegate to a subagent for a better answer"; `/usage` breakdown, `/clear <name>`, CLAUDE.local.md for personal prefs, keep the enforced set small ("at forty hooks most are preferences") | - |
Conclusion: no factual errors found; the video is a selective, accurate summary.

## Items
- [KNOWN strat-anthropic-claude-code-best-practices] strategy — Official best practices (Nov 2026 edition) narrated end-to-end
  What: emphasis -> hooks/deny; effort not magic words; short CLAUDE.md; specific prompt / interview -> SPEC.md -> fresh session; pass/fail check + evidence; Esc, /rewind, /clear.  Evidence: [01:12]-[17:31], f_00003, f_00005, f_00008, f_00009, f_00017, f_00019  Confidence: high
- [UPDATE strat-anthropic-claude-code-best-practices] strategy — "Watch the first minute" steering rule + "keep the enforced set small"
  What: Doc's one-line steering rule: watch the first minute, Esc the moment Claude drifts, after two failed corrections /clear and rewrite instead of a third correction. Also from the doc (not the video): if you have ~40 hooks/deny rules most are preferences; personal prefs go in gitignored CLAUDE.local.md. Not in the entry today.  Evidence: [14:42]-[15:58]; doc lines "Watch the first minute..." and "Whatever the scope, keep the enforced set small"  Confidence: high
- [UPDATE feat-effort-levels] feature — Claude Code default effort is medium for all current models; ultrathink surface nuance
  What: model-config.md: "Fable 5.2, Opus 5.5, Sonnet 5.5, and Haiku 5.5 default to medium" in Claude Code (Opus 4.7 xhigh, others high) - entry only lists API defaults (Fable/Sonnet high), and model-claude-fable-5-2 says "default effort high on API" without the Claude Code value. `ultrathink` always asks for deeper reasoning that turn, but raises the turn to xhigh only in the terminal (>=2.1.311), VS Code (>=2.1.316) and the desktop Code tab local session (>=2.1.316). Opus/Sonnet 4.6 have no xhigh.  Evidence: [04:36]-[05:45] f_00007, f_00009; model-config.md fetched 2026-12-11  Confidence: high
  Proposed change also for strat-deprecated-thinking-keyword-ladder: replace "ultrathink now only bumps one turn to xhigh" with the surface-dependent wording above.
- [KNOWN strat-deprecated-thinking-keyword-ladder] anti-pattern — "think hard / be thorough / don't be lazy / loop until done" in prompts
  What: plain text inside the effort budget; the loop/lazy lines cause over-work (extra files, touching unrelated cells). Use effort, a check, `continue`, `/goal` or a Stop hook.  Evidence: [03:49]-[05:30] f_00008  Confidence: high
- [KNOWN strat-lean-claude-md-agents-import] strategy — Short CLAUDE.md, no layout tour, two-question pruning test
  What: per line ask "could Claude learn this by reading the files?" and "would it look it up when it needs it?"; both yes -> delete. Keep team-only procedures (e.g. "Monday report: summary table on page 1"). A line Claude keeps ignoring = file too long or should be a hook.  Evidence: [06:34]-[09:07] f_00010-f_00013  Confidence: high (test wording is the video's paraphrase)
- [KNOWN strat-interview-driven-spec] strategy — "Interview me until you could write the spec", then new session
  What: Claude asks multiple-choice questions (audience? summary length?) until requirements form a spec; start building in a fresh conversation with the spec.  Evidence: [11:07]-[12:05] f_00016, f_00017  Confidence: high
- [KNOWN strat-anthropic-prompting-current-models] strategy — "be ambitious" phrase still works
  What: Claude reads requests conservatively and builds the minimum; say "be ambitious" ("go for it, make it polished and complete") when you want the fuller version.  Evidence: [10:31]-[11:03]  Confidence: high
- [KNOWN strat-rewind-instead-of-correcting] strategy — Esc / Esc Esc (/rewind) / /clear after two failed corrections
  What: three "emergency buttons"; /clear also between unrelated tasks even with 1M context.  Evidence: [14:27]-[16:47] f_00021, f_00022  Confidence: high
- [KNOWN feat-checkpointing-rewind] feature — /rewind restores conversation, files or both.  Evidence: [15:11]-[15:25]  Confidence: high
- [KNOWN strat-stop-hook-quality-gate] strategy — Hook that rejects "done" reports without evidence (practitioner)
  What: author's company uses a hook that catches an AI worker's "done" message lacking evidence and forces it to attach evidence; beginners can just append "when finished, show the comparison with the source / final screen as evidence".  Evidence: [13:59]-[14:24]  Confidence: med (described, not shown). Could be one line in the entry as a non-code Stop-hook example.
- [KNOWN feat-context-compaction] feature — 1M window + auto-compaction make context management rarely needed; still /clear between unrelated tasks.  Evidence: [16:02]-[16:47]  Confidence: high

## Outdated / superseded claims
- All of these are presented (correctly, per the doc) as outdated: IMPORTANT/ALL-CAPS emphasis; "think hard/harder, be thorough"; "keep going, loop until done, don't be lazy"; describing architecture/file layout in CLAUDE.md; aggressive context-window management.
- Video's own anti-pattern: preference-only hooks (e.g. report tone) - delete them, let Claude decide.

## Notable quotes (<=15 words each, at most 2)
- "Claude stops when it looks like it's done" [12:21] (paraphrasing the doc's "Claude stops when the work looks done")
- "a third correction ... just piles on one more failure" [15:45]
