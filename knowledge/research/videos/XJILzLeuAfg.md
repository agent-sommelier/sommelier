# "I found them after 1,000 hours of Claude Code, wow: 8 'crazy skills' the whole world is raving about" (Korean video) — Eralnam, the guy who explains AI simply (channel brands itself "Boston Builder"; 2026-11-25, 23:13, 177,645 views) — https://www.youtube.com/watch?v=XJILzLeuAfg
Trust: influencer (non-developer audience); signal quality 2/5 — all 8 skills are already in the ontology with the same
repos; the video adds exact install lines (description), a few hands-on numbers, and one useful anti-pattern (overlapping
skills). Repos/commands below are copied from the video description and on-screen terminal frames.

## Skill list (exact names, repos, install lines as given)
| # | Skill | Repo | Install (description) | Invocation | Ontology |
|---|---|---|---|---|---|
| 1 | grill-me (in Matt Pocock's pack, "38 skills", ~320K stars claimed) | github.com/mattpocock/skills | `claude plugin install mattpocock-skills@claude-plugins-official` (terminal f_00004) | user-invoked only: `/grill-me` | KNOWN skill-pocock-grill-me |
| 2 | Ponytail (196K stars, +27K in a month claimed) | github.com/DietrichGebert/ponytail | `claude plugin marketplace add DietrichGebert/ponytail` + `claude plugin install ponytail@ponytail` | always on; `/ponytail off`, `/ponytail` to re-enable | KNOWN skill-ponytail |
| 3 | UI UX Pro Max (150K+ stars) | github.com/nextlevelbuilder/ui-ux-pro-max-skill | `claude plugin marketplace add nextlevelbuilder/ui-ux-pro-max-skill` + `claude plugin install ui-ux-pro-max@ui-ux-pro-max-skill` | auto on design tasks | KNOWN skill-ui-ux-pro-max |
| 4 | Marketing Skills (Corey Haines, 53 skills, 60K+ stars) | github.com/coreyhaines31/marketingskills | `claude plugin marketplace add coreyhaines31/marketingskills` + `claude plugin install marketing-skills@marketingskills` | auto-selects sub-skill | KNOWN skill-marketingskills |
| 5 | Humanizer (70K+ stars) | github.com/blader/humanizer | `claude plugin marketplace add blader/humanizer` + `claude plugin install humanizer@humanizer`; older than CC 2.1.142: `npx skills add blader/humanizer --global --agent claude-code` | "remove the AI tone from this text" | KNOWN skill-humanizer |
| 5-1 | im-not-ai (Korean humanizer) | github.com/epoko77-ai/im-not-ai | `claude plugin marketplace add epoko77-ai/im-not-ai` + `claude plugin install humanize-korean@im-not-ai` | | KNOWN skill-im-not-ai |
| 6 | Claude-Mem (110K+ stars) | github.com/thedotmack/claude-mem | `npx claude-mem install` | automatic | KNOWN plugin-claude-mem |
| 7 | Archify (98K stars) | github.com/tt-a1i/archify | paste: "Install Archify for me by reading https://raw.githubusercontent.com/tt-a1i/archify/main/llms.txt" | auto (Skill(archify) shown f_00025) | KNOWN skill-archify |
| 8 | HyperFrames (HeyGen, 87K stars) | github.com/heygen-com/hyperframes | `claude plugin marketplace add heygen-com/hyperframes` + `claude plugin install hyperframes@hyperframes` | | KNOWN skill-hyperframes |
Tip given for every install: if `claude` is not recognized in PowerShell (f_00008 shows the cmdlet error), paste the command into the Claude app's Code tab and ask Claude to run it; fully restart Claude Code after installing; verify with `/` + name in the Code tab.

## Items
- [KNOWN skill-pocock-grill-me] skill — grill-me: Claude interviews you before building; user-invoked only (`/grill-me`); plugin bundles the whole Pocock pack.  Evidence: [02:24]-[05:49], f_00004, f_00012 (README "User-invoked ... Model-invoked" split)  Confidence: high
- [UPDATE skill-ponytail] skill — Ponytail ("lazy senior dev": reuse before writing)
  What: adds to entry: (1) toggle `/ponytail off` / `/ponytail` (always-on by default); (2) creator demo: date picker 323 lines -> 31 lines by using the browser's native date input; (3) dispute: author claims -26% cost, an unnamed independent test found ~-10%; star growth was questioned as inflated (unproven, the video says). Entry currently cites the -26% vendor number plus our own A/B; add the ~10% third-party figure as a caution.  Evidence: [05:52]-[08:30], f_00009 (star history), f_00015 (323 vs 31 lines)  Confidence: med (the ~10% source is not named)
- [KNOWN skill-ui-ux-pro-max] skill — auto-triggers on UI work; claims 194 industry rule sets/palettes and 74 font pairings; picks a style direction and an "avoid" list before building (pink+lavender, no neon/dark for a salon site). Free base version; paid tier adds logo/brand.  Evidence: [08:32]-[10:13], f_00014  Confidence: med (numbers are the video's)
- [UPDATE skill-marketingskills] skill — plugin install route
  What: entry lists `npx skills add ... --list`; video gives the marketplace route `claude plugin marketplace add coreyhaines31/marketingskills` + `claude plugin install marketing-skills@marketingskills`, which installs all 53 (entry warns all-at-once adds many trigger descriptions). Demo: given only "ebook 'First steps to a side hustle with AI', readers 30-40s office workers" it produced 3 headlines with reasons (small believable numbers beat "10M won/month").  Evidence: [10:43]-[12:22], f_00016  Confidence: med (verify plugin name in repo before recording)
- [UPDATE skill-humanizer] skill — voice-sample tip
  What: paste 2-3 sentences of your own writing ("this is how I usually write; polish the draft below using this tone") so the rewrite matches your sentence length, rhythm and pet phrases; facts/numbers unchanged. Also: a Chinese-language fork has 20K+ stars (unnamed).  Evidence: [14:41]-[15:07], f_00021  Confidence: med
- [KNOWN skill-im-not-ai] skill — Korean humanizer targets translationese ("by means of AI technology" -> "with AI"), deletes boilerplate conclusions, keeps facts.  Evidence: [13:39]-[14:39]  Confidence: high
- [UPDATE plugin-claude-mem] plugin — install line + trial caveat
  What: alternative installer `npx claude-mem install`; installer shows email login + 30-day trial, choosing the trial leads to a payment-method screen; skipping it works and summarization then uses your own Claude plan usage. `<private>` tags keep secrets out of memory.  Evidence: [15:46]-[17:45], f_00024  Confidence: med (entry already has the trial; add the npx route and payment screen)
- [KNOWN skill-archify] skill — clickable single-file HTML diagram of a process/plan/codebase; demo of a salon booking flow incl. 3-hour cancel window and no-show handling.  Evidence: [17:50]-[19:14], f_00025, f_00026  Confidence: high
- [UPDATE skill-hyperframes] skill — render-time data point
  What: a 6-second channel intro (3-color palette, bouncing mascot, light sweep over text; one refinement round) took ~3.5 min to render to MP4; start with short clips.  Evidence: [19:22]-[21:00], f_00027, f_00028  Confidence: med
- [UPDATE src-skills-sh] source — leaderboard snapshot + install counts vs quality
  What: skills.sh frame (late Nov 2026): 1,492,591 skills all-time; top: find-skills (vercel-labs/skills) 4.5M, hyperframes-cli 1.7M, agent-browser (vercel-labs) 1.6M, hyperframes 1.6M, grill-me 1.6M, design-mobile-apps (designed-by-ai/skills) 1.6M, media-use (heygen-com/hyperframes) 1.5M. Checked 2026-12-11: designed-by-ai/skills has 60 GitHub stars and is a vendor skill for Sleek (sleek.design, needs SLEEK_API_KEY, Pro $69/mo; README installs from sleekdotdesign/agent-skills) - a #6 slot with 1.6M installs but 60 stars supports the entry's "counts are gamed/inflated" caveat.  Evidence: [22:30] f_00030; gh api  Confidence: high (frame) / med (interpretation)
- [NEW] anti-pattern — Installing many similar skills makes the wrong one trigger
  What: with several design skills installed, a different design skill than the intended one fired first; overlapping descriptions compete. Install one skill per job, remove near-duplicates, or invoke explicitly by `/name`.  Evidence: [21:45]-[22:09]  Confidence: med (single anecdote, but consistent with how skill descriptions are matched)
  Proposed entry: id=strat-one-skill-per-job-avoid-overlap, tags a:meta o:claude-code t:skill t:context-management, keywords_ko [skill conflict, skill overlap, skill cleanup, too many skills, wrong skill, skill selection], summary "Overlapping skills compete for the same trigger; keep one skill per job, remove near-duplicates, call the wanted one by /name." Related: strat-kb-skill-description-triggers (author side), strat-ab-test-skill-before-adoption.
- [KNOWN skill-find-skills] skill — visible at #1 on skills.sh (4.5M).  Evidence: f_00030  Confidence: high

## Outdated / superseded claims
- None claimed. Implicit: pre-2.1.142 Claude Code needs the `npx skills add` route for Humanizer.

## Notable quotes (<=15 words each, at most 2)
- "a master who is lazy but not irresponsible" [07:25] (Ponytail's pitch)
- "Using the one that fits you, properly, matters far more" [22:04]
