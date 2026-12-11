# Stop Prompting, Start Delegating — Ross Cefalu & Dex Horthy, Factory — AI Engineer (uploaded 2026-12-04, recorded 2026-11-10 AIE Code Summit "Workshops in Factory" Workshop Room 4; 1:01:25, 56,576 views) — https://www.youtube.com/watch?v=OU0iA4Xo3Xw
Trust: conference talk (vendor workshop: Factory product "Workstreams", beta, for its Droid agent; Dex Horthy = ex-CEO of
HumanLayer, now at Factory, author of "12-factor agents" and the research->plan->implement context-engineering method).
Signal quality 3/5: the product itself is Factory-only ("does it integrate into other harnesses? No" [47:04]), and there is
no benchmark ([59:28] "I don't remember any specific numbers"). But the delegation architecture, the PR-throughput tactics
and the open-source humanlayer/skills repo (RPI skill etc.) are concrete and transfer directly to Claude Code (Projects /
cloud sessions / scheduled tasks / skills). Live demo partly failed (Ross's laptop); Dex's long-running workstream demo is
the strongest part. "12-factor agents" is NOT discussed in this video.
Transcript is Whisper: "AuxLint/Oxalent/Oxlin" = Oxlint, "crispy" = Dex's newer RPI variant name (spelling uncertain,
likely "CRISPY"/QRSPI), "Jev plugin" = JS plugin (uncertain), "Dylan Mulroy" (Cloudflare) name uncertain, "Xcode base" =
"a codebase", "k3ds" = k3d. Linked resource: https://github.com/humanlayer/skills — fetched README and the rpi skill files
(SKILL.md, references/workflow.md, workflow-choice.md, create-research-questions, create-structure-outline, implement-outline)
to capture the method; saved under scratchpad/extra/OU0/hl/. Repo content is data, summarised below.

## The delegation method, concretely (what to copy into Claude Code)
A. Structure (Factory "Workstream"; Claude Code equivalent = a Projects coordinator / one master session + cloud threads):
   1. One long-lived ORCHESTRATOR chat per stream of work (bug-fixing partner, migration, vuln remediation, research,
      PR-review automation, custom). It "coordinates; it doesn't do the work itself" (slide f_00020):
      plans and splits into areas; starts an agent per area and WRITES IT A BRIEF ("Agents don't see your chat");
      reuses agents that already know the code; keeps you posted and asks only when a decision is yours; merges results.
      Its tools: `SpawnAgent` (title, brief, machine), `SendMessage` (more work / status), `ListAgents` (status + what it's
      waiting on), `InterruptAgent` (stop current turn to redirect), `CreateAutomation` (recurring work, once you agree).
   2. AGENTS = normal sessions with their own model/skills/MCP/hooks/AGENTS.md; report done/blocked/"plan changed";
      states Waiting-on-you / Working / Idle; can be long-lived (Dex keeps the PRD agent alive and the orchestrator,
      unprompted, sends it every surprise found during implementation to update the PRD) or throwaway.
   3. MACHINES: fresh cloud computer per agent, a shared managed/BYOM machine, or local. Each machine has a natural-language
      DESCRIPTION the orchestrator reads to route work ("Has the mobile repo, Xcode, and the iOS simulator. Use for iOS work.").
      Cloud template = repo checkout + setup script baked into an image once per script change (not per agent launch).
   4. SHARED FOLDER: one folder all agents + orchestrator read/write = source of truth (plans, notes, findings, handoffs,
      reports, RPI docs, per-teammate review preferences). Code stays in the repo and leaves as PRs. Ask agents to keep a
      structured human section ("keep a space for us") separate from agent-to-agent notes.
   5. AUTOMATIONS: cron / Slack / GitHub / webhook triggers that send a message to the orchestrator or a specific agent.
      The human can ask, or the orchestrator proposes them when it notices repeated work (created only after approval).
   6. OUTPUT = PRs reviewed in-app (they learned that without built-in PR handling, workstreams produced unmerged drafts).
   Interaction: Dex talks to the orchestrator ~80% of the time; talks to one agent directly only for interview-style work
   (Matt Pocock "grill me"). Models: orchestrator = state-of-the-art, cascade to cheaper models as work gets simpler.
   Goal-setting: chat with the orchestrator, give direction + guardrails, be LESS prescriptive about how ("the less I say up
   front ... the most interesting results") unless you know the answer. Involvement levels: Autonomous / Check in on plans /
   Work with me (f_00015).
B. Per-feature method (Dex): RPI documents in the shared folder: research -> PRD (shared with team for comments) ->
   technical design (DB tables, ordering) -> slices (vertical PRs) -> implement; ~20k-LOC feature, 22 merged PRs over ~2 weeks,
   "a lot of planning up front". Codified in the open-source `rpi` skill (details in items).
C. Throughput control: WIP limit of 2 open PRs ("stop thrashing all the review bots"), drafts promoted into open slots,
   a 15-minute merge automation, review made human-readable (walkthrough, semantic diff, validation video), and repeated
   review comments turned into skills and lint rules so "we never have to say the same thing twice".

## Items
- [UPDATE strat-research-plan-implement-fic] strategy — RPI 2026: questions -> research -> (design discussion | PRD -> TDD | TDD) -> outline -> implement, one fresh context per phase
  What: Current HumanLayer `rpi` skill replaces the 2025 research/plan/implement commands. Phases: research QUESTIONS (2-7
  neutral, current-state questions with exact source pointers; the desired change is saved separately in `NN-request-*.md`
  "so research stays objective") -> RESEARCH (facts from live code, subagents codebase-locator / codebase-analyzer /
  codebase-pattern-finder / web-search-researcher) -> one of 4 flows: design discussion (product+tech choices, few clear
  options), PRD then TDD (larger feature, open product questions), TDD only (fixes/refactors), research only -> optional
  STRUCTURE OUTLINE (ordered vertical-slice phases, each with result, change outline, tests, automated vs manual
  verification) -> IMPLEMENT via `outline-implementer-agent` one phase at a time, ticking checks, pausing for manual checks.
  Precedence on conflict: outline > TDD > PRD > design discussion > research > request. Docs in
  `.agents/artifacts/<branch>/NN-<type>-<desc>.md` with `repos:` (identifier+sha) frontmatter; authors recommend NOT
  committing artifacts; every doc is post-edited to be shorter and more visual (prose.md + show-me.md). Each phase ends by
  suggesting the next command with task dir + flow; run it in a new session, after compaction, or here.
  Evidence: [26:19-26:37] "rpi or crispy ... context compaction"; [29:06-30:13] f_00045/f_00046 (repo tree
  github.com/humanlayer/skills/tree/main/plugins/rpi/skills/rpi/references: create-/iterate- research-questions, research,
  design-discussion, prd, tdd, structure-outline, implement-outline, iterate-implementation, subagents, prose.md,
  show-me.md, workflow-choice.md, workflow.md); repo files fetched  Confidence: high (repo text), med (name "crispy")
  Proposed entry: (update) rewrite What with the 2026 phases + "neutral research questions" rule + precedence; keep the
  40-60% context guidance; add source https://github.com/humanlayer/skills; keywords_ko add research questions, design discussion, structure outline

- [NEW] skill — humanlayer `rpi` skill (install line)
  What: `npx skills add humanlayer/skills --skill rpi`; then `/rpi <task>` or a step: `/rpi research how X connects to Y`,
  `/rpi make a PRD`, `/rpi what's next .agents/artifacts/my-change`, `/rpi implement .agents/artifacts/my-change`.
  Description is "Only use when the user explicitly invokes this skill by name" (manual-only). Works in Codex as `$rpi`.
  Evidence: [29:16-30:13] f_00046; repo README  Confidence: high
  Proposed entry: id=skill-humanlayer-rpi, tags a:coding a:planning a:architecture o:codebase t:skill t:subagent
  t:context-management t:planning-mode, keywords_ko [research plan implement, RPI, research questions, PRD, technical design, step-by-step implementation, context engineering],
  summary "HumanLayer /rpi skill: neutral research questions -> research -> design/PRD/TDD -> outline -> phase-by-phase
  implement, docs in .agents/artifacts, fresh context per phase."

- [NEW] skill — humanlayer `show-me` and `visual-pr` (+ repo siblings)
  What: `show-me`: explains the current topic with concise diagrams, code-shape sketches and focused HTML artifacts.
  `visual-pr`: creates/updates a PR with a concise visual outline for reviewers (RPI hands off to it after implementation).
  Same repo also lists `improve-claude-md` (rewrites CLAUDE.md into `<important if="...">` conditional blocks "to improve
  instruction adherence" — note: conditional scoping, not emphasis; untested vs Anthropic's "delete what Claude can see"
  guidance), `narrow-react-prop-types`, `build-iterated-agentic-loop` (repo-local skill + iterated coding-agent GitHub
  Actions workflow + memory file), `design-control-loop` (interview to design sensor/controller/actuator agent loop, then
  scheduled workflow). Install pattern: `npx skills add humanlayer/skills --skill <name>`.
  Evidence: [29:43-30:13] f_00046 (show-me, visual-pr folders visible); README fetched  Confidence: high (existence), low (quality, not demoed)
  Proposed entry: id=skill-humanlayer-visual-pr (show-me + visual-pr), tags a:code-review a:writing o:github o:diagram
  t:skill t:artifact, keywords_ko [PR description, visual PR, reviewer summary, diagram explanation, show me], summary "HumanLayer skills: /visual-pr
  writes PRs with a visual outline for reviewers; /show-me explains code with diagrams and small HTML artifacts."
  Alternative: skill-visual-explainer (similar HTML explainer). improve-claude-md -> mention under strat-lean-claude-md-agents-import as "watch".

- [NEW] strategy — Orchestrator-led delegation ("workstream" pattern): coordinator never codes, writes briefs, routes by machine description, shares a folder, owns automations
  What: See "The delegation method" A above. Transferable rules: (1) one always-available coordinator per stream of work,
  delegating everything so your messages never interrupt work; (2) every worker gets a written brief (workers don't see your
  chat); (3) reuse warm agents, keep a long-lived spec/PRD agent that absorbs surprises; (4) shared folder = source of
  truth incl. handoffs; (5) machine descriptions route work; (6) coordinator proposes automations for repeated chores;
  (7) give direction + guardrails, not method. In Claude Code: Projects coordinator + threads, or a master Desktop session
  that starts sessions, + a repo-external shared notes dir + scheduled tasks/`/loop`.
  Evidence: [01:33-03:27] f_00004/f_00005; [11:47-18:14] f_00017-f_00025 (Pieces / Orchestrator / Agents / Machines / Shared
  folder slides); [30:56-35:30] f_00047-f_00054 (Dex's diagram: orchestrator, agent1/agent2, shared filesystem, automations
  "on a cron, send a message to $AGENT; webhooks - if a PR review comes in with requested changes, send to $AGENT")
  Confidence: high (architecture), med (transfer to Claude Code is my mapping)
  Proposed entry: id=strat-orchestrator-workstream-delegation, tags a:coding a:automation a:planning o:codebase o:github
  t:subagent t:cloud-session t:scheduling t:context-management, keywords_ko [orchestrator, delegation, workstream, shared folder,
  agent management, long-term project, manager agent], summary "One always-on coordinator per work stream: briefs workers, routes by machine
  description, shared folder as truth, proposes automations; human mostly talks to it." alternatives:
  feat-cloud-sessions-projects, strat-anthropic-agent-and-tool-design, feat-dynamic-workflows.

- [UPDATE feat-cloud-sessions-projects] feature — Independent confirmation of the coordinator/threads design (Factory, Nov 10 2026) + coordinator should not do work
  What: Same architecture as Claude Code Projects (released by Anthropic around the same time). Adds practitioner rules:
  coordinator should "really not be doing any work"; tell it your situation and it propagates context to agents (demo: "I'm on
  screen at a workshop" -> "Slack: nothing gets posted without you"); model cascade SOTA -> cheaper.
  Evidence: [13:30-14:30] f_00019/f_00020; [21:47-22:20]; [35:28-36:07] f_00055  Confidence: med

- [NEW] strategy — PR WIP limit + auto-promote + merge automation for agent swarms
  What: Cap open PRs (Dex: "have two open PRs at any given time, keep an eye on them, update them or merge"), keep the rest
  as drafts and "merge and promote the next draft into an open slot". Merge automation every 15 min over open ready PRs:
  approved + 0 open threads + no failing required checks -> turn on squash auto-merge; stuck "Waiting for status" > 30 min ->
  close and reopen, re-enable auto-merge; anything else -> leave it, list reason in one line; results reported to the
  orchestrator, which promotes the next draft. Tell the worker agent to stop its own 30-min polling so checks don't overlap.
  Why: 10-30 open agent PRs thrash CI and review bots; reviewers drown (37 PRs in one morning [56:00]).
  Claude Code mapping: feat-ship-steward (/steward watches one PR), auto-merge, scheduled task or `/loop 15m`.
  Evidence: [26:37-27:08], [28:29-28:38], [30:25-30:55]; f_00054 (automation text)  Confidence: high
  Proposed entry: id=strat-agent-pr-wip-limit, tags a:code-review a:devops a:automation o:github t:scheduling t:verification,
  keywords_ko [PR limit, concurrent PRs, auto-merge, draft promotion, review bottleneck, merge automation], summary "Agents keep <=2 PRs open, promote drafts
  into free slots, and a 15-min automation auto-merges approved green PRs and unsticks stalled checks."
  (Alternative: fold into feat-ship-steward Notes.)

- [NEW] strategy — Make agent PRs human-readable: walkthrough ordered by layer, semantic diff, visual/video validation
  What: At hundreds of PRs/day, reviewing raw alphabetical diffs fails. Present: product change (what the user experiences) ->
  code architecture (where files were added/modified/removed) -> semantic diff walking each change in reading order
  (DB/schema first, then API, then web app — not alphanumeric); for UI changes always produce a validation artifact (agent
  runs the app, records a video of the change). Principle: "pull as much context/intent out of the human" (interviews, PRDs)
  and "efficiently pull context out of the agent" for review; summaries tell you WHERE to read deeply (core files) — they
  don't replace reading critical code. Real diffs stay real (AI does not re-render code). Cross-ref Boris Cherny (O7DN7V65F4k
  note): ask Claude to attach explanatory artifacts/diagrams to PRs.
  Evidence: [18:14-19:22] f_00026; [39:27-42:00] f_00062-f_00065; [47:52-49:20] f_00074/f_00075  Confidence: high (practice),
  Factory UI itself is product-specific
  Proposed entry: id=strat-human-readable-agent-prs, tags a:code-review o:github o:codebase t:verification t:artifact,
  keywords_ko [PR review, reviewability, walkthrough, semantic-unit diff, verification video, review bottleneck, human-readable], summary "For agent PRs: product
  change, then code map, then diff ordered DB->API->UI, plus a video/screenshot validation; summary points to files to read."
  Tools: skill-humanlayer-visual-pr, skill-visual-explainer.

- [UPDATE strat-compound-engineering-loop] strategy — Review knowledge base -> skills (self-improving review loop)
  What: Ross keeps in the shared folder `code-review/detection-patterns.md` (entries "Seen: <PR + evidence> / Detect: <how to
  spot it> / Fix: <what to do>"), `review-playbook.md`, `review-log.md`, `pr-<n>-review.md`, and a folder per teammate with
  learned preferences and typical mistakes. Every review checks against detection patterns; an automation periodically
  updates the repo's skills from them -> "never have to say the same thing twice". Also a personal review workstream that
  only applies HIS priorities (e.g. perf regressions on any PR touching UI files) on top of generic QA.
  Evidence: [07:36-08:40], [12:41-13:00], [42:00-43:43] f_00066/f_00067 (detection-patterns.md with Seen/Detect/Fix)  Confidence: high
  Proposed entry: (update) add "detection-patterns file (Seen/Detect/Fix) + automation that folds it into skills".

- [UPDATE strat-rule-plus-throwaway-skill-migration] strategy — Mine repeated human review comments into lint rules; ban patterns agents can route around
  What: Automation periodically scans PRs for things humans keep saying -> turn into Oxlint / formatter / linter rules.
  Agents make strict rules cheap: Factory bans `useEffect` entirely by lint rule ("you actually can't add one"); "the lint says
  you can't, and they write it in a better way". Linters "necessary but not sufficient"; AI review catches low-hanging fruit
  and edge cases but not architecture quality (human must stay in touch with the architecture — "lights off" software
  factories fail).
  Evidence: [43:45-46:43] f_00068-f_00071; [47:57-48:19]  Confidence: high (claims), med (effect sizes: none given)
  Proposed entry: (update) add "review-comment mining automation" and the no-useEffect example; keywords_ko add lint rule automation, review comments

- [NEW] tool — Oxlint (Rust-based JS/TS linter) + agent-pattern rule sets
  What: Recommended for any TypeScript repo used with agents ("unreasonable effectiveness"); Factory publishes an open-source
  Oxlint config/rules repo; a Cloudflare principal engineer (name heard as "Dylan Mulroy", uncertain) has a public repo of
  rules against ~100 recurring agent anti-patterns; a JS plugin lets you write a rule in natural language (uncertain).
  Repo names not shown on screen -> look up before adding.
  Evidence: [43:52-45:37] (spelled "O-X-L-I-N-T ... ox as in oxide")  Confidence: med (tool), low (repo names/plugin)
  Proposed entry: id=tool-oxlint, tags a:coding a:code-review o:codebase t:static-analysis, keywords_ko [linter, oxlint,
  TypeScript lint, static analysis, lint rules, agent pattern ban], summary "Fast Rust linter for JS/TS; encode recurring agent mistakes as
  rules so agents self-correct; pairs with rule+skill migrations." alternatives: tool-ast-grep, ESLint.

- [UPDATE strat-parallel-sessions-worktrees] strategy — Why worktrees stop scaling: ports, inter-service wiring, memory, measurement noise -> one cloud sandbox per agent
  What: Worktrees are fine for a few local agents; at 30-50 agents they break: services binding the same ports, wiring URLs
  between services, agents killing each other's processes to free ports, RAM exhaustion (several TS compilers at once),
  and noisy perf measurements. Cloud sandbox per agent from a pre-baked template (setup script baked into an image when
  it changes) avoids all of it; example: a week-long 100k-line Go -> TypeScript rewrite where each agent spins up its own k3d
  Kubernetes cluster to test the whole service stack. Agents also self-partition the repo (each agent owns one area) to avoid
  collisions. Complements Lydia Hallie's "cloud sessions instead of worktrees" with the concrete failure modes.
  Evidence: [51:50-54:44] f_00079-f_00082; [33:12-34:11] f_00052/f_00053 (environment: last built, build duration 7m 6s,
  238 setup lines); [01:00:49-01:01:01]  Confidence: high
  Proposed entry: (update) add "When not (scale > ~5 or services with ports): use cloud sandboxes"; keywords_ko add port conflict, cloud sandbox

- [NEW] strategy — Fragment a giant prompt into small recurring loops (spec-sync automation)
  What: Instead of one huge prompt for a long project, run tiny loops: e.g. once a day compare what's been built with the spec;
  if the spec is out of date tell agents to fix it; if there was a new decision surface it to the human; if the human made a
  decision update the spec. Other loops: hourly "check open PRs, fix merge conflicts"; weekday 9am "summarise open TODO
  comments"; "fix every Sentry alert that comes in". Each loop is a trigger + message to an agent.
  Evidence: [49:53-51:34] f_00076-f_00078; [19:22-20:27] f_00027 (Automations slide: "Every weekday at 9am UTC, summarize the
  open TODO comments in the repo and post the summary here")  Confidence: high
  Proposed entry: id=strat-small-loops-spec-sync, tags a:automation a:planning o:codebase o:github t:scheduling,
  keywords_ko [spec sync, small loop, repetition automation, spec drift, periodic check], summary "Replace one giant prompt with small triggered
  loops: daily spec-vs-code check, PR conflict fixer, TODO digest; humans settle surfaced decisions." alternatives:
  feat-scheduled-tasks-cloud, feat-loop-goal, strat-spec-driven-development-files. (Could also be an UPDATE to
  strat-spec-driven-development-files.)

- [NEW] strategy — Static HTML doc with inline comments exported as XML for the agent
  What: For PRD/design review, have the agent publish the doc as static HTML with a tiny commenting layer: comments stored in
  localStorage (no backend), "copy" puts structured XML on the clipboard, paste back into the agent:
  `<prd-review page="..." reviewer="dex" copied="..."><comment section="Solution > ..." kind="list-item"><target>reloading
  the app</target><body>this sucks</body></comment>...</prd-review>`. Teammates can send their comment blocks too.
  Evidence: [37:53-38:21] f_00059/f_00060 (XML on screen)  Confidence: high
  Proposed entry: id=strat-html-doc-inline-review, tags a:planning a:writing o:web-ui t:artifact t:prompting,
  keywords_ko [document review, inline comments, PRD review, HTML document, feedback loop], summary "Agent publishes a spec as static HTML with
  localStorage comments; reviewers copy comments as XML and paste them back as precise, anchored feedback."
  Related: feat-artifacts (claude.ai artifacts have native comments — prefer those when available).

- [KNOWN skill-pocock-grill-me] skill — Talk directly to one agent for "grill me" interviews; otherwise talk to the orchestrator
  Evidence: [34:49-35:01]  Confidence: high

- [KNOWN strat-anthropic-claude-code-best-practices / feat-scheduled-tasks-cloud] strategy — Use cases: core dev partner, vuln discovery & remediation (daily scans, auto-merge simple fixes), migrations (most hands-off, heavy planning + automated validation loops, weeks), automated research (define objective function and hill-climb, e.g. UI perf), AI dev automation (personal PR review)
  What: Migrations "by far the most hands-off use case... run for weeks"; auto-research needs a north-star metric — coherence
  degrades as the objective gets subjective ("make the product better"), which the shared folder mitigates.
  Evidence: [03:30-09:06] f_00006-f_00013; [16:07-17:05]  Confidence: med (vendor claims)

- [KNOWN] measurable claims (vendor, unverified)
  What: one workstream "crank[ed] out 100 PRs in a day" [08:33]; reviewer got 37 PRs one morning [56:03]; Dex: ~2-week stream,
  22 merged + 5 draft + 2 open PRs, feature ~20,000 LOC with "a few thousand" done [26:37-28:12]; 100k-line Go -> TS rewrite
  running ~1 week [53:00]; fan-out 10-40 agents typical [15:44]; Factory's finance lead is the #2 token spender [55:34].
  No benchmark numbers for workstreams vs single agents [59:44-60:08].  Confidence: low (anecdotes)

## Outdated / superseded claims
- One-off prompt -> wait -> review -> repeat ("one task at a time") -> give a goal to an orchestrator that splits work into
  parallel agents and returns PRs/documents (f_00004 "From one task to a stream of work"). [01:33-02:33]
- Factory "Missions" (Jan 2026, long-running agents) -> superseded by Workstreams (Nov 2026). [00:43-01:09]
- 2025 RPI slash commands (research_codebase / create_plan / implement_plan) -> 2026 `rpi` skill with research questions,
  four design flows and outline phases (repo). 
- Git worktrees as the default isolation for many agents -> cloud sandbox per agent beyond a handful / when services bind
  ports. [51:50-54:30]
- Reviewing agent PRs file-by-file in GitHub's alphabetical order -> walkthrough + semantic diff + validation video. [40:43-41:58]

## Notable quotes (<=15 words each, at most 2)
- "It coordinates. It doesn't do the work itself." — Factory slide "The orchestrator" [13:30]
- "linters are necessary but not sufficient" — Dex Horthy [47:57]
