# "8 Claude Code skills 'going viral overseas'" (Korean video) — Online Business Strategy, Onkeuteuri (2026-12-08, 10:05, 23,424 views) — https://www.youtube.com/watch?v=4vMut4ZEUoY
Trust: influencer (Korean e-commerce/online-shop channel; sells a membership and its own "shopping-mall skill pack"
via pinned comment). Signal 2/5: a curated list of 8 skills with use cases and honest one-line limits, repo pages shown
on screen, but no measurements, install lines are mostly "ask Claude Code to install X", and several screens are
labelled "re-enactment" (re-enacted). Useful mainly as Korean-user usage tips and to confirm/extend existing entries.
Cross-reference: notes/fuNsKrTZTEQ.md (13 skills A/B-tested, 2026-11-25) already covers ponytail and the general
"stars do not predict value / install per task" lesson; only overlaps and differences are recorded here.

Transcript fixes from screen (Korean transcript spellings, romanized): geurilmi = grill-me (mattpocock/skills); poniteil = ponytail (DietrichGebert/ponytail);
UI UX peuromaekseu = ui-ux-pro-max-skill (nextlevelbuilder); Kori Heinjeu = Corey Haines (coreyhaines31/marketingskills);
"I am not AI" = im-not-ai (epoko77-ai/im-not-ai); Keullodeu maep/maem = claude-mem (thedotmack/claude-mem); Akipai = Archify
(repo NOT shown in video; tt-a1i/archify identified by web search); Haipeo peureim / Heijen = HyperFrames / HeyGen
(repo not shown). Star counts as on screen (early Dec 2026).
Extra frames: extra/4vMut4ZEUoY/t440-t520.jpg (+ sheetA.jpg) for the Archify/HyperFrames section (only explainer
graphics, no repo pages).

## Items
- [KNOWN skill-pocock-grill-me] skill — grill-me (mattpocock/skills, "Skills for Real Engineers", 337k stars, v1.3.2)
  What: For planning (example: product detail page for a new padded hoodie) - type `/grill-me <request>`; Claude asks
  who it is for, how it differs from competitors, what to show size-worried customers, etc., one after another, then
  outputs a sharper plan that is handed to the "detail page" agent. Must be invoked explicitly (not auto-triggered);
  many questions, so only for important work. Install as stated: ask Claude Code "tell me how to install the grill-me
  skill made by Matt Pocock"; this installs the whole Pocock bundle, use only grill-me. Shows grill-me used for non-code marketing
  planning - already in the entry ("non-code plans too"). Nothing new.
  Evidence: [01:15]-[03:36] f_00014-f_00025. Confidence: high

- [KNOWN -> pending NEW skill-ponytail from fuNsKrTZTEQ] skill — ponytail (DietrichGebert/ponytail, 203k stars on screen; ponytail.dev)
  What: "Makes your AI agent think like the laziest senior dev in the room": checks whether a feature already exists
  before building, writes only what is needed -> fewer tokens. README "Ponytail 5: rebuilt from the ground up":
  -53% code, -41% time, -26% cost, -45% tokens, and 98% of risky logic ships with a test (68% without); "benchmarked in
  Claude Code, same agent with and without the skill: 39 tasks incl. a real FastAPI + React repo, Opus 5.5, 5 runs each"
  (the image also says 5,700+ Claude Code sessions). Author of the video: the 26% saving is the maker's claim; treat it
  as "stops needless code". Video says always on once installed; fuNsKrTZTEQ used `/ponytail` (lite/full/ultra) -
  both may be true (auto + explicit levels); verify on README. Supports many agents (.codex-plugin, .cursor/rules,
  .kiro, .opencode, .devin-plugin, .grok-plugin...). Add the README benchmark numbers and "Ponytail 5" version to the
  proposed skill-ponytail entry; independent A/B in fuNsKrTZTEQ (116 -> 52 changed lines, same 20/20 tests) supports it.
  Evidence: [03:38]-[04:25] f_00028-f_00030 (README), f_00034 (repo page). Confidence: high (screen), claims = vendor

- [UPDATE skill-ui-ux-pro-max] skill — ui-ux-pro-max-skill (nextlevelbuilder, 157k stars; uupm.cc)
  What: Design direction (colors, fonts, mood per industry) chosen before building; auto-triggers on design tasks.
  Add to entry: (1) logo/brand design features are in a paid version (per video); (2) its industry presets are
  generic - feed 2-3 screenshots of reference designs you want first, then ask. Repo now also has PySide6/Qt stack,
  an agent-agnostic `.agents` plugins marketplace and a CLI.
  Evidence: [04:26]-[05:11] f_00031-f_00037. Confidence: med (paid-version claim not verified)

- [UPDATE skill-marketingskills] skill — marketingskills (coreyhaines31, 63.9k stars; marketing-skills.com)
  What: Dozens of marketing skills; for detail-page copy and Meta ad scripts it first fixes the target (whose worry or
  problem the copy solves) and then writes - less AI-sounding copy. Limit: the AI has never met your customers - feed
  real reviews and customer inquiries first. Add this "feed real reviews/inquiries first" tip and the Korean e-commerce
  use (product detail page copy, Meta ad scripts). Repo now ships .codex-plugin and evals.
  Evidence: [05:18]-[06:06] f_00038-f_00045. Confidence: med

- [NEW] skill — im-not-ai (epoko77-ai/im-not-ai, 6.9k stars, MIT, imnotai.kr) — Korean humanizer
  What: "A Claude skill that polishes Korean written by AI to read like human writing — Korean AI-text humanizer: detects and rewrites translationese,
  mechanical parallelism, and 71 other AI tells." Video presents it as the Korean counterpart of the English
  Humanizer (blader/humanizer): removes exaggeration and repeated sentence patterns. Repo has .claude-plugin, Codex and
  Copilot versions (`codex/skills/humanize-korean`, `copilot/skills/humanize-korean`), an extra `commit-ko` skill,
  v2.4.8 (Dec 2026). Tip: give 2-3 of your own past writings as style examples first. Install line not shown (likely
  `/plugin marketplace add epoko77-ai/im-not-ai`; unverified). Relation: skill-k-skill already contains a
  `korean-humanizer`; skill-humanizer notes Korean effect is limited - link both to this entry.
  Evidence: [06:07]-[06:38] f_00046-f_00051 (repo page f_00050). Confidence: high (repo on screen)
  Proposed entry: id=skill-im-not-ai, tags a:writing a:sns-management o:korean t:skill t:prompting, keywords_ko [Korean
  humanizer, remove AI tone, translationese, Korean text polishing, natural Korean, I am not AI], summary "Korean humanizer skill: detects and
  rewrites translationese, mechanical parallelism and 71 other AI tells in Korean text; Claude/Codex/Copilot."
  Also: [UPDATE skill-humanizer] add alternative skill-im-not-ai for Korean text.

- [UPDATE plugin-claude-mem] plugin — claude-mem (thedotmack, 121k stars; v17.2.0; claude-mem.ai)
  What: New session remembers what you did yesterday ("continue yesterday's work"). New detail: the setup wizard
  (localhost, step 2/3 "choose how to summarize memory") offers (a) "claude-mem observer" hosted service - recommended,
  30-day free trial, asks for a payment method when the trial starts, saves your Claude usage; (b) "my Anthropic plan" -
  no extra payment, summarization consumes your Claude usage, keeps working after the trial; (c) "my API key" -
  OpenRouter / Gemini, billed by that provider. Video: you can skip the payment method by choosing your own plan. Also
  mark secrets (passwords) so they are not stored. Add the three summarizer options (hosted observer = third-party
  data flow and paid) to Pros/Cons; repo description now "Works with Claude Code, OpenClaw, Codex, Gemini, Hermes,
  Copilot, OpenCode"; has a `cowork` folder and Cursor/Grok/Qoder plugins.
  Evidence: [06:38]-[07:18] f_00052-f_00057 (wizard f_00055/f_00056, labelled "re-enactment" = re-enacted). Confidence: med

- [NEW] skill — Archify (tt-a1i/archify; repo not shown in video)
  What: Video: "draws the structure in your head as a picture; click a box and it expands"; describe your AI web-team
  workflow (fitting-cut agent -> detail-cut agent -> detail-page agent) in words and get one HTML file you can send to
  staff or outsourcers (f_00058-, extra t459: "Onkeuteuri AI web team structure - click a box and the explanation expands · one file (HTML)").
  Web search: tt-a1i/archify turns a codebase or system description into a self-contained interactive HTML/SVG
  diagram (architecture, sequence, workflow); agents emit typed JSON that a zero-dependency Node CLI compiles
  deterministically, with validate and before/after "compare" (architecture delta); dark/light, 4x export; fork/rewrite
  of Cocoon-AI/architecture-diagram-generator; install `npx skills add tt-a1i/archify -g`. Several copies exist on
  skills.sh (anbeime, bingwu2003...) - use tt-a1i.
  Evidence: [07:18]-[07:42] f_00058, extra/4vMut4ZEUoY/t440-t459.jpg; web: https://tt-a1i.github.io/archify/ ,
  https://botmonster.com/coding/archify-architecture-diagram-agent-skill/. Confidence: med (identity inferred)
  Proposed entry: id=skill-archify, tags a:architecture a:writing a:planning o:diagram t:skill, keywords_ko [architecture diagram,
  structure chart, workflow drawing, click to expand, interactive diagram, explain work structure, Archify], summary "Turns a system/workflow
  description or codebase into one self-contained interactive HTML diagram (click to expand); JSON->HTML compiler, diff mode."
  vs alternatives: skill-excalidraw-diagram (hand-drawn, render-check loop), skill-visual-explainer (HTML explainer pages).

- [UPDATE skill-hyperframes] skill — HyperFrames (HeyGen) usage workflow for YouTube motion graphics
  What: The channel claims all motion graphics in its Shorts and long-form videos are now made with it. Workflow:
  (1) in Claude Code "install HeyGen's HyperFrames skill"; (2) paste the whole video script and say "make motion graphics
  that fit this script using the HyperFrames skill"; (3) first show a reference style (colors, fonts) and fix the aspect
  ratio (9:16 Shorts, 16:9 long-form) once - afterwards only the script is needed; numbers become rising graphs,
  comparisons side-by-side; (4) preview in the browser (localhost:3002 shown), fix by timestamp ("change 3:03-3:06 to
  something else"); (5) cut the graphics between your own camera footage. Only downside: long render time to video
  file. Add this script-to-motion-graphics recipe and "set style + ratio once" tip to the entry.
  Evidence: [07:42]-[09:12] f_00059-f_00067, extra t467-t520. Confidence: med (practitioner claim; quality not measured)

- [KNOWN strat-ab-test-skill-before-adoption (proposed in fuNsKrTZTEQ)] anti-pattern — don't install all of them
  What: "Don't install all 8 at once; pick the one that fits your job." Same lesson as fuNsKrTZTEQ (per-task install;
  stars do not predict value). Author also says most hyped skills he tried were deleted after install.
  Evidence: [00:06]-[00:13], [09:24]-[09:33] f_00070/f_00071. Confidence: high

- [KNOWN feat-skills] feature — "a skill is a work manual for the AI" (beginner explanation); skills are auto-used when
  relevant except user-invoked ones like /grill-me. Nothing new.

- [NEW leads, low] tool — repos visible on GitHub Trending (weekly) b-roll, not discussed: backnotprop/plannotator
  ("workspace to stay in the loop on top of agents - shape, decide, plan, annotate, review code, share with team, send
  all feedback to agents with one click", 16,129 stars, +1,222/week); google-labs-code/stitch-skills ("Agent Skills for
  the Stitch MCP server", Agent Skills standard, Claude Code compatible; 15,440 stars, +2,622/week);
  GoogleChrome/modern-web-guidance-src ("keep your coding agent up to date with the latest web best practices", 12,323
  stars). None in the ontology - candidates for the next weekly scan, not entries yet.
  Evidence: [00:06] f_00003. Confidence: low (only titles on screen)

## Outdated / superseded claims
- "Humanizer is English-only, the Korean version is im-not-ai" - fine, but the ontology's skill-k-skill also has a
  korean-humanizer; compare before adopting.
- Ponytail "always on once installed" vs fuNsKrTZTEQ's `/ponytail` prefix with levels - check current README.
- Not outdated but caution: claude-mem's recommended hosted "observer" sends session records to a third-party service
  (paid after 30 days); "my Anthropic plan" keeps it on your own usage.

## Notable quotes (<=15 words each, at most 2)
- "Don't install all 8 of these skills at once" [09:26]
- "It's not build-then-fix, it's getting it right before you build" [03:03]
