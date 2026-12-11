# "13 popular Claude skills on GitHub: does installing them really make a difference?" (Korean video) — Boss Only Talks (2026-11-25, 18:01, 122,942 views) — https://www.youtube.com/watch?v=fuNsKrTZTEQ
Trust: practitioner (same channel as src-youtube-boss-only-talks / 5xOdW1uoqLg). Signal 5/5: controlled with/without
A/B on Claude Opus 5.5 (effort high), identical prompts, no human intervention, most conditions run 3x and the median
reported, hidden test suites for coding, defect counts for 3D, explicit "price" (time x, API-equivalent cost x) kept
separate from the verdict, and caveats stated (single-run cases: img2threejs, sprite-gen, taste-skill, hallmark;
reruns may differ; stars as of Nov 2026). Still n<=3 per condition and one prompt per domain.

Overall verdict (frame f_00033 [17:27]): big 8, small 4, none 1.

| Repo | Domain | Stars (Nov 2026) | Verdict | Price (time / cost vs baseline) |
|---|---|---|---|---|
| img2threejs | three.js | 22k | big | 4x (7.2->29.2 min) / 4.9x, 1 run |
| threejs-game-skills | three.js | 3k | small | 2x (12->23 min) / 1.9x |
| godot-ai | Godot | 4k (3,645) | small | 1.1x / 1.3x |
| logo-design-skill | assets | 8k | big | 3.6x / 4.6x |
| sprite-gen | assets | 4k | big | ~1x / 1.8x + Codex usage, 1 run |
| mcp-for-blender | Blender | 35k | none (worse) | 0.6x / 0.9x |
| blender-skills | Blender | 3k | big | 2.3x / 2.2x |
| frontend-design | web | 199k | big | 2.1x / 2.6x |
| taste-skill | web | 120k | big | 3.1x / 6x, 1 run |
| hallmark | web | 59k | big | 2x / 4.6x, 1 run |
| chrome-devtools-mcp | web fix | 59k | small | slightly less than baseline |
| superpowers | coding | 324k | small | 1.7x (1.2->2.0 min) / 2.4x ($0.36->$0.87) |
| ponytail | coding | 197k | big | less time and less cost |

Install lines below are copied from the video description (author's wording: paste "<repo url> install it" into
Claude Code; plugins then `/reload-plugins` once).

## Items
- [NEW] strategy — A/B-test a skill/plugin before adopting it (with vs without, same prompt, median of 3)
  What: Run the identical one-line request in a clean Claude Code and in one with the skill installed, same model and
  effort, no human steering, 3 runs, take the median; grade with an objective check (hidden tests, defect counts, a
  fixed "AI tell" checklist, measured load time) and report time/cost multipliers separately from quality. Popularity
  (stars) did not predict effect: the 35k-star Blender MCP made output worse; superpowers (324k) only "small".
  Evidence: [00:26]-[00:48], description "Experiment method", f_00002, f_00033. Confidence: high
  Proposed entry: id=strat-ab-test-skill-before-adoption, tags a:meta a:testing o:claude-code t:skill t:verification,
  keywords_ko [skill comparison, skill evaluation, install effect, A/B test, skill verification, adoption decision], summary "Before adopting a skill, run the same
  prompt with and without it (same model, 3 runs, median), grade objectively and report time/cost separately."

- [NEW] skill — img2threejs (github.com/img2threejs/img2threejs)
  What: Photo -> three.js 3D model (game props). Test: one photo of a tin wind-up robot. Installed version matched the
  photo much better (large C-claws, glass goggle eyes, glossy red paint), built ~30 separate parts with an "exploded
  view"; baseline was decent but proportions/paint off. Verdict big; 7.2 -> 29.2 min (4x), cost 4.9x, single run.
  Needs Python + Node. Install: "github.com/img2threejs/img2threejs install it", then give a photo and ask for three.js 3D.
  Author: use when props must match a reference photo; skip if rough shape is enough.
  Evidence: [01:07]-[02:50], f_00004-f_00006. Confidence: med (1 run)
  Proposed entry: id=skill-img2threejs, tags a:creative-coding a:game-dev o:3d t:skill, keywords_ko [photo to 3D, three.js,
  3D model, game props, image-to-3D conversion], summary "Turns a reference photo into a part-by-part three.js 3D model; A/B: much
  closer to the photo but ~4x time and ~5x cost (1 run)."

- [NEW] skill — threejs-game-skills (github.com/majidmanzarpour/threejs-game-skills)
  What: Bundle of 9 skills that drive a browser game from design to QA; entry `/threejs-game-director` (or just ask for
  a game). Test: same one-line game prompt x3 each; all 6 games ran without errors with score/HP/game-over/retry.
  Game quality ~equal; difference is engineering: latest three.js (0.184) + TypeScript + Vite split files, tests
  (visual.spec.ts, qa/playtest.mjs keyboard play, touchtest.mjs), 10 self-screenshots in artifacts/qa, final-evidence.md.
  Baseline: 4 files with all of three.js pasted into one lib file (54,574 lines). Verdict small; 2x time, 1.9x cost.
  Author: install for games you will keep iterating on.
  Evidence: [02:56]-[04:10], f_00007-f_00008. Confidence: high
  Proposed entry: id=skill-threejs-game-skills, tags a:game-dev a:creative-coding o:browser t:skill t:verification,
  keywords_ko [web game, three.js game, game development, browser game], summary "9-skill three.js game pipeline (/threejs-game-director):
  same gameplay as baseline but TS/Vite structure, playtests and QA screenshots; ~2x time/cost."

- [NEW] mcp — godot-ai (github.com/hi-godot/godot-ai)
  What: Connects Claude to the open Godot editor so it can run the game and screenshot it. Test: empty Godot project,
  one-line game prompt x3. Installed side ran/screenshot-checked the game and never broke layout; baseline never looked
  at the screen (0 screenshots in 3 runs) and 1/3 runs had the title/pause menu glued to the left edge. Same game content
  and errors otherwise. Verdict small; 1.1x time, 1.3x cost. Requires Godot 4.7+, uv, enabling the plugin in
  Project Settings -> Plugins -> Godot AI; usage telemetry ON by default (author: may switch off).
  Install: "install github.com/hi-godot/godot-ai into this Godot project".
  Evidence: [04:24]-[05:50], f_00010-f_00012. Confidence: high
  Proposed entry: id=mcp-godot-ai, tags a:game-dev o:game-engine t:mcp t:verification, keywords_ko [Godot, Godot engine,
  game engine connection, Godot MCP], summary "Lets Claude drive the open Godot 4.7+ editor and screenshot its game; A/B: prevents
  occasional layout breakage at ~1.1-1.3x cost; telemetry on by default."

- [NEW] skill — logo-design-skill (github.com/kaankiziltug/logo-design-skill)
  What: Logo design that produces a deliverable kit. Test: indie game studio logo x3. Drawing quality similar; the
  skill made a dedicated small-size variant (baseline's moth turned to a purple blob at 16px), favicon set
  (favicon.ico, 16/32/48), apple-touch-icon, icon-192/512, site.webmanifest, head-snippet.html, 5 mockup slides
  (t-shirt, business card...) and guidelines.md — all 6 deliverable types in all 3 runs; baseline: 21 logo images only.
  Asks you to choose among 3 concepts mid-run. Verdict big; 3.6x time, 4.6x cost. Python needed; plugin ->
  `/reload-plugins`. Author: install when the logo will really ship (web/app/merch).
  Evidence: [06:01]-[07:20], f_00014-f_00015. Confidence: high
  Proposed entry: id=skill-logo-design, tags a:design a:branding o:image t:skill, keywords_ko [logo design, logo making,
  favicon, brand kit, app icon], summary "Logo skill that ships a usable kit (small-size variant, favicons, app icons,
  manifest, mockups, guidelines); A/B big at ~3.6x time / 4.6x cost."

- [NEW] skill — sprite-gen (github.com/aldegad/sprite-gen)
  What: Game sprite sheets by delegating drawing to an image model through Codex (needs a ChatGPT or Grok account):
  8-frame walk cycle on a pink chroma background, background removed, sliced per cell; 96px cells vs baseline 32px.
  Outputs sprite-sheet-alpha.png, manifest.json, exports/aseprite.json (Aseprite/Phaser), walk/idle preview GIFs,
  frames, raw prompts, qa-notes.md (self-noted "weak leg separation"). Baseline had Codex available too but drew pixels
  in code instead. Packaging was the same — "Claude does this without skills now" [08:09]. Asks style questions first.
  Verdict big; ~same time, 1.8x cost + Codex usage; single run.
  Evidence: [07:26]-[08:45], f_00016-f_00017. Confidence: med (1 run)
  Proposed entry: id=skill-sprite-gen, tags a:game-dev a:design o:image t:skill, keywords_ko [sprite, pixel art,
  game character, sprite sheet, walk animation], summary "Sprite-sheet skill that hands drawing to an image model via Codex
  (ChatGPT/Grok account), then cleans, slices and exports for engines; visibly better art."

- [NEW] skill — blender-skills (github.com/EL4CTEO/blender-skills)
  What: Blender skill pack with self-checks. Test: "game wooden crate, export FBX" x3. Overlapping-face (z-fighting)
  defects: blender-skills 1/0/0 (median 0) vs baseline 2..34 (median 22); also exported separate Unity and Unreal
  variants. Verdict big; 2.3x time, 2.2x cost. Requires Blender 5.2+. Install: "github.com/EL4CTEO/blender-skills install it".
  Evidence: [08:57]-[10:49], f_00019-f_00021. Confidence: high
  Proposed entry: id=skill-blender-skills, tags a:3d-modeling a:game-dev o:3d t:skill t:verification, keywords_ko
  [Blender, 3D modeling, game assets, FBX export], summary "Blender 5.2+ skill pack that self-checks meshes; A/B: z-fighting
  defects median 22 -> 0 on a game crate, ~2.2x cost."

- [NEW] mcp / anti-pattern — mcp-for-blender (github.com/ahujasid/mcp-for-blender; widely known as ahujasid/blender-mcp — name uncertain, taken from description)
  What: Claude sends commands to a live Blender window and watches it. Same crate test: defects 43/2/94 (median 43)
  vs baseline 22 — worse; faster (0.6x time, 0.9x cost). Needs addon.py installed/enabled in Blender; telemetry ON by
  default (author recommends turning it off). Only verdict "none" of 13 despite 35k stars. Author: use only when you
  want to iterate conversationally while watching Blender.
  Evidence: [09:10]-[10:55], f_00020-f_00021. Confidence: high (3 runs)
  Proposed entry: id=mcp-blender-mcp, status watch, tags a:3d-modeling o:3d t:mcp, keywords_ko [Blender MCP, Blender connection],
  summary "Live Blender control MCP (35k stars); A/B on a game crate: more mesh defects than plain Claude (median 43 vs
  22); prefer bpy scripting + blender-skills."

- [UPDATE strat-agent-readable-artifact-formats] strategy — Blender: bpy script/skill beats live MCP
  What: Entry lists "Blender via Python (bpy) ... or via a Blender MCP" as equivalent. Measured here: baseline Claude ran
  Blender headless via code (median 22 defects); the live MCP was worse (43); a skill with self-checks reached 0. Add:
  prefer headless bpy + checking skill; GUI-driving MCP is not a quality upgrade.
  Evidence: [09:25]-[10:15]. Confidence: high

- [UPDATE skill-anthropic-frontend-design] skill — frontend-design measured A/B
  What: Cafe homepage, scored on a 10-item AI-tell checklist: baseline 4 tells -> frontend-design 2 (still identical
  repeated cards and 0 real photos; emoji and low-contrast text gone). Sets fonts/colors first so the hero has a clear
  personality. 2.1x time, 2.6x cost — cheapest of the three web skills. Author: use for a fast first draft.
  Install as stated: "install frontend-design from github.com/anthropics/skills". 199k stars.
  Evidence: [11:09]-[12:00], [12:41]-[12:56], f_00024-f_00025, extra/fuN/t_690,t_698. Confidence: high (median of 3)

- [UPDATE skill-taste-skill] skill — taste-skill measured A/B
  What: Same cafe test: 4 -> 0 tells; real photos from the first screen (sourced 6 photos and built a photo-credits
  page); its bundled checker inspected the page in a browser 3 times. Slowest and costliest: 3.1x time, 6x cost; final
  browser check can add up to 10 minutes. Install as stated: "github.com/Leonxlnx/taste-skill install it". Single run.
  Author: use when you need a finished page with photos.
  Evidence: [12:01]-[12:20], [13:07], extra/fuN/t_724. Confidence: med (1 run)

- [NEW] plugin — hallmark (nutlope/hallmark)
  What: Web design plugin that asks you to pick 1 of 3 themes before building. Cafe test: 4 -> 0 tells, 3 real photos
  with credits, faster and cheaper than taste-skill (2x time, 4.6x cost). Node 18+. 59k stars. Single run.
  Install: `/plugin marketplace add nutlope/hallmark` then `/plugin install hallmark@hallmark`.
  Evidence: [12:20]-[12:35], [13:07], extra/fuN/t_742, description. Confidence: med (1 run; repo not verified)
  Proposed entry: id=plugin-hallmark, tags a:design a:frontend o:web-ui t:plugin t:skill, keywords_ko [homepage design,
  web design, theme selection, landing page, remove AI tone], summary "Theme-first web design plugin (pick 1 of 3 themes); A/B cafe site: AI
  tells 4 -> 0 with real photos, cheaper than taste-skill (2x time, 4.6x cost)."

- [NEW] strategy — 10-item "AI tell" checklist for generated web pages
  What: Objective grading list used in the test: (1) purple gradient, (2) emoji icons, (3) default font, (4) centered
  hero + 2 buttons, (5) 3-4 identical repeated cards, (6) zero real photos, (7) invented numbers/testimonials,
  (8) same-template sections repeated, (9) low-contrast text, (10) horizontal overflow on mobile. Usable as a
  pass/fail rubric for any design skill or a blind critic. Overlaps impeccable's `detect` and unslop's 64-tell list.
  Evidence: [11:27], extra/fuN/t_690.jpg, t_698.jpg. Confidence: high
  Proposed entry: id=strat-ai-ui-tells-checklist, tags a:design a:frontend a:code-review o:web-ui t:verification,
  keywords_ko [AI tone, remove AI feel, design checklist, slop, web design review], summary "Ten checkable AI-look tells (purple
  gradient, emoji icons, identical cards, no real photos, fake stats, low contrast...) to grade generated UI."

- [UPDATE mcp-chrome-devtools] mcp — measured A/B on a performance-fix task
  What: Slow/occasionally broken bakery page with 6 planted problems (huge images, render-blocking code, script-order
  bug...). Both fixed all 6 and first paint went 8.8 s -> <0.5 s. Difference is evidence: with the MCP Claude opened
  Chrome and measured (first paint 1272 ms -> 8 ms, CLS 0); baseline explained via file sizes (images 18 MB -> ~850 KB)
  and wrote it could not compare timings because the browser tool couldn't run in its sandbox. Slightly less time and
  cost. Verdict small. Telemetry ON by default (author: turn off). Install as stated: give repo URL, then
  `/reload-plugins`; needs Chrome.
  Evidence: [13:16]-[14:37], f_00026-f_00027. Confidence: high

- [UPDATE plugin-superpowers] plugin — measured A/B on a feature task
  What: "Add due-date/recurring features from requirements.md (Korean-named file) to the todo app". Superpowers showed a design and waited for
  approval, then wrote failing tests first. Median of 3: hidden tests 20/20 both; changed lines 116 vs 106; self-written
  tests 18 vs 33 (1.8x; month-end, leap year, save/load cases); time 1.2 -> 2.0 min; cost $0.36 -> $0.87. Verdict small
  (same result + tests and a design checkpoint). Author: install for large, long-lived work; not for a small feature.
  Evidence: [14:46]-[16:05], f_00029-f_00030. Confidence: high

- [NEW] skill — ponytail (github.com/DietrichGebert/ponytail)
  What: Code-minimizing skill; prefix the request with `/ponytail`; levels lite / full / ultra. Same todo-app task:
  hidden tests 20/20 both, but changed lines 116 -> 52, with less time and lower cost. Trade-off it disclosed itself:
  it added a `monthDay` field instead of the baseline's hidden `anchorDay`, and warned that strict shape checks on
  {id,title,done,due,repeat} would fail for monthly tasks. Writes slightly fewer self-tests (ask separately if needed).
  197k stars. Author: install when Claude's code keeps bloating.
  Evidence: [16:10]-[17:22], f_00031-f_00032, extra/fuN/t_1010.jpg. Confidence: high (median of 3)
  Proposed entry: id=skill-ponytail, tags a:coding a:refactoring o:codebase t:skill, keywords_ko [code reduction, concise code,
  code diet, prevent over-implementation, ponytail], summary "/ponytail (lite/full/ultra) makes Claude write minimal code; A/B: same
  20/20 hidden tests with 116 -> 52 changed lines, less time and cost."
  Note: different from skill-caveman (that trims prose/output tokens, ponytail trims the code diff).

- [NEW] anti-pattern — Trusting GitHub stars / installing many popular skills blindly
  What: Effect was uncorrelated with stars (35k Blender MCP worse; 324k superpowers small) and most "big" skills cost
  2-6x. Install per task type, not globally. Also check telemetry defaults: godot-ai, mcp-for-blender and
  chrome-devtools-mcp send usage stats by default.
  Evidence: [17:27]-[17:52], description. Confidence: high
  Proposed entry: fold into strat-ab-test-skill-before-adoption (Notes: per-task install + telemetry check).

- [KNOWN feat-plugins-marketplaces] feature — install by pasting a repo URL to Claude, then /reload-plugins
  What: Author installs everything by saying "<github url> install it"; plugins need `/reload-plugins` once. Entry already
  covers `/plugin install <git url>` and notes that since v2.1.339 installs apply without /reload-plugins — the video's
  advice may be slightly outdated.
  Evidence: [00:52], description. Confidence: med

- [KNOWN model-claude-opus-5-5] model — Opus 5.5 effort high used as the test default. Nothing new.

- [UPDATE src-youtube-boss-only-talks] source — add this video as a second high-signal digest (controlled A/B of 13
  skills with medians, costs, hidden tests). Raises the channel's trust for skill-adoption evidence.

## Outdated / superseded claims
- strat-agent-readable-artifact-formats presents a Blender MCP as an equal option to bpy scripting; this A/B shows the
  live-control MCP produced more defects than plain Claude.
- "After installing a plugin run /reload-plugins" — per the ontology, not needed since Claude Code v2.1.339 (minor).
- Implicit "popular = useful": star counts did not predict measured effect.

## Notable quotes (<=15 words each, at most 2)
- "These days Claude takes care of all this even without skills." [08:09]
- "Even the high-impact ones mostly cost more time and money, so pick and install only for the work that needs them." [17:45]
