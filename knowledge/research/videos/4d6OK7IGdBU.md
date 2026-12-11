# Copy These 5 Claude Mods, Never Hit a Token Limit Again — Ben AI (2026-11-10, 13:52, 176,402 views) — https://www.youtube.com/watch?v=4d6OK7IGdBU
Trust: influencer (agency owner / course seller); signal quality 3/5 — concrete, demoed mods with before/after cost
numbers from his own tests, but the mods are closed-ish (free zip behind an email opt-in, https://c.benai.co/ct5mn-free),
not a public repo, and numbers are single-run self-reports. Title says 5, video shows 6 mods + a /savings command +
a "switchboard" mod. All demos in Claude Desktop (Code tab), Opus 5.5 High. Accelerator pitch [06:21-06:48] skipped.

Mod mechanism as described [00:37-01:34]: a mod is a plugin that listens to Claude Code events (prompt sent, file read,
reply finished...) and can change/block what happens, and can call a second (cheaper) model in the background;
built by prompting Claude; works in desktop app and terminal, Mac and Windows. (Matches feat-mods: `$.model.complete`.)
Security note (ours, not the video's): mods are unsandboxed code that sees every prompt/tool call — installing a third
party's zip is a trust decision; prefer rebuilding the idea yourself with the plugin-authoring skill.

## Items
- [NEW] plugin/mod — "Input Router" (Ben AI): Haiku pre-reads large file reads and connector results
  What: hooks every file read / connector (MCP) result; if > ~2,000 tokens, a plain-code script first strips junk
  (profile pictures, empty fields) from connector JSON, then Haiku reads the full content with the user's request and
  returns short notes + path to the full file; side panel "Haiku hand-offs" lists each read and tokens saved.
  Claims: 5 Q&A transcripts 74,470 -> 5,922 tokens (Haiku cost $0.018); task cost $3.81 -> $0.94 (~75% less); Circle
  connector `list_community_members` 65,301 -> 981 tokens. Caveat (his): Haiku may miss detail - disable for
  accuracy-critical work or switch the reader to Sonnet. Evidence: [01:46-04:47], sheet_001 frames 7-9, extra t_80
  ("Mod listens to: File read", "Haiku in the background")  Confidence: med (demo on screen; numbers self-reported)
  Proposed entry: id=strat-cheap-model-preread-large-tool-results, tags a:meta a:automation / o:claude-code o:usage-cost
  / t:hooks t:subagent t:context-management, keywords_ko [input router, big file summary, Haiku summary, shrink connector results,
  token saving, cost reduction, mod], summary "Mod/hook routes file reads and MCP results over ~2k tokens through Haiku (plus
  junk-field stripping) so the main model gets notes + path; claims ~75% cost cut." Related: strat-compress-command-
  output-rtk (same idea for Bash output), feat-subagents (manual version: ask a haiku subagent to read).
- [NEW] plugin/mod — "Effort Optimizer" (Ben AI): Sonnet suggests the right effort level per prompt
  What: on prompt submit, Sonnet reads the prompt + Claude's last reply and, if the effort looks wrong, suggests a switch
  (user approves), start or mid-chat, both directions (low for simple / in-the-loop tasks, high for critical). UI chip
  "Effort Low" appears; model picker does not visibly update but effort changes in the back. Based on "Anthropic's own
  guidelines on picking effort levels". Cited Anthropic example: a simple redesign took 1 min on low vs 28 min on max,
  similar result. Evidence: [04:53-06:16], extra t_330 (Anthropic low vs max slide), t_370 ("Effort Low" chip)
  Confidence: med  Proposed: UPDATE feat-effort-levels — add "high/max on simple tasks makes Claude go off longer,
  decide more on its own and double-check; low asks you questions instead" + the 1 min vs 28 min Anthropic example
  (find original source) + mod idea. Caveat (ours, unverified): changing effort/thinking settings mid-session may affect
  prompt-cache reuse; check before adopting (see 0RF9ml43ups cache notes).
- [NEW] plugin/mod — "Subagent Model Selector" (Ben AI): route each spawned subagent to Haiku/Sonnet/Opus by difficulty
  What: listens when Claude spawns subagents, judges each brief's difficulty (confidence score) and sets model: easy ->
  Haiku, normal -> Sonnet, complex/risky stays Opus; side panel shows "Explore · Haiku said simple work · confidence
  0.95 ... would have run on Opus · Saved $0.52". Claims: by default subagents inherit the main model; in subagent-heavy
  chats >90% of spend is subagents; research test $6.58 -> $3.82 (~42% less), "almost identical output"; Anthropic docs
  recommend cheaper models for read/summarise subagents. Combined with Input Router, subagent reads are also condensed.
  Evidence: [06:51-08:54], sheet_002 frames 4-6  Confidence: med  Proposed: UPDATE feat-subagents (+ model-claude-haiku-5-5):
  "default subagents inherit the parent model; set `model: haiku|sonnet` in agent frontmatter or tell Claude which
  model per subagent; a mod can auto-route" + the >90% / 42% claims as practitioner data.
- [NEW] plugin/mod — "Cache Clock" (Ben AI): prompt-cache countdown + keep-warm pings
  What: after each reply shows "Cache warm 59:49 — 1 hour cache, as Anthropic's last reply set it. Reply now and 214k
  tokens cost 5 to 10% as much." Button "keep warm" sends a small hidden message right before expiry ("Each ping reads
  the chat from cache for a small part of the price (5 to 10%). Letting it go cold means writing it all again.") Claims:
  cache lives 1 h on subscription, 5 min with API key; cached read on Opus 5.5 = 1/20 price; cold re-read up to 40x more.
  Evidence: [08:54-10:11], extra t_595 (panel text), sheet_002 frame 7 ("up to 40x when the chat is cold")
  Confidence: med-high (matches ontology: Opus 5.5 cache read 5%)  Proposed entry: id=strat-cache-ttl-keepwarm-mod
  (shared with Nate Herk's cache-keeper, 0RF9ml43ups), tags a:meta / o:claude-code o:usage-cost / t:hooks
  t:context-management, keywords_ko [cache timer, keep cache, cache expiry, warm cache, cache clock, token saving], summary "Show prompt-
  cache TTL (1h subscription / 5m API) after each reply; optional keep-warm ping before expiry when you'll come back -
  cents vs a full cold rewrite."
- [UPDATE strat-handoff-doc-fresh-session] plugin/mod — "Handoff" (Ben AI): prompt to move to a fresh chat at 250k tokens
  What: at 250k context a band says "Context at 250k. Refresh moves this work to a new chat with a full handoff."; also
  `/handoff` any time. It reads the chat, files used/created, skills and links, writes a detailed handoff prompt (goal,
  "What the user asked for" with done/not-started status, "Where things stand", "Rules the user set") and starts a new
  chat with it. Claims: auto-compact fires only near full -> you work in the "dumb zone" at high price; repeated compact
  summaries accumulate and miss details; 250k ≈ where performance drops and cost rises. Evidence: [10:11-11:58], extra
  t_695 (band), sheet_003 frame 1 (handoff prompt structure)  Confidence: med  Add: concrete threshold (~250k on 1M
  windows) + handoff section template + "Rules the user set" section.
- [NEW] plugin/mod — "Efficient Browser Use" (Ben AI): downscale browser screenshots before Claude reads them
  What: plain code (no AI, free) halves every browser screenshot (1280x720 -> 640x360) before the model sees it; claims
  ~1,200 -> ~300 tokens per screenshot; website review: 48 screenshots 58k -> 14k tokens (~75% less), $0.68 -> $0.17 on
  Opus. Evidence: [11:58-13:09], sheet_003 frame 2 ("640 x 360")  Confidence: med (image token cost ~ pixels/750, so
  quartering pixels ≈ 1/4 tokens is plausible)  Proposed entry: id=strat-downscale-browser-screenshots, tags a:testing
  a:automation / o:browser o:claude-code o:usage-cost / t:browser-automation t:hooks, keywords_ko [screenshot shrink, browser
  tokens, image tokens, browser automation cost, token saving], summary "Hook/mod halves browser screenshots (1280x720 -> 640x360)
  before Claude reads them: ~4x fewer image tokens; plain code, no model call." Check vs feat-browser-chrome and
  playwright-cli (snapshots to disk) as alternatives.
- [NEW] plugin/mod — "Switchboard" (Ben AI) + `/savings` command
  What: switchboard = side panel toggling all mods on/off; `/savings` = per-mod tokens saved (his day: 1,210,200 tokens
  saved across 6 mods). Evidence: [04:33-04:43], [13:09-13:21], sheet_003 frame 3  Confidence: med
  Proposed: mention inside the Ben AI mods pack entry (below), not separate.
- [NEW] source — Ben AI "Token Saving Mods Pack" (6 mods, free zip via email opt-in)
  What: bundle of the above; install by dropping the zip into Claude and saying "install these mods for me"; follow-up
  video "9 more Claude mods I use" https://www.youtube.com/watch?v=bTqizdva04g. Evidence: description, [01:34-01:43]
  Confidence: high (existence) / low (quality unknown, not reviewed)  Proposed entry: id=plugin-benai-token-saving-mods,
  status watch, tags a:meta / o:claude-code o:usage-cost / t:plugin t:hooks, keywords_ko [token saving mode, Ben AI, mod pack,
  cost reduction, Haiku routing], summary "Practitioner mod pack: Haiku input router, effort optimizer, subagent model selector,
  cache clock, handoff at 250k, screenshot shrinker; claims 42-75% savings. Closed zip - review code first."
- [KNOWN feat-mods] feature — Mods = event-listening plugins buildable by prompting Claude; can call a second model.
  Evidence: [00:37-01:34]
- [KNOWN feat-context-compaction] feature — /compact early or set auto-compact token threshold (`/autocompact`).
  Evidence: [10:51-11:01]

## Outdated / superseded claims
- "Put everything on high/max effort" — per video, wastes tokens and time on simple tasks with same/worse outcome.
- "Let subagents inherit the main (Opus) model" — default behaviour, but costly; route easy subagents to Haiku/Sonnet.
- "Rely on auto-compact" — fires too late; hand off to a fresh chat earlier (~250k).
- Note: video claims the Desktop context meter shows "of 200k tokens" in one demo (extra t_355) but 350k in another
  (t_275); ontology says current models have 1M windows - the meter likely reflects a per-session setting; don't take
  200k as the model limit.

## Notable quotes (<=15 words each, at most 2)
- "Every time you send a message, Claude actually rereads your entire chat." — Ben AI [08:59]
- "Reply now and 214k tokens cost 5 to 10% as much." — Cache Clock panel (on screen, t_595)
