# Anthropic Just Revealed the NEW Rules of Claude Code (Master it in 11mins) — Jay E | RoboNuggets (2026-11-24, 11:49, 129,417 views) — https://www.youtube.com/watch?v=nT_oMAIZ3P4
Trust: influencer (business-automation channel; sells a community, a paid PDF funnel, own tools "Rubric"/"Rendo").
Signal quality 2/5: this is a re-narration of Lydia Hallie's talk "Rethinking Claude Code Best Practices"
(https://www.youtube.com/watch?v=vlfCjWuv4es, AI Engineer, 2026-11-12, already analysed in notes/vlfCjWuv4es.md) — the
description links it. Almost every item is KNOWN. Value added: two copy-paste prompts, one doc screenshot confirming the
Opus 5.5 / medium-effort default, and the creator's own `/advisor fable` tip.
Transcript is Whisper: "Antropic/Entropic" = Anthropic, "Lydia Hawley" = Lydia Hallie, "claw.md" = CLAUDE.md,
"treads" = threads, "slash doctor prompt audit" = `/doctor prompt-audit`. Extra frames: scratchpad/extra/nT/
(t115 docs screenshot, t344 deny example, t395 trust-interview prompt, t643 /advisor picker).

## What Anthropic actually published vs the creator's take
Anthropic source = Lydia Hallie's AIE talk (vlfCjWuv4es) + code.claude.com/docs/en/best-practices ("Change a default"
section shown at [01:50], extra/nT/t115.jpg) + the settings docs deny example ([05:40], extra/nT/t344.jpg).
- From Anthropic (via the talk/docs): five "in-the-loop" duties moved to model/harness/environment (steering, approving,
  disapproving, verifying, starting sessions); Opus 5.5 + auto mode default; drop ALL-CAPS IMPORTANT lines and run
  `/doctor prompt-audit`; auto mode classifier; 14% human vs 89% auto-mode catch rate; deny rules evaluated before the
  classifier; "can I take it back?" reversibility test; definition of done + per-task checks + show actual output; separate
  reviewer session; risk-tiered human review; orchestrator (Claude Code Projects) with Fable coordinating, Opus 5.5 threads;
  Anthropic monorepo 2,500 -> 30,000+ changes/day.
- Creator's own take (not from Anthropic): "Opus 5.5 medium effort is the best bang for your buck" (he reads the docs
  default as a recommendation); budget variant "Opus coordinator + Opus low effort / Sonnet threads"; `/advisor fable`
  instead of a Fable coordinator; the two prompts below; the business framing (Black Friday newsletter = irreversible).

## Items
- [KNOWN strat-anthropic-claude-code-best-practices] strategy — "Out of the loop" five categories (steering, approving, disapproving, verifying, starting sessions)
  What: Same mapping as vlfCjWuv4es. Nothing new.  Evidence: [00:00-11:23], f_00009 (Opus 5.5 Medium), t665 ("In the loop")
  Confidence: high

- [KNOWN feat-effort-levels / model-claude-opus-5-5] model — Claude Code default = Opus 5.5 at medium effort
  What: Docs screenshot code.claude.com/docs/en/best-practices "Change a default": "It runs Claude Opus 5.5 at medium effort on
  most plans and providers. It delegates work to subagents when it sees a reason to. It compacts the conversation as it grows."
  Tip box: "defaults are good enough to leave alone until a task costs more time, tokens, or interruptions than it should.
  When that happens, run /usage". Ontology already has Opus 5.5 default + medium API default. Optional tiny UPDATE: cite this
  docs section and the "/usage before changing defaults" rule in feat-effort-levels Notes.
  Evidence: [01:40-01:58] extra/nT/t115.jpg  Confidence: high (docs on screen)

- [KNOWN feat-doctor-prompt-audit] feature — `/doctor prompt-audit` to strip emphatic CLAUDE.md/skill lines
  Evidence: [01:58-02:39] f_00010 / extra/nT/t152.jpg (typed "/doctor prom...")  Confidence: high

- [KNOWN feat-permission-modes] feature — Auto mode as default; 14% humans vs 89% auto mode; ~1 in 10 still slips through
  Evidence: [02:56-04:04] f_00012  Confidence: high

- [KNOWN strat-permission-allowlist-sandbox-yolo] strategy — Deny rules before classifier + reversibility test
  What: Shows Anthropic docs example `~/.claude/settings.json` `"permissions": {"allow": ["Bash(npm run lint)", "Bash(npm run test *)"],
  "deny": ["Read(./.env)", "Read(./.env.*)"]}`. Already covered.
  Evidence: [05:11-06:20] extra/nT/t340.jpg, t344.jpg; f_00018 ("The reversibility test")  Confidence: high

- [UPDATE strat-human-gate-irreversible-actions] strategy — "Layers of trust" interview prompt (reversibility sort -> settings)
  What: Copy-paste prompt to have Claude design your allow/deny layers instead of writing them yourself:
  "interview me to set up the right layers of trust for this project. - ask me a few questions at a time about the work you
  do for me - sort each kind of action with one question: if you get it wrong once, can i take it back? - if i can take it
  back, go ahead without asking me - if i can't, like an email to my whole list or deleting a folder, block it so it never
  happens without my ok. show me the full list before you change any settings."
  Useful for non-coding/business setups (newsletters, Gmail, Drive connectors) where the ontology rule is stated but no
  bootstrap prompt exists. Add as "Bootstrap prompt" to strat-human-gate-irreversible-actions (or
  strat-permission-allowlist-sandbox-yolo).
  Evidence: [06:32-06:43] extra/nT/t395.jpg  Confidence: high (prompt on screen; creator-authored, Anthropic-derived logic)
  Proposed entry: (update) keywords_ko add trust tiers, permission interview, is it reversible

- [KNOWN strat-spec-prompt-priorities-done-condition / strat-writer-reviewer-simplify-pass] strategy — Done-definition + per-task check + show output + separate reviewer agent (prompt template)
  What: Example prompt on screen: "make the Orchard Lane client report for november - what done looks like for this task is:
  a 2-page pdf, every number matching our sales sheet - split it into tasks and give each one its own check - show me the actual
  output of every check - whenever you need to check your work, hand it to a separate reviewer agent". Non-coding example of
  the same Anthropic guidance; could be added as a business-document example (minor).
  Evidence: [07:11-08:36] f_00019, f_00020, f_00021  Confidence: high

- [KNOWN feat-code-review] strategy — Review by risk (typo -> agent only; customer-facing -> one person; financial/legal -> several)
  Evidence: [08:36-09:07] extra/nT/t656.jpg ("Review by risk", cost-of-a-mistake axis)  Confidence: high

- [KNOWN feat-cloud-sessions-projects] feature — Master/orchestrator session starts and tracks other sessions; Fable coordinator, Opus 5.5 threads
  What: Shows the Claude Desktop "Master session" pattern (sessions started by Claude: "Started 2 sessions ... Working").
  Creator's cost-saving variant: Opus coordinator, Opus low effort or Sonnet in threads.
  Evidence: [09:07-10:34] f_00022, f_00023, f_00024  Confidence: high (Anthropic part) / low (cost variant is opinion)

- [KNOWN feat-advisor-tool] feature — `/advisor fable` as a cheaper alternative to a Fable coordinator
  What: Picker text "advisor — Let Claude consult a stronger model at key moments"; creator runs Opus 5.5/Sonnet as the
  worker and lets them consult Fable 5.2 at three moments: committing to an approach, when stuck, before calling it done.
  The three-moment framing matches the existing entry ("hard decisions"); optionally add those three triggers.
  Evidence: [10:34-10:59] extra/nT/t643.jpg, t652.jpg ("When: Commit to approach / When it's stuck / Calling it done")
  Confidence: high (UI on screen) / creator recommendation

- [KNOWN src (vlfCjWuv4es note)] measurable claim — Anthropic 2,500 -> 30,000+ code changes/day
  Evidence: [00:20-00:28]  Confidence: high (repeats Anthropic)

## Outdated / superseded claims
- Opus 4.5-era steering ("it would just stop a lot earlier") -> current models keep going on an agreed task. [01:08-01:37]
- Two-option permissions (approve every prompt vs `--dangerously-skip-permissions`) -> auto mode default. [03:05-03:28]
- ALL-CAPS IMPORTANT/NEVER in CLAUDE.md and skills -> now constrains/derails output; run /doctor prompt-audit. [02:03-02:29]
- Opening/steering every session yourself -> one master session orchestrates. [09:18-09:56]
(All restate the Anthropic talk.)

## Notable quotes (<=15 words each, at most 2)
- "if you get it wrong once, can i take it back?" — on-screen trust-interview prompt [06:36]
- "the coordinator decides and judges while the threads are actually doing the work" — Jay E [10:14]
