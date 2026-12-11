# Machine Trust — CJ Avilla, Anthropic — AI Engineer (uploaded 2026-12-06; talk given 2026-11-10 at AIE Code Summit SF, Workshop Room 2; 26:12, 16,467 views) — https://www.youtube.com/watch?v=_uyN-ie7L9g
Trust: official Anthropic (conference talk by an Anthropic engineer). Signal 4/5: a clear, reusable framework plus
concrete product knobs (Managed Agents tool-policy types, inference hooks, OTEL, a quickstart repo, a /claude-api
sub-command) shown on slides. Minus 1: aimed at teams building on Claude Managed Agents (CMA), not at Claude Code
users directly; no numbers; several features only named, not demoed. Transcript writes "Cloud Managed Agents" /
"cloud platform" / "Cloud API skill" = Claude Managed Agents / Claude platform / claude-api skill (fixed from slides).
"OpenShield" in the transcript = NVIDIA OpenShell (slide f_00026).

Extra frames grabbed (slides missed by scene detection): extra/_uyN-ie7L9g/t920.jpg ("Six settings" table),
t1180.jpg (tool-policy types), t1195.jpg (online vs offline checks), t1295.jpg (read every session).

## Items
- [NEW] strategy — Four-layer agent trust framework: Model -> Bound -> Watch -> Respond, bounds grow or shrink on evidence
  What: Model = "can it do the job, and is it on your side?" (capability is jagged, alignment, safeguards). Bound = "who
  is it, and what's the most it can do?". Watch = "should this call run? did the session stay in bounds?". Respond =
  "can we stop it, and change the bounds?". Watch and Respond feed evidence back to Bound (grow or shrink). Motivation:
  agents now do more than you can check (reviewing every PR no longer scales), so replace supervision with
  institutions-style checks. Six failure modes to design against: prompt injection, stolen credentials, data
  exfiltration, overreach, excess permissions, no record. Worked threat example: a supplier PDF with a hidden line tells
  an invoice agent to scan env vars and exfil keys through an allowed domain; the agent works around errors.
  Evidence: [06:00]-[07:20] f_00009/f_00010; [10:48] f_00016 ("Four layers"); [13:30] f_00019. Confidence: high
  Proposed entry: id=strat-agent-trust-four-layers, tags a:security a:ai-engineering a:automation o:claude-code
  o:claude-api t:permissions t:hooks t:verification, keywords_ko [agent trust, permission design, agent security, delegation, monitoring,
  prompt injection, blast radius], summary "Trust agents via 4 layers - model, bound, watch, respond - and grow or shrink each
  agent's permissions from evidence (Anthropic, AIE Nov 2026)."

- [NEW] strategy — "Design for appropriate trust, not greater trust": six settings from too open to too tight
  What: Slide table (Lee & See 2004 quote). Over-trust / Appropriate / Under-trust:
  MCP tools: every tool always allowed / **reads run, writes ask** / ask on every read.
  Network: open / **only the hosts it needs** / none.
  Credentials: your own key / **a narrow key for its own hosts** / none, you paste results.
  Untrusted input: one agent reads and acts / **one reads, another acts** / it reads nothing.
  Memory: read and write / **read only** / none.
  Budget: no cap / **sized to the run** / too small to finish.
  Claude Code transfer: permissions allow Read/Grep/Glob and read-only MCP tools, `ask` for writes and posting tools;
  sandbox network allowlist; per-project scoped tokens instead of your personal key; a subagent with no write/exec
  tools reads untrusted web/PDF/email content and returns a summary to the acting agent (quarantine pattern);
  cost/turn limits per run (`--max-turns`, budget caps). Under-trust is also a failure (agent never gets off the ground).
  Evidence: [14:21]-[15:35] f_00021, extra/_uyN-ie7L9g/t920.jpg. Confidence: high (slide text)
  Proposed entry: id=strat-appropriate-trust-six-settings, tags a:security a:meta o:claude-code t:permissions
  t:subagent t:mcp, keywords_ko [appropriate trust, least privilege, permission settings, allow reads confirm writes, network restriction, untrusted input,
  budget limit], summary "Per agent set 6 knobs to 'appropriate': reads run/writes ask, needed hosts only, narrow key, reader
  separate from actor, read-only memory, budget sized to run."

- [NEW] strategy — Base policy + human-signed ceiling + per-session policy that grows/shrinks (promote on use, shrink on disuse)
  What: Base = minimum any agent needs; ceiling = human-signed max for a kind of agent ("Sign: one ceiling per kind of
  agent"); session policies start at base, agents request access and grow up to but never past the ceiling ("Prove:
  every policy stays under it"). Promote what is requested repeatedly into that agent's policy; remove what was not used
  (example: GitHub access unused for two weeks -> shrink to base). Changes are "a diff a person reads". Example rule on
  slide: "50 sessions checked, none needed a person: ask -> auto; one session needs a person: auto -> ask".
  Claude Code transfer: managed/user settings deny rules = ceiling; project `.claude/settings.json` allow list = base;
  periodically promote frequently approved read-only commands (fewer-permission-prompts skill) and prune stale allows;
  review permission changes as a git diff; demote a tool back to `ask` after one bad session.
  Evidence: [16:30]-[18:45] f_00023-f_00026 (slide "Change the bounds on use and a clean record"). Confidence: high
  Proposed entry: id=strat-permission-base-ceiling-grow-shrink, tags a:security a:meta a:automation o:claude-code
  t:permissions t:hooks, keywords_ko [permission ceiling, default permissions, permission escalation, permission reduction, allowlist management, evidence-based permissions],
  summary "Give each kind of agent a base and a human-signed ceiling; promote permissions after clean sessions, shrink
  unused ones, review changes as a diff."

- [UPDATE strat-permission-allowlist-sandbox-yolo] anti-pattern — "Asking users to click allow doesn't work"
  What: Anthropic speaker's position: per-call click-to-allow does not work; use auto mode or another automated
  approver for tool calls (Watch layer). Add as official-voice evidence for auto mode + allowlists over prompt fatigue,
  and note the inverse rule (an auto-approved tool goes back to ask after an incident).
  Evidence: [19:22]-[19:44] f_00027. Confidence: high

- [NEW] strategy — Online vs offline checks; audit every session against its policy with a checker agent
  What: Online checks can block the call: a probe on what the agent reads, a classifier on what it does; run it, deny it,
  or pause for a person. Offline checks catch it afterward: rules compare each call to what you granted, a checker agent
  reads the whole session, a ranked list goes to a person. Pipeline "Describe (policy: the job, base, ceiling) -> Flag
  (code compares each call to grants) -> Read (Claude reads every session) -> Act (a person reads the escalated
  sessions)". Works for CMA sessions and Agent SDK exports; same pattern for your own transcripts. Offline findings feed
  the grow/shrink loop (lower the ceiling).
  Claude Code transfer: PreToolUse hooks/auto mode = online; a scheduled headless job that has a subagent read recent
  transcripts (~/.claude/projects/*.jsonl) against the project's stated policy and ranks anomalies = offline.
  Evidence: [19:44]-[20:06], [21:32]-[22:40] extra t1195.jpg, t1295.jpg, f_00030. Cookbook:
  https://platform.claude.com/cookbook/managed-agents-cma-agent-security-review (from description). Confidence: high
  Proposed entry: id=strat-offline-session-audit, tags a:security a:code-review a:automation o:claude-code t:verification
  t:subagent t:headless, keywords_ko [session audit, post-hoc check, log review, policy violation detection, agent monitoring, transcript review],
  summary "Besides live checks, have a checker agent read every finished session against its policy and send a ranked
  list of violations to a human."

- [NEW] feature — Claude Managed Agents (CMA) trust knobs
  What: Hosted, stateful agent sessions (all sessions/events inspectable). Shown/claimed knobs: tool policy per tool
  `"type": "always_ask" | "auto" | "always_allow"` ("Ask every time / Check, then run / Just run"); with always_ask the
  session pauses until your code replies `"result": "allow" | "deny"` (build your own classifier); credential vault keeps
  API keys out of the agent loop and sandbox, injected at the egress point ("a hijacked agent can use the tools you gave
  it, reach the hosts you allowed" - but not steal the key); MCP tunnels so MCP traffic avoids the public internet;
  self-hosted sandboxes; interrupt complex multi-agent flows and resume where they left off; "Interrupt pauses the
  session, doesn't undo anything"; Revoke = rotate key, archive session; Narrow = fewer hosts, tools, keys next time.
  Inference hooks are not available for CMA yet (as of the talk).
  Evidence: [15:35]-[16:30] f_00022; [20:52]-[21:30] f_00029; extra t1180.jpg; [23:27]-[24:56] f_00033-f_00034.
  Confidence: med-high (slides; not demoed)
  Proposed entry: id=feat-claude-managed-agents, tags a:ai-engineering a:security a:automation o:claude-api t:permissions
  t:subagent, keywords_ko [managed agents, hosted agents, tool policy, key storage, sandbox, agent infrastructure],
  summary "Anthropic-hosted stateful agents: per-tool always_ask/auto/always_allow, your code approves paused calls,
  key vault injected at egress, MCP tunnels, self-hosted sandboxes."

- [NEW] feature — Inference hooks (Claude Enterprise)
  What: For every request, Anthropic calls your server (webhook) before the model runs and before Claude's tools run;
  you answer `"action": "allow" | "deny"`. Use case: a finance company blocking credit-card numbers from reaching the
  model. Runs in addition to Anthropic's own online probes/classifiers.
  Evidence: [20:07]-[20:56] f_00028/f_00029. Confidence: med (named product, no docs shown)
  Proposed entry: id=feat-inference-hooks-enterprise, tags a:security a:compliance o:claude-enterprise t:hooks
  t:permissions, keywords_ko [inference hooks, enterprise, webhook inspection, data leak prevention, DLP, request blocking], summary "Claude Enterprise
  webhook on every request before the model and tools run; your server returns allow/deny (e.g. block card numbers)."

- [NEW] tool — OpenShell policy quickstart (anthropics/claude-quickstarts)
  What: Reference implementation of base/ceiling policies on NVIDIA OpenShell + CMA. Path on slide:
  `anthropics/claude-quickstarts` -> `managed-agents/self-hosted-sandboxes/openshell-policy`. Policies are YAML: allowed
  domains, paths, HTTP methods, executables, plus a description of what the agent should do. Ships a Docker image to
  experiment, with detailed logging. Steps: Sign (one ceiling per kind of agent), Prove (every policy stays under it),
  Promote and shrink (as a diff a person reads).
  Evidence: [16:40]-[19:05] f_00026. Confidence: high (repo path on slide; not verified online)
  Proposed entry: id=tool-openshell-policy-quickstart, tags a:security a:ai-engineering a:devops o:claude-api
  t:permissions t:sandbox, keywords_ko [OpenShell, sandbox policy, policy YAML, permission ceiling, quickstart], summary "Anthropic quickstart:
  YAML base/ceiling policies (domains, paths, methods, executables) for Managed Agents on NVIDIA OpenShell, Docker demo."

- [NEW] feature — OpenTelemetry (OTEL) export of agent traces from the Claude dashboard
  What: "Released since AIE New York": in the Claude dashboard set an OTEL destination and get traces (session, model
  calls, tool calls) following the GenAI semantic conventions into Sentry or any OTEL tool; set alerts on unexpected
  behavior. ("Send its traces to the tools you already use".) Claude Code itself also has OTel export (not in the talk);
  ontology only mentions OTel inside feat-headless-agent-sdk.
  Evidence: [22:43]-[23:16] f_00031/f_00032. Confidence: med (scope - CMA vs all API - not stated precisely)
  Proposed entry: id=feat-otel-agent-traces, tags a:devops a:security a:monitoring o:claude-api o:claude-code t:observability,
  keywords_ko [OpenTelemetry, trace, monitoring, observability, alerts, Sentry], summary "Send Claude agent traces (model/tool
  calls, GenAI OTEL conventions) to Sentry or any OTEL backend from the dashboard and alert on anomalies."

- [UPDATE skill-anthropic-claude-api] skill — `/claude-api managed-agents-secure`
  What: "Check your agent with one command": in Claude Code run `/claude-api managed-agents-secure`; it reads your
  Managed Agents setup/sessions and produces a security report. Add this sub-command to the entry.
  Evidence: [25:00]-[25:30] f_00035. Confidence: high (on slide)

- [NEW] strategy — Respond: minimize blast radius by stopping early, revoking, narrowing (walls not one shared key)
  What: "No walls: one shared key, an open network" vs "walls and an early stop: a narrow key, few hosts, stopped
  mid-run". Have a way to interrupt everything, revoke keys, and have a human sign a narrower ceiling (e.g. cut all
  network access) applied to all agents at once. Claude Code transfer: separate, scoped tokens per project/agent,
  no personal admin token in env; know how to kill background/cloud sessions; keep a deny-all-network fallback setting.
  Could be folded into strat-agent-trust-four-layers.
  Evidence: [23:27]-[24:56] f_00033/f_00034. Confidence: high
  Proposed entry: fold into strat-agent-trust-four-layers (Respond section).

- [KNOWN model-claude-fable-5-2] model — speaker: "Fable 5.2 came out yesterday" (talk Nov 10; ontology says Nov 9 2026). Consistent.
- [KNOWN model-claude-opus-5-5] model — capability is jagged: trust Opus 5.5 to rewrite a codebase in Rust, not to write
  stand-up jokes; match the task to proven ability ("give tokens jobs"). Generic. Evidence [12:47]-[13:30].

## Outdated / superseded claims
- Per-call "click Allow" approval as the main safety mechanism: speaker says it does not work; use auto/automated
  approvers plus offline audits (consistent with ontology's deprecation of skip-permissions and default auto mode).
- "Trust but verify" via human review of every PR/step: presented as no longer scaling; replace with bounded policies
  and sampled/automated session review.

## Notable quotes (<=15 words each, at most 2)
- "Design for appropriate trust, not greater trust." (Lee and See 2004, on slide [14:41])
- "Asking users to click allow doesn't work" [19:24]
