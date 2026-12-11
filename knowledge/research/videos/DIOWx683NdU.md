# "How to run Claude, Codex and Gemini as one team (feat. T3 Code)" (Korean video) — Heodeu AI (2026-12-08, 13:31, 59,790 views) — https://www.youtube.com/watch?v=DIOWx683NdU
Trust: practitioner (Korean creator who pays for ChatGPT, Gemini and Claude; real working screens; uploaded Korean
captions). Signal 3/5: five concrete orchestration patterns with real prompts and one skill shown. Model preferences
are subjective; no measurements beyond "faster, more tokens". Prompts and the skill's full text are on
https://hyunseob.me/orchestration (not fetched).

Tool and model names (from screen): **T3 Code** (pingdotgg/t3code, t3.codes); agents Claude Code, Codex, Antigravity
(Google). Models: Gemini **"Neon"** ("4 Neon High", the author's main model), **GPT-6.2-Astra**, **GPT-6.2-Sol**
("6.2 Sol Extra High"), **Opus 5.5 High**; Fable mentioned ("Fable 5.1" in speech, usage bar "Weekly · Fable").
Compared tools: **Herdr**, **Orca**.

## Items
- [NEW] tool — T3 Code (pingdotgg/t3code)
  What: Free, open-source (MIT) desktop "control plane" that runs Claude Code, Codex and Antigravity in one UI. Its own
  research result adds Grok Build, OpenCode, Pi and ACP agents. Windows supported. Features shown: threads (switch the
  provider/model inside a thread), `@` to mention other threads, `$` skills and `/` commands, subagents of any provider
  visible side by side, one panel with remaining usage per provider (Codex weekly 87% left, Claude weekly 31%, Fable
  weekly 21%, Antigravity "Claude and GPT models" 5-hour...), approve/diff/PR/CI in one screen, managed remote
  connection free for up to 3 hosts. tool-orca lists t3code (about 96k stars) only as a similar-niche note.
  Evidence: [02:58]-[04:09], f_00005-f_00009, f_00034. Confidence: high (on screen); stars and remote-host claim unverified.
  Proposed entry: id=tool-t3-code, status watch, tags a:coding a:meta o:claude-code t:subagent t:model-selection,
  keywords_ko [T3 Code, T-three Code, multi-agent, Codex, Gemini, Antigravity, control plane, remaining usage],
  summary "Free MIT app running Claude Code, Codex, Antigravity (and more) in one thread UI; switch models mid-thread,
  cross-provider subagents, per-provider usage meter."

- [NEW] strategy — Multi-model orchestration: one lead agent delegates to other vendors' models (5 patterns)
  What: Orchestration means one AI calling another inside one workflow, not you hopping between chat windows. Patterns:
  1. **Good-listener lead, strong-executor worker**: the lead (Gemini Neon) understands intent well and writes the brief;
     the worker (GPT-6.2-Astra subagent) is strong but literal and frustrating to talk to directly. Prompt ends "...
     hand the implementation to GPT-6.2-Astra". The lead summarises the result, so you don't open the subagent. Seen: the worker
     added features not asked for [04:13]-[05:52], f_00010-f_00014.
  2. **Meta-prompting handoff**: "Don't create the threads yet, write the prompts first", then spawn new threads with
     different models. The X post went to GPT 6.2 Sol Extra High, the Shorts script to Opus 5.5 High, prompts carried
     over with no copy-paste [05:55]-[07:24], f_00015-f_00018.
  3. **Builder != reviewer, different model, parallel lenses**: "Not the model that made index.html: launch three
     GPT-6.2-Astra subagents at once, each reviewing separately for 1) real bugs/exception handling, 2) mobile
     layout/usability, 3) AI-looking awkward copy/design; merge the results into one table" [07:27]-[08:25],
     f_00019-f_00023.
  4. **Parallel non-overlapping work**: "finish all of it as fast as possible, spawning subagents in parallel". It split
     by file ownership into 4 agents (Frontend Fix Engineer, Brand Asset Designer, Docs and Deploy Engineer, QA
     Verification Engineer). Without a model named, it defaulted to the lead's model (Neon High). Faster, more tokens;
     the author uses it rarely [08:26]-[09:22], f_00024-f_00027.
  5. **Codify a recurring delegation as a skill** (see codex-research) [09:24]-[11:08].
  When it beats one model: models differ in strengths (Korean prose, coding, art/motion); you hold 2-3 subscriptions
  and want to use idle quota; heavy reading should be isolated from the main context. When not: splitting work or
  handing off context that doesn't need it burns tokens fast [12:20]-[12:46].
  Evidence: as cited. Confidence: med (no measurements)
  Proposed entry: id=strat-multi-vendor-orchestration, tags a:coding a:meta a:planning o:claude-code t:subagent
  t:model-selection t:prompting, keywords_ko [orchestration, multi-model, Claude Codex Gemini, model division of labor, leftover tokens,
  cross-review, meta-prompting, delegation], summary "Lead model briefs other vendors' models: implement, meta-prompt handoff,
  cross-model parallel review, file-split parallel work, delegation skills; use for strengths and idle quota."

- [NEW] skill — codex-research (author's own; text at hyunseob.me/orchestration)
  What: A routing skill so deep research or large local exploration (for example reading all past agent conversations)
  is always done by a Codex-provider model in an isolated session or subagent, so "exploration debris" doesn't pollute
  the main conversation. Rules seen (f_00032):
  - Already a delegated Codex (delegate_task / codex exec child): do the scoped research and never re-delegate.
  - Main agent is Codex: isolate the research in a host subagent (spawn_agent) keeping the model and reasoning
    strength, and return only a cleaned result.
  - Received by Claude/Gemini: package context + question and delegate to Codex. Default is the newest available Sol
    model (`gpt-<ver>-sol`) at reasoning `ultra`. Pick the model ID from the live model list each time, never hardcode
    it. Hand-off follows `delegation.md`.
  - Ask the user before changing defaults; never silently fall back to another model or path.
  - No multiple research agents by default.
  - Treat the user's expected conclusion as a hypothesis and look for counter-evidence.
  Demo: "compare T3 Code, Herdr, Orca" -> auto-invoked -> Codex (gpt-6.2-sol, ultra) about 1m44s -> lead summarised.
  Why: when the main agent reads masses of material, its context mixes with the request and coherence drops, and
  tokens are wasted.
  Evidence: [09:24]-[11:08], f_00029-f_00034. Confidence: high (skill text on screen)
  Proposed entry: id=skill-codex-research, status watch, tags a:research a:meta o:claude-code t:skill t:subagent
  t:context-management t:model-selection, keywords_ko [Codex research, research delegation, delegated fact-finding, context isolation, cross-vendor],
  summary "Routing skill: deep research always goes to an isolated Codex (latest Sol, ultra) agent; rules per receiving
  agent, no hardcoded model IDs, no silent fallback."

- [UPDATE strat-cross-model-review-codex] strategy — parallel multi-lens cross-model review for UI work
  What: Add the variant: spawn N reviewers of another vendor's model at once, one lens each (bugs/exceptions, mobile
  layout/usability, AI-looking copy/design), merged into one prioritised table, then fix. It is not only for diffs and
  plans. Also an orchestrator UI (T3 Code) makes this possible without scripting `codex exec`.
  Evidence: [07:27]-[08:25], f_00020-f_00023. Confidence: med

- [NEW] anti-pattern — Role-play multi-agent org charts (CEO/CTO/PM agents) for one job
  What: The author clarifies his earlier "don't use multi-agent" video. The bad version is forcing a company
  structure onto the sequential stages of one job; the hand-offs leak context and quality drops. Example given:
  Paperclip. Good orchestration splits by model strength or independent work. Contrast with tool-bmad-method
  (persona-based), which fits only when its artefacts carry the context.
  Evidence: [11:15]-[12:18]. Confidence: med (opinion; earlier video youtu.be/O_hDTzkByG0)
  Proposed entry: id=anti-roleplay-agent-org-chart (or fold into strat-anthropic-agent-and-tool-design Notes), tags
  a:meta a:planning t:subagent, keywords_ko [role-play, multi-agent, CEO agent, company structure, Paperclip],
  summary "Don't split one job's stages into CEO/CTO-style role agents; context leaks at each hand-off. Split by model
  strength or truly independent tasks."

- [UPDATE tool-orca] tool — positioning vs T3 Code and Herdr
  What: The delegated research (Dec 2026, from HN/Reddit/GitHub) says all three are free open-source multi-agent
  control planes that differ by unit of work. **T3 Code**: conversation thread / approval / PR. **Herdr**: terminal
  session, state detection, remote reattach. **Orca**: per-task git worktree plus integrated review
  (browser/diff/editor). Agent subscriptions, APIs and remote compute cost extra. Add Herdr as an alternative
  (repo/URL not shown, name only).
  Evidence: [10:10]-[11:06], f_00034. Confidence: med (AI-generated research summary)

- [KNOWN feat-subagents] isolate heavy reading in a subagent so only a summary returns. Covered; codex-research adds the
  cross-vendor routing.
- [KNOWN strat-anthropic-agent-and-tool-design] orchestrator-workers with full briefs; pattern 1 is a cross-vendor instance.
- [KNOWN strat-layout-contract-file-ownership] pattern 4 split work by file ownership to avoid conflicts.
- [KNOWN tool-cc-switch] other multi-agent provider managers exist; T3 Code differs by running agents rather than switching configs.
- [NEW-minor] model guidance (non-Claude, the author's opinion): Gemini "Neon" is the best at following intent (his main
  model, always short of quota); GPT-6.2-Astra is a strong executor that needs a good brief; GPT-6.2-Sol (Extra High /
  ultra) is used for research and X copy; Opus 5.5 High for script writing. Hot models change fast ("GPT-6 Astra ->
  Fable 5.1 -> Neon"). The ontology has no non-Claude model entries; record inside strat-multi-vendor-orchestration only.
  Evidence: [01:39]-[02:14], [05:30]-[05:52], f_00017-f_00018. Confidence: low

## Outdated / superseded claims
- "Multi-agent doesn't help" (the author's previous video) is narrowed to role-play org charts. Cross-model delegation
  and review are recommended.
- Copy-pasting AI-written prompts between chat windows is superseded by in-app thread handoff (T3 Code `@` threads).

## Notable quotes (<=15 words each, at most 2)
- "the model that understands you well ... hands the work to the model that works well" [12:02]
- "if you split things that don't need splitting ... tokens will inevitably burn fast" [12:27]
