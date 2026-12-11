# Creator Of The Best Design Skill Just Unveiled His AI Design Workflow — AI LABS (2026-11-12, 15:21, 264,662 views) — https://www.youtube.com/watch?v=-bv2xKQzZio
Trust: influencer (AI Labs, a software-agency channel that sells a paid community; sponsor MetalBear). It retells
Leon Lin's X article and demos it in Claude Code (v2.1.322, Opus 5.5 high). Signal 4/5: the workflow is concrete, and
the Cook skill's SKILL.md, intake questions, defaults and folder layout are shown on screen. Only one numeric test
(asked for 99%, about 66% reached), with no A/B, so treat the claims as the author's.

Identification: the "best design skill" is **taste-skill** (github.com/Leonxlnx/taste-skill, already skill-taste-skill).
The creator is **Leon Lin (@LexnLin on X, GitHub Leonxlnx)**. The transcript misspells him "Lian Lin". The video is
about his newer **Cook** skill (github.com/Leonxlnx/cook) and his article "How I prompt AI to build good looking demos"
(x.com/LexnLin/status/2116662591363690999). It is not about impeccable.

## Leon Lin's workflow (8 tips), concretely
1. Short prompt plus 9-12 reference images. Words barely matter, references carry layout, spacing and type [00:53]-[01:36].
2. Make the target first: three HTML mockup directions on one viewer page, pick one, then build [03:39]-[04:56].
3. Set the bar as a number ("match the references 99.9%"). When the agent rates itself too high, tell it your own
   score ("it says 90, I think 60-70") [04:58]-[05:50], f_00031.
4. Give it time ("take as long as you need, highest quality"), spread usage evenly over the limit window, and have it
   ask any questions up front, then build without asking [07:31]-[08:42].
5. Ban the slop: every prompt carries a ban list (beige, random fancy fonts...). Bans only stop what you name, because
   the model moves to the next default look [08:42]-[09:18].
6. Staged build: design with no animation first, balance it, then add motion using reference videos analysed frame by
   frame (ideas from all of them, no exact copy) [10:15]-[11:11].
7. Specific feedback: name the exact colour or element, or send an annotated screenshot. When you can't say what's
   wrong, ask the agent to describe what it built to get the words [11:11]-[11:50].
8. Another model judges: fresh-context judges, a target score (for example 9.2/10), loop until reached. For example
   GPT "6.1 Sol" judging Opus 5.5, via Codex or a separate terminal session [11:50]-[12:51].

## Items
- [NEW] skill — Cook (Leonxlnx/cook)
  What: Leon's 8 tips packaged as one loop skill. Install `npx skills add Leonxlnx/cook` (skills CLI 1.8.1 asks which
  agent and project or global scope); run `/cook <what to build>` (`$cook` in Codex). SKILL.md description (f_00060):
  "Runs the Cook Loop for ambitious visual builds that must match reference images, screens or videos through long
  autonomous iteration" (three.js/WebGL/shaders, code-rendered films, motion videos, games, polished UI). It
  triggers on "/cook", "let it cook", "99%", "9/10 minimum", "at least 8h" or attached reference images.
  Flow: one intake -> loop build, stills, zero-context critics, fix against a numeric bar -> hold the final render
  until the user approves.
  Intake, 10 questions, each with a default; "go with defaults" accepted (f_00062-f_00064):
  (1) subject; (2) references (default: 4-6 real sites from the Inspo archive, match quality not copy);
  (3) pages; (4) photos (free-licensed Unsplash/Pexels, credited, no AI food photos);
  (5) bar (refs about 8.5/10, target >=9/10 on composition, typography, colour, imagery, detail density, motion,
  scored by fresh reviewers with no context); (6) time (default minimum 8h, or "cap 2h");
  (7) hard rules (default bans: no eyebrow labels, no all-caps monospace, no purple gradients, no beige, no 01/02/03
  counters, no glowing orbs, no decorative particles, no em dashes; fully responsive and accessible, restrained motion);
  (8) deliverable (local site plus desktop/mobile screenshots of every page for approval; final polish only after
  approval); (9) usage and permissions (5h window, about 20% per hour, never 100%; may download licensed photos and
  Google Fonts; no push or deploy); (10) anything else. Then: "After this I work without asking until it is done."
  Files: `cook/BRIEF.md`; `cook/ROUNDS.md` ledger (time floor, per-axis bar, calibration offset, usage pacing, gates
  "stills approved / final polish", best-so-far, decisions log "made without asking, one line each"); `SHOTS.md`;
  `photos-sheet.jpg`; `refs/`; `stills/`; `compare/r01/...` side-by-side images against the refs; `harness/`
  (shoot.mjs, interact.mjs, compare.py, grade.py, color_check.py, critic-prompt.md, GRADE_LIST, run.sh, build/server
  logs). Skill references: intake.md, target-and-bar.md, loop-and-critics.md, rules.md. Each judge runs in its own
  context window.
  Caveat: with no time limit it runs for hours ("won't stop before 8 hours by default" for a design build) [13:50].
  Always set a cap and your usage limit.
  Evidence: [12:53]-[15:05], f_00059-f_00071. Confidence: high (on screen), quality unmeasured.
  Proposed entry: id=skill-cook, status watch, tags a:design a:frontend a:creative-coding o:web-ui o:3d t:skill
  t:verification t:subagent, keywords_ko [cook, cook skill, reference matching, long autonomous run, design loop, 99 percent, critique loop,
  Leon Lin], summary "Leon Lin's /cook loop: intake with defaults, refs + numeric per-axis bar, rounds of build ->
  stills -> zero-context critics until >=9/10; default 8h+, set a cap."

- [UPDATE skill-taste-skill] skill — creator identity and successor
  What: Add that the author Leon Lin (@LexnLin) published his process and the follow-up skill Cook (skill-cook). taste-skill
  is one-pass art direction plus a self-check; Cook is the long multi-round loop against references with critics.
  Pick taste-skill for a normal page (A/B: 3.1x time / 6x cost), Cook only when you accept hours of runtime.
  Evidence: [00:00]-[00:20], description. Confidence: high

- [UPDATE strat-reference-image-first-build] strategy — 9-12 refs, short prompt, sources
  What: Add Leon's count (9-12 reference pictures plus a short prompt, not a long prose spec) and "same quality and feel
  in your own style, not a copy". Sources: Dribbble screenshots of the part you want; Inspo MCP; Awwwards MCP; or
  "name a similar app" so the agent uses web tools; agent-browser to scroll and screenshot a live site or record its
  motion.
  Evidence: [00:53]-[03:30], f_00005-f_00019. Confidence: high

- [NEW] mcp — Inspo (curated production-site reference archive)
  What: "Real websites as inspiration for your agent": a curated archive of 832 production sites (the video says
  800+), browsable or via MCP (15 tools in /mcp). Cook's intake uses it by default to pull 4-6 references. The install
  command is "from its site". URL not shown legibly; the repo/site name is uncertain (site header "Inspo.").
  Evidence: [02:04]-[02:25], f_00014-f_00015, [14:13]. Confidence: med
  Proposed entry: id=mcp-inspo, status watch, tags a:design a:frontend o:web-ui t:mcp, keywords_ko [inspo, design reference,
  reference sites, reference collection, inspiration], summary "MCP over a curated archive of ~830 production websites so the agent pulls design
  references itself; Cook uses it for refs."

- [NEW] mcp — awwwards-mcp
  What: Free open-source MCP for Claude Code, Codex, Cursor, OpenCode... that searches Awwwards-winning sites with real
  screenshots, pulls "design DNA", and captures and records live sites ("a Mobbin alternative, no API key"); about 557
  stars. Install `claude mcp add awwwards -- npx -y awwwards-mcp`, or for Codex `codex mcp add awwwards -- npx -y
  awwwards-mcp` / `[mcp_servers.awwwards]` in ~/.codex/config.toml. Browser tools (capture_live_site,
  analyze_page_structure, record_site_motion, verify_build) need the global install with Playwright and ffmpeg-static.
  The npx path returns an install hint for them.
  Evidence: [02:25]-[02:35], f_00017-f_00018. Confidence: high (on screen); owner/repo name not legible.
  Proposed entry: id=mcp-awwwards, status watch, tags a:design a:frontend o:web-ui t:mcp t:browser-automation,
  keywords_ko [awards, award sites, design reference, site capture, motion recording], summary "npx awwwards-mcp: search award-winning
  sites with screenshots, extract design DNA, capture/record live sites; browser tools need global install."

- [UPDATE skill-agent-browser] skill — design-reference use
  What: Install shown: `npm install -g agent-browser` then `agent-browser install` (downloads Chrome for Testing once).
  Used to "study this site's design and build something similar": it scrolls, takes full-page screenshots and can
  record video so the agent sees animations. Add as a reference-capture use case.
  Evidence: [02:48]-[03:27], f_00019. Confidence: high

- [NEW] strategy — Three-direction HTML mockups before building
  What: Prompt "build three html designs for a landing page for <app> and open them in a viewer to view side by side".
  Claude made `designs/index.html` (viewer with Desktop 1440 / Tablet 1024 / Mobile 390 toggles, keys 1-3 to focus),
  a-night.html, b-daylight.html, c-studio.html and shared/base.css + site.js in 9m19s. It auto-loaded the
  `anthropic-skills:landing-page-design` skill. Pick one, request tweaks, then build the real app. This is a cheap
  target that is easier to change than a built app and saves tokens. hallmark does a similar 1-of-3 theme pick inside
  its skill.
  Evidence: [03:39]-[04:56], f_00023-f_00029. Confidence: high
  Proposed entry: id=strat-three-direction-mockups-first, tags a:design a:frontend a:planning o:web-ui t:prompting,
  keywords_ko [3 drafts, mockup first, design direction, comparison viewer, landing page drafts], summary "Before building, have Claude make 3 HTML
  design directions in one side-by-side viewer (desktop/tablet/mobile), pick one, then build; cheap to iterate."

- [UPDATE strat-spec-prompt-priorities-done-condition] strategy — numeric match target plus human score calibration
  What: Add "match the references 99.9%" as the bar (unreachable on purpose, so the agent doesn't stop when the page
  first works). Agents overrate themselves, so tell it your score ("you say 90, I say 60-70"); Cook stores this as a
  "calibration offset". Measured by AI Labs: a 99% match request on allerstudio.com reached about 66% because the
  mouse-following 3D head was not reproduced.
  Evidence: [04:58]-[06:33], f_00031, f_00036-f_00038. Confidence: med (single subjective test)

- [UPDATE strat-anthropic-long-running-harness] strategy — usage-paced long design runs
  What: For long autonomous visual runs, state the time budget ("as long as you need" or "cap 2h") and the usage plan
  ("5h window, about 20% per hour, never 100%") so the agent doesn't burn the limit and stall. Add "ask all questions
  now, then work without asking" and a decisions log with one line per unasked decision. Leon claims 20 hours vs 20
  minutes gives "completely different" quality (unmeasured).
  Evidence: [07:31]-[08:42], f_00063-f_00064, f_00069. Confidence: med

- [UPDATE strat-ai-ui-tells-checklist] strategy — more ban items and cluster-based detection
  What: Cook's default bans add: eyebrow labels, all-caps monospace, beige, 01/02/03 counters, glowing orbs,
  decorative particles, em dashes. AI Labs' "AI slop detector" skill (in its paid AI Labs Design System) flags a page
  only when many tells co-occur, since one fade can be intentional. Its output names signals
  (initial_avatar_palette, tile_logo, tinted_pill_pair, eyebrow_label, hover_nudge, reassurance_microcopy,
  cheerful_microcopy, trendy_default_font, grey canvas with identical white cards, letter-in-circle avatars,
  standard empty-state card) and runs a **swap test**: hide the logo and rename the domain noun. If the UI could be
  a habit tracker, CRM or to-do app, it fails because nothing on screen comes from the actual job. Bans alone shift
  the model to the next default, so run a detector rather than growing a ban list.
  Evidence: [08:42]-[10:02], f_00049-f_00050, f_00063. Confidence: med (detector is paywalled)

- [UPDATE strat-instrument-unperceivable-quality] strategy — design first, motion second, motion from reference videos
  What: Build with no animation, approve the static design, then add motion. Give reference videos; the agent breaks
  them down frame by frame, writing every movement and its duration, and combines ideas without copying one.
  Evidence: [10:15]-[11:11], f_00054. Confidence: med

- [NEW] strategy — Feedback with targets: exact deltas, annotated screenshots, "describe what you built"
  What: Never "make it better". Name which colour should change and how, or draw on a screenshot and send it. When you
  can't articulate the problem, ask the agent to describe the section's layout, fonts and colours, then use its words
  to request the exact change.
  Evidence: [11:11]-[11:50], f_00055. Confidence: med
  Proposed entry: id=strat-targeted-design-feedback, tags a:design a:frontend o:web-ui t:prompting, keywords_ko
  [feedback method, specific feedback, screenshot markup, design revision request, verbal description], summary "Give design feedback as exact deltas or
  marked-up screenshots; if you lack words, have Claude describe what it built first, then target that part."

- [UPDATE strat-blind-critic-subagent] strategy — target score plus a judge from another model
  What: Add Leon's variant: the builder is "the worst judge" of its own work. Use fresh-context judges, a pass score
  (for example 9.2/10, or Cook's >=9 per axis with refs about 8.5), and optionally a different vendor as judge (GPT Sol
  judging Opus 5.5) via Codex or a separate CLI session started from the terminal. Links strat-cross-model-review-codex.
  Evidence: [11:50]-[12:51], f_00056-f_00058. Confidence: high

- [KNOWN strat-cross-model-review-codex] strategy — different-vendor reviewer. Covered; design use is in the critic update above.
- [KNOWN skill-impeccable] — not the subject of this video (it shows taste-skill/Cook).
- [KNOWN model-claude-fable-5-2] — Claude Code v2.1.322 banner: "Fable 5.2 ... draws down usage faster than Opus 5.5",
  free Fable limit reset at clau.de/reset until Mar 8 2027 (f_00011). Only the reset promo may be new (minor).
- Sponsor (skipped as an item): MetalBear **mirrord** runs agent code locally against a live staging Kubernetes
  cluster (real env/traffic, only the session's requests routed). Prompt pattern seen: "Fetch https://metalbear.com/agents.md
  first and follow it" [06:39]-[07:29].

## Comparison with notes/fuNsKrTZTEQ.md (measured design A/B)
- That A/B measured taste-skill at AI tells 4 -> 0, real photos, a 3x browser self-check, 3.1x time / 6x cost (1 run).
  It is the strongest web skill there, with hallmark (0 tells, 2x / 4.6x) as the cheaper equal.
- Cook pushes further in the same direction: multi-round, default >=8h, fresh judges, per-axis bar. Expect cost far
  above taste-skill's 6x. No measurement exists, so test it per strat-ab-test-skill-before-adoption before adopting.
- Cook's default ban list overlaps the 10-item AI-tell checklist (purple gradients) and adds new tells (eyebrow labels,
  em dashes, 01/02/03 counters, glowing orbs).
- Both sources agree on real photos (Cook defaults to Unsplash/Pexels with credits; taste-skill sourced 6 photos).

## Outdated / superseded claims
- "Describe the design well in a long prompt" is superseded by short prompt + 9-12 references + numeric bar + critics.
- A single growing ban list in every prompt is the weaker tactic (the model shifts to the next default). Use a
  detector or a skill-held list.

## Notable quotes (<=15 words each, at most 2)
- "If it says it's at 90% and I think it's at 60-70%, I tell it exactly that." (Leon Lin, f_00031)
- "the agent that built a design is the worst judge of it" [11:55]
