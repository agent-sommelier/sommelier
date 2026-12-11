# Give Me 10 Minutes and I'll Make Claude Code 100x Smarter — Eric Tech (2026-11-22, 9:58, 150,830 views) — https://www.youtube.com/watch?v=Jz4QT0vH-MU
Trust: influencer/practitioner (ex-Amazon/Microsoft engineer selling a Skool community; ~1 min promo [01:16]-[02:01]).
Signal quality 2/5: a clean paraphrase of Anthropic's current docs (Claude Code best practices, memory page, prompting
guide, unhobbling blog) aimed at non-coders; on-screen doc excerpts are accurate, but almost everything is already in
the ontology. Clickbait title.

## Items
- [KNOWN strat-anthropic-prompting-current-models] strategy — talk to Claude like a coworker, no role/persona prompts
  What: Boris Cherny post (Oct 6 2026): "Talk to Claude the way you would a coworker. There's no secret to prompting."
  Three things still matter: what you want, how much effort, how it should check its work. Karpathy (says he joined
  Anthropic this year - unverified) says his prompts get "shorter and dumber"; too much boxes the model in.
  Evidence: [00:11]-[00:53], [02:02]-[02:28].  Confidence: med (quotes paraphrased)

- [KNOWN strat-harness-subtraction-per-model] strategy — Anthropic cut >80% of Claude Code's system prompt with no eval loss
  Evidence: [00:42]-[00:53]; claude.dev/blog frame f_00029 "Then: Memory in CLAUDE.md / Now: Auto-memory; Then: Simple specs / Now: Rich references".  Confidence: high

- [UPDATE strat-spec-prompt-priorities-done-condition] strategy — SOP vs goal, and a 7-part goal brief
  What: Two instruction kinds: SOP (exact ordered steps, when you already know how - invoices, releases) vs goal
  (Claude finds the path). For goals, a 7-part brief: (1) what + why with real numbers, (2) quality bar + a few examples
  you love, (3) tools to use + permission to find more, (4) freedom to change the plan, (5) the check (pass/fail),
  (6) where the finished thing goes, (7) the goal again in one sentence. Don't type it all: ask Claude to interview you,
  then show a plan before starting. Adds "freedom to change plan", "permission to find more tools", "delivery location"
  and "restate goal" to the existing GOAL/PRIORITIES/CONSTRAINTS/TARGET/VERIFICATION/DONE template.
  Evidence: [02:28]-[03:25], f_00019 (Send invoices SOP), f_00025 (Brief.docx 7 rows).  Confidence: med (creator's framework)

- [KNOWN strat-anthropic-prompting-current-models] anti-pattern — "check your work" lines on Opus 5
  What: Platform docs frame: Opus 5 verifies its own work without explicit instruction; verification instructions
  carried over from earlier models cause over-verification (tokens, latency); remove them (rule 7 of the entry).
  Evidence: [03:35]-[03:50], f_00026.  Confidence: high

- [UPDATE strat-anthropic-claude-code-best-practices] strategy — pass/fail checks for non-code work
  What: The "give Claude something it can run that comes back pass or fail" rule extended to business tasks: a short
  yes/no list (weekly report: is every number also in the source? client emails: each under 150 words?). "Is it
  professional" doesn't qualify (no clean yes/no). End with "before you show me, mark each line pass or fail, with the
  evidence." Entry is code-centric; add the non-code checklist form.
  Evidence: [03:54]-[04:22].  Confidence: high (consistent with docs)

- [KNOWN strat-writer-reviewer-simplify-pass] strategy — second session as independent reviewer
  What: Docs frame: "A second session is also the easiest independent reviewer you can get" (one writes the rate limiter,
  another reviews it without having watched; same idea as /code-review). Non-dev version: second read of a proposal.
  Evidence: [04:22]-[04:33], f_00027.  Confidence: high

- [KNOWN strat-lean-claude-md-agents-import] strategy — small CLAUDE.md as a map, one fact in one place
  What: Docs: under 200 lines; caps make Claude over-apply. For a business: a few lines, then one small file per facet
  (voice, audience, offer) that Claude opens only when relevant; keep each fact (e.g. a price) in exactly one file or
  Claude will confidently use the stale copy.
  Evidence: [04:44]-[05:35], f_00028 (memory docs: size/structure/consistency).  Confidence: high

- [UPDATE feat-memory-claude-md] feature — auto memory toggle details
  What: Auto memory on by default in local sessions; `/memory` shows what it saved, delete entries, or toggle it; the
  toggle writes `autoMemoryEnabled` to ~/.claude/settings.json. Docs frame: sessions in a self-hosted environment
  (outside Claude Tag) run with auto memory off by default, and the toggle does not turn it back on in background
  sessions. Add the setting key + exceptions to the entry.
  Evidence: [05:35]-[05:50], f_00030, f_00031 (/memory command row).  Confidence: high (on screen)

- [UPDATE feat-skills] feature — writing skills; no restart needed
  What: A skill needs three things: what the job is + WHEN to use it (that is what triggers loading), how you do it
  including the step you always forget (often the most useful line), and what done looks like. Better: after a job
  finally works, "turn what we just did into a skill" (demo writes .claude/skills/client-report/SKILL.md). New skills
  are picked up in the same session (no restart) and show in the / list. Feed each fix back into the skill.
  Evidence: [06:05]-[07:18], f_00033, f_00034.  Confidence: high. (Skill-from-real-run already in skill-anthropic-skill-creator; add the no-restart note.)

- [UPDATE feat-effort-levels] feature — effort by how in-the-loop you are; "build on low, verify on high"
  What: Thariq Shihipar (Claude Code, Anthropic): effort "depends a lot on how in the loop I want to be". Low = fast
  back-and-forth where you check each answer; medium = default everyday work with a clear goal; high = when something
  is easy to miss (bug in code you didn't write); max = hard problems Claude works through without you, can overthink.
  Creator's heuristic: higher effort also makes more guesses on your behalf, so build on low, verify on high.
  Evidence: [07:20]-[08:12], f_00035 (Low/Medium/High/Max slider).  Confidence: med (heuristic is the creator's, quote attributed)

- [KNOWN strat-prompt-cache-friendly-sessions] strategy — every message resends the chat; after a long break it is re-read at full price; /clear when switching tasks
  Evidence: [08:12]-[08:23], f_00036 (/clear docs).  Confidence: high

- [KNOWN feat-code-review] feature — /code-review syntax on screen: `[low|medium|high|xhigh|max|ultra] [--fix] [--comment] [--max-findings n|all|default] [pr#|branch|path]`; ultra needs v2.1.257+.
  Evidence: f_00036.  Confidence: high

## Outdated / superseded claims
- Role prompts ("world-class copywriter with 20 years...") + long numbered step lists = old habit (docs: "What you can stop doing").
- "End every prompt with check your work" - outdated for Opus 5+.
- Giant CLAUDE.md with IMPORTANT/NEVER in caps - outdated.
- "#" hotkey to write memories to CLAUDE.md -> replaced by auto memory (claude.dev blog frame f_00029).

## Notable quotes
- "Talk to Claude the way you would a coworker. There's no secret to prompting." — Boris Cherny, quoted [00:33]
