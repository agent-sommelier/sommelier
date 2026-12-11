# Lessons from building agents on the Claude Platform — Claude (official) (2026-11-24, 16:28, 101,934 views) — https://www.youtube.com/watch?v=8Aoq6mJeAXI
Trust: official Anthropic; Jess Yan (PM? lower third says Member of Technical Staff, Claude Managed Agents; description says
Product Manager), Michael Cohen (MTS, Claude Managed Agents), Lance Martin (MTS, Claude Platform). Signal quality 3/5:
authoritative on Claude Managed Agents architecture and roadmap direction, but a conversation with no slides, no
code, no exact API names beyond "Dream API", "outcomes", "Flows". All 11 contact sheets are talking heads/B-roll; no
on-screen information. Description: "Claude Managed Agents and dynamic workflows are in beta; dreaming is a research
preview." Learn more: https://claude.com/platform/api ; product updates on X: @ClaudeDevs.
Naming note: the captions say "Flows"; the description and chapter say "dynamic workflows". Treat "Flows" as the
Managed Agents name for dynamic workflows (uncertain whether it is an official product name).

## Items
- [NEW] feature — Claude Managed Agents (Claude Platform, beta)
  What: A suite of developer APIs/interfaces for building and deploying agents at scale and running them for hours, above
  raw tokens: hosted sandbox (file system + computer for bash/edits), skills, MCP connections with credentials that never
  leak, memory file store, outcomes, multi-agent coordination, prompt caching built in. Launched spring 2026; Anthropic
  built the same infrastructure three times internally (internal productivity, apps, then platform). Fills the gap for
  teams that had the Messages API / Claude Code / Agent SDK but could not run them at scale or for hours.
  Evidence: [00:22-01:50], [02:29-03:18]  Confidence: high
  Proposed entry: id=feat-claude-managed-agents, tags a:ai-engineering a:automation a:architecture o:claude-api
  t:subagent t:memory t:mcp t:skill, keywords_ko [managed agents, managed-type agents, agent platform, hosted agents,
  agent deployment, long-running agents], summary "Claude Managed Agents (beta): hosted APIs for long-running agents - sandbox,
  skills, MCP with sealed credentials, memory store, outcomes, multi-agent workflows; no harness to maintain."
  (Currently only a one-line pointer in feat-headless-agent-sdk.)

- [UPDATE feat-dynamic-workflows] feature — Dynamic workflows ("Flows") in Managed Agents: Claude writes the multi-agent harness at runtime
  What: v1 multi-agent in Managed Agents = one coordinator messaging long-lived agents (basic). Now: let Claude reflect on the
  task and write the code that stitches agents together at runtime - branching, agents in for-loops, parallel fan-out and
  reduce to one output - with right-sized models per sub-task. "Amazing results" on frontier long-horizon tasks. Roadmap:
  users define their own workflows and pass them to Anthropic to run, then hill-climb specific harnesses. Same idea as
  Claude Code's dynamic workflows (ontology entry is Claude-Code-only) - add the platform/API variant.
  Evidence: [04:49-06:50]  Confidence: high (concept), med (name "Flows")
  Proposed entry: (update) feat-dynamic-workflows: add "Also on Claude Managed Agents (beta) - 'Flows'".

- [NEW] feature — Outcomes (Managed Agents primitive) and harness-as-tunable
  What: "Outcomes" let an agent run in a loop until an outcome/objective is satisfied. Usually tunes prompts or a small part
  of the task, but combined with Flows the harness itself becomes an affordance Claude can modify in a loop to satisfy the
  objective. Framing: outcome optimization (good -> better -> best) and team construction/task decomposition are one
  concept, not two.
  Evidence: [06:50-08:13]  Confidence: med (no API shown)
  Proposed entry: fold into feat-claude-managed-agents ("outcomes") + mention in feat-loop-goal as the platform analogue of `/goal`.

- [NEW] strategy — Let the model pick sub-agent models / define its own harness per task (cost control)
  What: Teams start on the top model in development, then at scale delegate: most capable model as coordinator over a roster
  of cheaper models; letting Claude decide which model each subagent uses, based on task shape, is "a really powerful
  general paradigm". Budgeting and cost optimization are planned as built-in Managed Agents primitives for long-running
  async work.
  Evidence: [04:09-04:47], [07:24-07:45]  Confidence: high (direction), low (no shipped feature named)
  Proposed entry: UPDATE strat-model-split-build-vs-polish (add "or let the coordinator choose models per subtask") rather
  than a new entry.

- [NEW] feature — Dreaming / Dream API (research preview): offline memory consolidation
  What: Agents write memories greedily in the hot path (encoding step, via the Managed Agents file store); these are not
  deconflicted with prior memories, so a store built only by encoding becomes "extremely incoherent". Dreaming is an
  independent offline process (e.g. on a cron / every N rounds) that reads prior session logs together with the memory store
  and reconsolidates, deconflicts and corrects memories. Memory store has versioning and an audit trail. Evidence claimed:
  Claude Plays Pokemon on Managed Agents - a wrong memory about a location locked in a trap without dreaming; with dreaming
  enabled it is "very consistently" fixed and progress continues.
  Evidence: [12:27-16:17]  Confidence: high (concept, name "Dream API"), med (eval is anecdotal, no numbers)
  Proposed entry: id=feat-managed-agents-memory-dreaming, tags a:ai-engineering o:claude-api t:memory t:scheduling,
  keywords_ko [dreaming, dream, memory cleanup, memory consolidation, agent memory, memory conflict], summary "Managed Agents memory: agents write
  a versioned file store at runtime; Dream API (research preview) consolidates and fixes memories offline from session logs."

- [NEW] strategy — Two-phase agent memory: encode in the hot path, consolidate offline from logs
  What: General design lesson for any agent memory (also applicable to Claude Code auto memory / MEMORY.md, KB maintenance):
  greedy per-task writes drift and conflict; schedule a separate consolidation pass that compares memory against what
  actually happened (session logs) and rewrites it; keep versions/audit trail so changes are reviewable.
  Evidence: [12:43-13:44], [14:58-15:09]  Confidence: high
  Proposed entry: id=strat-memory-encode-then-consolidate, tags a:ai-engineering a:meta o:knowledge-base o:claude-code
  t:memory t:scheduling, keywords_ko [memory consolidation, memory tidy-up, memory gardening, periodic cleanup], summary "Agents write memory greedily
  per task; add a scheduled consolidation pass over memory + session logs to deconflict and fix it; version every change."
  Relevance to this ontology: the user's own weekly-refresh/gardening of the ontology is the same pattern
  (strat-kb-llm-maintained-wiki, strat-kb-controlled-vocabulary) - cite as official support.

- [UPDATE strat-anthropic-long-running-harness / strat-anthropic-agent-and-tool-design] strategy — "Brains vs hands" split; sandboxes as cattle, not pets
  What: v1 put the whole harness inside a container -> unreliable and slow; containers are ephemeral, and without
  checkpointing state to a DB a crash killed the session. Redesign: the harness (brain) runs outside and delegates to
  sandboxes, MCP servers etc. (hands); sandboxes are checkpointed and restored cheaply on crash/idle. Primitives are
  decoupled so a session may use no sandbox/MCP/skills at all. Lesson for builders: keep agent state outside the execution
  environment and checkpoint it.
  Evidence: [08:13-10:34]  Confidence: high
  Proposed entry: (update) add "brain/hands decoupling + checkpointed disposable sandboxes" to strat-anthropic-long-running-harness.

- [UPDATE strat-anthropic-agent-and-tool-design] strategy — Primitives "fall out" of model capability; keep harness thin
  What: Hard part of building agents is keeping the harness up to date with the model; primitives (sandbox, skills) were added
  because models became good at terminal/bash/edit; the platform aims to absorb "staying on the frontier" so developers
  don't keep reinvesting. Consistent with Lydia Hallie's talk (harness/model take over what humans/scaffolding did).
  Evidence: [01:54-03:48]  Confidence: high

- [NEW, low priority] strategy — Adoption lesson: give every employee a simple agent-building interface
  What: A legal-tech startup gave Managed Agents to all employees (devs and non-devs); within hours people built personal
  "chief of staff" agents. Claim: companies struggling with AI adoption may be deploying the wrong interfaces.
  Evidence: [11:10-12:18]  Confidence: low (single anecdote)
  Proposed entry: none (note only).

- [KNOWN] customer uses: sandbox to host/isolate customer code for app analytics; Managed Agents for memory; for outcomes.
  Evidence: [10:48-11:06]  Confidence: med

## Outdated / superseded claims
- "An agent is just a while loop" / DIY harness kept in sync with each model by the developer -> platform primitives absorb
  this (said half-jokingly, then corrected). [02:15-03:48]
- Single-coordinator message-passing multi-agent (Managed Agents v1) -> runtime-written workflows ("Flows"). [05:06-06:11]
- Harness inside the sandbox container (v1) -> brain/hands split with checkpointed sandboxes. [09:11-10:34]
- Memory with only a runtime write step -> encode + offline dreaming consolidation. [13:19-13:44]

## Notable quotes (<=15 words each, at most 2)
- "treating your infrastructure as cattle, not pets" — Michael Cohen [10:01]
- "you end up with a memory store that's extremely incoherent" — Lance Martin [13:26]
