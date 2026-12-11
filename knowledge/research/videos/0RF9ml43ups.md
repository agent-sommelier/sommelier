# Anthropic Engineer Explains: How to Stop Hitting Claude's Token Limit — Nate Herk | AI Automation (2026-11-22, 12:08, 144,077 views) — https://www.youtube.com/watch?v=0RF9ml43ups
Trust: influencer (practitioner commentary) summarising official Anthropic sources; signal quality 4/5 — the core
claims are traceable to two Anthropic engineering posts shown on screen (Thariq Shihipar, "Lessons from building Claude
Code: Prompt caching is everything", Apr 30 2026; Thariq Shihipar, "The new rules of context engineering for Claude 5
generation models", Jul 24 2026), Claude Code CLAUDE.md docs, a Brad Abrams conference talk and a YC Startup School
interview with Boris Cherny. Title oversells ("Anthropic engineer explains" = creator paraphrasing blog posts). Sponsor
segment (AI OS kit, Skool) skipped.

## Source separation
What the Anthropic people/docs say (as relayed and partly shown on screen):
- Thariq Shihipar (Claude Code team), blog Apr 30 2026 [02:12-03:35, f_00027 article body, f_00036 title]: "At Claude
  Code, we build our entire harness around prompt caching"; high cache-hit rate lowers costs and "helps us create more
  generous rate limits for our subscription plans, so we run alerts on our prompt cache hit rate and declare SEVs if
  they're too low". Section heading on screen: "NEVER ADD OR REMOVE TOOLS MID-SESSION". Example (paraphrased by Nate):
  100k tokens into an Opus chat, switching to Haiku for an easy question costs MORE than letting Opus answer, because
  caches are per model and prefix-matched; the switch re-processes the whole 100k uncached.
- Claude Code docs [04:24]: tools load up front; adding one mid-session can break the cache.
- Brad Abrams (leads product for Claude Platform), conference talk [06:17-06:35, t_380]: Claude Code's cache hit rate
  "usually runs in the 90s"; advice: keep anything Claude isn't using out of context. "Anthropic says one long session
  costs more than the same work spread over multiple short sessions" [06:03] (attributed, no doc shown).
- Thariq, blog Jul 24 2026 [08:17-08:56, f_00069]: "We removed over 80% of Claude Code's system prompt for more
  advanced models" (Opus 5 / Fable 5 generation) with no measurable drop in their evals; rules in system prompts and
  CLAUDE.md files had accumulated and conflicted (example: one rule says leave documentation, another says don't add
  comments); smarter models need fewer rules/examples and high-level goals.
- CLAUDE.md docs page [f_00067]: target under 200 lines per CLAUDE.md; longer files consume more context and reduce
  adherence; move area-specific instructions into path-scoped rules (`.claude/rules/`); imports organise but don't reduce.
- Boris Cherny (Head of Claude Code), YC Startup School 2026 interview "We Cut 80% of Claude Code's Prompt" [09:10-09:21,
  f_00074]: every ~6 months delete your skills and check whether new models do the job as well or better without them.
- Barry and Mahesh (Anthropic, built Agent Skills) [09:45]: progressive disclosure — only skill frontmatter description
  loads at session start; SKILL.md body loads when invoked.

Creator's own commentary/claims (practitioner, unverified):
- His logs: 7 real Opus tasks = ~160M tokens read vs ~500k written (~200:1 read:write) [01:01].
- Cache TTL: "about an hour" on a Claude subscription, 5 minutes on the API [04:34]. (Consistent with Ben AI video.)
- Cached input billed at ~1/10 of normal "or even less on certain models" [01:25] (ontology: Opus 5.5 cache read = 5%).
- His "cache-keeper" mod [04:47-05:21, extra t_293, t_301]: status band above the prompt
  `cache warm 59m | ctx 108k | rewrite ≈ $0.87 | 5h 9% · week 59% | session $0.92`, and a toast ~5 min before expiry
  ("154k-token cache goes cold in 5m. Rewriting it costs about $1.23. open /board to keep it warm"). Rebuilding a 400k
  cache ≈ $3.40 of usage vs ≈ $0.08 to keep warm. Built just by asking Claude to make a mod.
- /session-handoff skill instead of /compact, then paste into a new session [06:58].
- CLAUDE.md top = "routing map" (which folder holds which kind of work) [07:33]; his CLAUDE.md is ~300 lines.
- /doctor on his setup found a stray CLAUDE.md from an unrelated project on his Desktop loading ~2,000 tokens into every
  session [10:19].
- His skills got shorter/less specific over time; still needs taste rules [09:21].

## Items
- [NEW] strategy — Cache-preserving session discipline (prompt-caching prefix rules)
  What: Claude Code reuses a cached prefix (system prompt, tools, CLAUDE.md, then messages) only if it is byte-identical
  from the top; cache is per model. So: pick model with /model and connect MCP tools/connectors BEFORE the first
  message, then only append; don't switch model mid-session (100k-token Opus chat -> Haiku costs more than staying);
  don't add/remove tools mid-session; skills created mid-session are hard to invoke until a new session (same reason).
  Evidence: [02:12-04:33], f_00027 (article para), f_00036 ("NEVER ADD OR REMOVE TOOLS MID-SESSION"), Thariq blog
  Apr 30 2026  Confidence: high (official source on screen; exact numbers may shift per model, as Nate notes)
  Proposed entry: id=strat-prompt-cache-friendly-sessions, tags a:meta a:coding / o:claude-code o:usage-cost o:claude-api
  / t:context-management t:model-selection, keywords_ko [prompt cache, cache, cache hit, model change, token saving, usage limit,
  cost reduction, mid-session model switch], summary "Prompt cache is prefix-matched and per model: set model and tools before the first
  message, then only append; mid-session model/tool switches re-bill the whole context."
- [NEW] strategy — Offload cheap side tasks to a cheaper-model subagent instead of switching the main model
  What: if a small task suits Haiku/Sonnet, say "use a haiku subagent to summarize these files"; the subagent has its
  own context and cache, so the main session's cache stays warm. Evidence: [04:04-04:20], extra t_293 shows "Ran agent
  ... Sonnet 5.5" subagent  Confidence: high (follows from cache rules; consistent with feat-subagents `model:` field)
  Proposed: fold into strat-prompt-cache-friendly-sessions (or UPDATE feat-subagents: "prefer a cheap-model subagent
  over /model switching mid-session - switching breaks the per-model cache").
- [NEW] feature-fact — Cache TTL differs: ~1 h on Claude subscriptions, 5 min on API keys
  What: after the TTL the next message re-writes the whole context at full (write) price; long breaks on a big session
  are expensive. Evidence: [04:34-04:47] (creator; corroborated by Ben AI 4d6OK7IGdBU [09:18] and its Cache Clock panel
  "1 hour cache, as Anthropic's last reply set it")  Confidence: med (practitioner claims, two independent sources)
  Proposed: add to strat-prompt-cache-friendly-sessions; also UPDATE model-claude-opus-5-5 notes (5m vs 1h write price
  already listed there).
- [NEW] tool/mod idea — Cache warm/cold status band + expiry warning ("cache-keeper" mod, Nate's own)
  What: status band shows cache warm/cold countdown, context size, estimated re-write cost, 5h/weekly usage %, session
  cost; warns ~5 min before the cache goes cold so you can send a cheap keep-alive. Claim: 400k cache rebuild ≈ $3.40 vs
  ≈ $0.08 to keep warm. Not published as a repo (built by prompting Claude). Evidence: [04:47-05:21], extra t_293,
  t_301  Confidence: med  Proposed entry: merge with Ben AI "Cache Clock" as one entry id=strat-cache-ttl-keepwarm-mod
  (see 4d6OK7IGdBU notes); tags a:meta / o:claude-code o:usage-cost / t:hooks t:context-management, keywords_ko
  [cache timer, keep cache, cache expiry, warm cache, status line, mod], summary "Show prompt-cache TTL countdown and re-write
  cost; ping before expiry when you'll return to a big session - keep-warm costs cents, a cold rewrite dollars."
- [UPDATE feat-context-compaction] feature — One task per session; /clear between tasks, /compact at sub-task boundaries
  What: already covered; video adds the Brad Abrams data point (Claude Code cache hit rate typically 90%+, yet a whole
  day's context re-read still adds up) and that one long all-day session costs more than several short ones.
  Evidence: [05:48-06:55], t_380  Confidence: med  Add: the cache-hit-rate figure + "multi-task day sessions are the
  waste" framing.
- [KNOWN strat-handoff-doc-fresh-session] strategy — Session handoff skill instead of /compact
  What: /session-handoff writes a handoff, paste it into a new session. Evidence: [06:58-07:10], sheet_007 (VS Code
  showing /session-handoff)  Confidence: high
- [KNOWN strat-anthropic-context-engineering / strat-lean-claude-md-agents-import] strategy — Point Claude at exact files;
  CLAUDE.md "routing map"
  What: "bug is in checkout.js totalPrice()" instead of "find the bug" (reads 1 file not dozens); top of CLAUDE.md maps
  work type -> folder. Evidence: [07:12-07:43], f_00060 "ROUTING MAP"  Confidence: high. Optional add to
  strat-lean-claude-md: "routing map at top of CLAUDE.md".
- [UPDATE strat-anthropic-context-engineering] strategy — "New rules of context engineering for Claude 5 generation
  models" (Thariq, Jul 24 2026)
  What: Anthropic removed >80% of Claude Code's system prompt for Opus 5 / Fable 5 with no measurable eval drop;
  accumulated rules conflicted; newer models need fewer rules/examples, more high-level goals; give less up front, let the
  model read the rest on demand. Evidence: [08:17-08:56], f_00069 (article header: title, author, date, subtitle)
  Confidence: high (article on screen; body paraphrased by creator)  Add as a new numbered rule + source URL (exact URL
  not shown; likely anthropic.com/engineering or claude.com/blog — verify). Also add to src-anthropic-news-engineering
  as a 2026 post.
- [NEW] strategy — Re-test (or delete) skills and CLAUDE.md rules on every new model generation
  What: Boris Cherny: every ~6 months delete your skills and see whether new models do the job as well/better without
  them; creator: trim skills shorter/less specific over time, keep only taste/non-inferable rules. Evidence: [09:05-09:37],
  f_00074 (YC page "Boris Cherny: We Cut 80% of Claude Code's Prompt", Startup School 2026)  Confidence: med (quote
  relayed, interview not played)  Proposed entry: id=strat-prune-skills-on-model-upgrade, tags a:meta / o:claude-code /
  t:skill t:memory t:context-management, keywords_ko [skill cleanup, skill removal, new model, trim instructions, too many rules, CLAUDE.md cleanup],
  summary "On each new model generation, A/B your skills and CLAUDE.md rules against no-skill runs; delete what the model
  now does natively, keep taste and non-inferable facts."
- [UPDATE feat-memory-claude-md] feature — /doctor now audits context cost, not just install health
  What: on-screen /doctor description: health-check setup (duplicate/leftover installs, PATH, unparseable settings,
  broken/colliding agent definitions, skills whose frontmatter fails to parse); find unused skills, MCP servers and
  plugins vs their context cost and disable dead weight; dedupe local CLAUDE.md vs checked-in ones; trim checked-in
  CLAUDE.md by cutting what a session could derive from the codebase (directory layouts, tech-stack lists, architecture
  overviews) while keeping gotchas, rationale, non-standard conventions; offers to move process sections into skills.
  Sample report: "18 skills you have never once used in 252 sessions, a plugin and an MCP connection with zero recorded
  use, ~2,300 characters of CLAUDE.md that just restates your folder layout. Your skill menu is roughly 2.5x over its
  context budget"; table Component/Type/Scope/Uses since install/Used in window/Est. resident tokens/Verdict.
  Evidence: [10:07-10:26], f_00084 (description), extra t_624 (report)  Confidence: high (on screen)
  Add to feat-memory-claude-md and feat-skills (cross-link /skill-doctor); note "skill menu context budget" concept.
- [KNOWN strat-lean-claude-md-agents-import] strategy — CLAUDE.md < 200 lines; move step-by-step processes into skills
  What: keep CLAUDE.md to role/identity/where files live; checklists and onboarding steps -> skills ("turn this section
  of my CLAUDE.md into a skill"). Evidence: [10:29-11:06], f_00067 (docs)  Confidence: high
- [KNOWN feat-skills] feature — Progressive disclosure (frontmatter at start, SKILL.md on invoke)  Evidence: [09:45-10:07]
- [NEW (data point)] measurable — Read:write ratio ~200:1 in agentic Opus work
  What: creator's 7 tasks: ~160M tokens read vs ~500k written. Explains why input/caching dominates cost.
  Evidence: [01:01-01:13]  Confidence: low-med (single user's logs)  Proposed: note inside strat-prompt-cache-friendly-
  sessions, not its own entry.

## Outdated / superseded claims
- "Switch to a cheaper model for easy questions to save usage" — superseded: in a long session it costs more (cache
  miss); delegate to a cheap-model subagent or new session instead.
- "More CLAUDE.md rules = better behaviour" — Anthropic cut 80%+ of its own system prompt for Claude 5-gen models;
  long/conflicting rules reduce adherence.
- "Add MCP tools/connectors when you need them mid-session" — breaks cache; connect before the first message.
  (Caveat not covered in video: deferred tool search may soften this for MCP tools; verify against the Thariq post.)

## Notable quotes (<=15 words each, at most 2)
- "At Claude Code, we build our entire harness around prompt caching." — Thariq Shihipar, Anthropic blog (on screen, f_00027)
- "We removed over 80% of Claude Code's system prompt for more advanced models." — Thariq Shihipar (f_00069)
