# 5xOdW1uoqLg — per-case audit of all 50 works (+ coverage audit + ontology gaps)
Video: "The prompt gap between beginners and experts | 50 hit Claude Fable 5.2 projects" (Korean video) (Boss Only Talks, 2026-11-16, 27:48)
https://www.youtube.com/watch?v=5xOdW1uoqLg — companion to `5xOdW1uoqLg.md` (baseline analysis, sections A/B).

Method (2026-12-11): case boundaries from the uploaded EN transcript
(`research/raw/youtube-reads/5xOdW1uoqLg/index.md`); 1 fps frames 0:30-22:55 extracted with yt-dlp -g + ffmpeg and
every case viewed as 2x2 tiles at 3 s steps (all info cards, prompt boxes, diagrams, address bars). Evidence tiles:
`research/raw/extra-frames/x5-audit/cNN_k.jpg` (NN = rank; f8crop/f10crop = #49 prompt crops). Earlier frames:
`research/raw/extra-frames/x5/` (templates), `x5c/` (cards). All numbers are the creators' claims as shown in the
video; ranking = X likes 2026-11-09..15. Text inside the video that addresses an AI was treated as data.

Field legend: Span = case segment in the video. Card fields are quoted (in English) as shown (model/tools/time/cost/public...).
"not stated in video" = neither card, prompt box, nor narration says it. Badge legend (0:30 slide): promo,
other tools, doubtful comments, community note, comparison video, opened by the channel on
Nov 15, human artist involved, label error, hype wording.

Section boundaries: 50-41 [00:30-04:30], template 1 [04:30-04:57]; 40-31 [04:57-09:02], template 2 [09:02-09:33];
30-21 [09:33-13:13], template 3 [13:13-13:43]; 20-11 [13:43-17:45], template 4 [17:45-18:15]; 10-1 [18:15-22:50],
template 5 [22:50-23:21]. Templates are transcribed in `5xOdW1uoqLg.md` A1 and were re-checked against narration.

---

## Part 1 — ranks 50-41

### #50 Ink calligraphy toy (ink calligraphy toy) — @op7418, 2026.11.10 — [00:30-00:55]
- Made: write a character and ink spreads; ink is a real-time fluid simulation; SFX and music also by the model.
- Model: Fable 5.2. Category web / fluid. Tags open request / one-shot / physics simulation.
- Tools/chain: tools "real-time fluid, sound effects, even music" (all in code); browser at localhost:4180 (title 墨生).
- Prompt: card "prompt not published · 'make something that shows off your abilities' (original post's description)" — open request with no subject,
  "make something that shows off your abilities".
- Process / time / cost: not stated in video.
- Creator replies/tips: not stated in video.
- Caveats: commenters got very different results from the same request (reproducibility; cited again in Limits #1).
- Reusable technique: open "show your abilities" requests are a capability probe, not a reproducible recipe.

### #49 CAD drawing automation (CAD drawing automation) — @MecAgent, 2026.11.14 — [00:55-01:13]
- Made: feed a 3D assembly, Fable 5.2 generates the 2D manufacturing drawings.
- Model: Fable 5.2. Category tools / CAD. Tags driving external tools / combining other AI tools. Badge promo "official CAD company account".
  Term CAD.
- Tools/chain: tools "the company's own CAD software" — the company's in-house agent driving SolidWorks (side panel
  "What would you like to build? ... We'll build it together in SolidWorks.").
- Prompt (on screen, verbatim): "Generate the drawings for all the parts in my assembly. I want it to be
  manufacturable." Attached folder `differential-gear-system-5…`; effort selector "High". Panel suggestions: "Create
  a part from a sketch", "Check a drawing against company standards", "Review an assembly against company standards".
- Process / time / cost: not stated in video.
- Creator replies/tips: not stated in video.
- Caveats: promo account; some countered that CAD already has automatic drawings.
- Reusable technique: state the acceptance criterion in the request ("manufacturable") when an agent drives a
  domain tool.

### #48 Voxel engine (voxel engine) — @mattshumer_, 2026.11.10 — [01:13-01:37]
- Made: a voxel engine from a single prompt, still playable on the web.
- Model: Fable 5.2. Category game / engine. Tags one-shot / iterative improvement / size & performance optimization. Terms voxel, reasoning effort.
- Tools/chain: card prompt "one"; public "play at spawn.co".
- Prompt: not shown (single prompt, text not stated in video).
- Process: model reportedly ran its own loop improve quality -> optimise -> improve quality.
- Time / cost: not stated in video.
- Creator tips: (1) building something big in one prompt needs a perfect prompt; (2) tip "low or medium reasoning effort is
  enough" — low or medium effort is usually enough.
- Caveats: none flagged.
- Reusable technique: let the model alternate quality and optimisation passes; don't default to max effort.

### #47 Planet-exploration shooter (alien-planet shooter) — @camperaigg, 2026.11.14 — [01:37-02:02]
- Made: three.js FPS from one image.
- Model: Fable 5.2 · medium (medium effort). Category game. Tags giving reference material / combining other AI tools / one-shot.
  Badge doubtful comments "comments asking 'really 30 minutes?'". Terms three.js, reasoning effort.
- Tools/chain: image AI -> Claude Code; tools "three.js · 1 reference image".
- Prompt (on screen, verbatim): ① image AI "Generate a Game UI of a FPS taking place in an alien planet, bright
  colors" ② Claude Code "Use this image and make a playable Game in 3js."
- Process: two steps (image first, then one line). Colours and layout live in the image.
- Time: 30 min (doubted). Cost: about $13 at API rates.
- Public: public "open source planned" (open source planned).
- Caveats: comments question the 30 min.
- Reusable technique: image-first build (template 1-01).

### #46 Robot-arm painting comparison (robot-arm painting comparison) — @ariszotle, 2026.11.10 — [02:02-02:23]
- Made: the same real robot arm driven by Fable 5.2 and GPT-6 Astra, each painting The Starry Night.
- Model: Fable 5.2 vs GPT-6 Astra. Category robotics. Tags same-condition comparison / driving external tools. Badge comparison video
  "same robot arm, two models".
- Tools/chain: equipment "a real robot arm (YAM)"; overhead + wide cameras, per-model THINKING captions, playback 61x;
  "Bronti Labs" logo.
- Prompt (on screen): "PROMPT: Paint the Starry Night" (same prompt for both).
- Process: conditions "same prompt · human intervention disclosed" — human help (reinserting brushes, refilling paint) disclosed.
- Time / cost: not stated in video.
- Public: public "robot try-it link".
- Verdict: Astra still leads at robot tasks.
- Reusable technique: fair model comparisons need the same hardware, same prompt and disclosed human interventions.

### #45 Rack-flipping shopping site (rack-flipping shop) — @viktoroddy, 2026.11.15 — [02:23-02:42]
- Made: shopping site where you flip clothes on a rack (demo "TALUS virtual store": pegboard caps, jacket rack,
  product popover with size, qty, Add to bag).
- Model: Fable 5.2. Category web. Tag up-front design. Badge promo "points to the creator's site".
- Tools/chain: not stated in video.
- Prompt: concept "racks instead of a grid" (one-line concept); full prompt on the creator's paid site (public "prompt
  (creator's paid site)").
- Process / time / cost: not stated in video.
- Caveats: practitioners say it is unlikely to drive purchases; on phones only a few garments are visible.
- Reusable technique: one strong interaction concept can drive a whole UI, but check conversion and mobile.

### #44 From storyboard to animation (storyboard to animation) — @EHuanglu, 2026.11.15 — [02:42-03:09]
- Made: short animated film "SUN SALUTATION" (husky, frog, hyenas, wolves; African savanna) from a director's
  storyboard (on-screen sheet "Film director's draft storyboard (previs)", character design & casting reference).
- Model: Fable 5.2 (script & direction) + video model. Category video. Tags combining other AI tools / driving external tools / up-front design.
  Badge other tools "footage generated by Seedance 2.5". Term MCP.
- Tools/chain: tools "filmera.ai MCP · Seedance 2.5" — Fable wrote the script, read the storyboard, planned the
  workflow; Seedance 2.5 inside Filmera (via MCP) generated the video.
- Prompt: not shown.
- Creator reply (on screen, verbatim): "need to write 'acting' for each character … dynamic and match animation
  character in Pixar/disney" (asked why motion looked robotic). Face consistency: a character sheet.
- Time / cost: not stated in video.
- Caveats: the visuals are the video model's work (Limits #6).
- Reusable technique: write per-character acting directions + use a character sheet (template 1-03).

### #43 A bedroom made in code (bedroom in code) — @LexnLin, 2026.11.13 — [03:09-03:29]
- Made: photoreal bedroom from three.js code only.
- Model: Fable 5.2. Category 3D. Tags procedural generation / up-front design / visual feedback loop. Terms texture, path tracing.
- Tools/chain: tools "three.js only · no 3D assets or textures"; lighting "pre-baked with path tracing" — skylight pre-baked with
  path tracing, so it looks real on laptop GPUs.
- Prompt: not shown. Public rules: fix the random seed; every dimension in metres.
- Time / cost: not stated in video. Public: code repository.
- Reusable technique: bake expensive light offline; deterministic seed + metric units.

### #42 A city built by 10 agents (city built by 10 agents) — @higgsfield_ai, 2026.11.10 — [03:29-04:10]
- Made: city scene; scale windows 4,560 · cars 858 · people 2,259.
- Model: Fable 5.2. Category 3D. Tags task decomposition / up-front design / visual feedback loop. Badges promo "official company account";
  label error "'Fable 5.5' in the video is a typo; the post says 5.2". Term subagent.
- Tools/chain: tools "Blender · Higgsfield MCP"; Blender collections CC_Streets, CC_HeroTower, CC_RightBlock,
  CC_WedgeSignage, CC_CityFill, CC_RooftopKit, CC_Vehicles, CC_Atmosphere, CC_Camera.
- Structure diagram "structure diagram · #42 — 1 main agent + 10 subagents": main agent writes one layout file in
  metres (streets, building heights, sun position, camera), grey-box blockout, 30-second preview render tool ->
  ten in parallel: tower, brick buildings, rooftops, billboards, rest of city, streets, vehicles·people,
  atmosphere, camera·colour grade, materials.
- Rules on the diagram: edit only your own file / do not copy numbers, load them from the layout file / each renders a preview
  with its shot camera and compares it to the plan / do not build details smaller than 2 pixels on screen.
  Source note: "summary prompt from the company blog (not the original conversation verbatim)".
- Details: windows offset by millimetres; 5% of roof tiles removed on purpose; parts fit on first try.
- Company tip: try lighting first — one low sun + light haze beats more detail.
- Time / cost: not stated in video. Public: process thread.
- Caveats: promo; the prompt is a blog summary, not the real conversation; model-version label error in the clip.
- Reusable technique: layout contract + file ownership (template 1-02), per-agent preview through the shot camera,
  2-px detail floor.

### #41 Da Vinci's flying machine (da Vinci flying machine) — @higgsfield_ai, 2026.11.10 — [04:10-04:30]
- Made: da Vinci ornithopter built in 3D, stress-tested in physics, redesigned.
- Model: Fable 5.2. Category 3D / simulation. Tags physics simulation / iterative improvement. Badge promo "includes a trial ad".
- Tools/chain: sim UI "ornithopter_flight_test.study" (joints 2412, broken joints by type, STRONGEST BREAK,
  STRUCTURAL FAILURE); Claude app project "flying machine sketches".
- Prompt (on screen, verbatim): "Build me Leonardo da Vinci's flying machine" -> "Starting work"; later turns show
  new versions and "It works now."
- Process: order "3D model → physics strength test → redesign" (build, test, fix).
- Time / cost: not stated in video. Not public: "physics engine · test results".
- Caveats: engine and results unshared; post ends in a free-trial ad.
- Reusable technique: build -> simulate -> redesign loop with a measurable failure signal.

---

## Part 2 — ranks 40-31

### #40 A music-production program the AI uses (DAW the AI uses) — @The_Alex, 2026.11.10 — [04:57-05:25]
- Made: open-source DAW that Claude opens and layers tracks in (patterns Piano hook, Kick and 808, Drums A/B ...;
  sections Intro/Drop/Break/Outro; automation lanes).
- Model: Fable 5.2. Category music / tools. Tags up-front design / verify with numbers / task decomposition. Terms DAW, JSON.
- Tools/chain: no extra connector — the song file is JSON the AI reads and writes.
- Prompt: not shown. Time / cost: not stated in video. Public: open source.
- Process: features verified by measurement, not by ear.
- Reusable technique: give agents a text file format they can edit directly instead of a connector.

### #39 97-kilobyte undersea world (97 KB undersea) — @Octoberry (reposter), 2026.11.15 — [05:25-05:52]
- Made: one 97 KB HTML file with kelp forest, fish schools, stone whale-tail sculpture.
- Model: Fable 5.2. Category 3D. Tags visual feedback loop / up-front design / verify with numbers. Badge opened by the channel
  (address noniv.github.io/abyssal-garden). Poster "account that shared it (not the creator)".
- Tools/chain: tools "1 HTML file · 97KB · no external assets"; WebGPU, no engines.
- Prompt (on screen, verbatim lines): 'Iterate until it reports nothing above "minor".' and 'DONE WHEN: both
  verification gates pass.' Full prompt.txt structure in `5xOdW1uoqLg.md` A4 3/4 (PRIORITIES, CONSTRAINTS,
  TARGET RTX 5070 Ti 2560x1440 <= 11 ms, VERIFICATION, DONE WHEN).
- Time / cost: not stated in video. Public: GitHub · full prompt.
- Reusable technique: spec prompt with priorities, numeric target, blind critic and done condition (template 2-02).

### #38 Jet assembly (jet assembly) — @higgsfield_ai, 2026.11.10 — [05:52-06:17]
- Made: a jet assembling itself; scale parts 931 · rivets 24,260.
- Model: Fable 5.2. Category 3D / video. Tags up-front design / visual feedback loop / verify with numbers. Badges promo "official company
  account"; other tools "music & mechanical sounds by ElevenLabs". Terms rendering, ffmpeg.
- Tools/chain: tools "Blender · Higgsfield MCP · Cycles"; ElevenLabs for music/mechanical SFX. The Blender viewport
  shows about nine named agent cursors working at once (lena, ines, noor, ada, juno, ravi, mika, theo, sven) and an
  Exploded View panel (not narrated).
- Prompt: public "full instructions" (higgsfield.ai blog "a-931-part-jet-that-builds-itself..."); text not shown.
- Company tips: lock the scope first (changing length/part count mid-way cost an hour); three final-quality stills
  approved before animation; ffmpeg measured flicker because the agent can't see motion.
- Time / cost: not stated in video.
- Reusable technique: freeze scope, approve stills before motion, instrument motion with ffmpeg.

### #37 1950s-style two-storey house (1950s two-storey house) — @calebfahlgren, 2026.11.12 — [06:17-06:40]
- Made: Nuketown-style house, three.js, 1,674 objects (A4).
- Model: Fable 5.2. Category 3D. Tags visual feedback loop / task decomposition / long autonomous run. Term subagent.
- Tools/chain: tools "three.js · headless Blender"; HF Jobs GPU for rendering (prompt).
- Prompt (on screen, verbatim core): "send me screenshots as you build it and use subagents ot critique." Full text
  in A4 2/4.
- Diagram "structure diagram · #37 — build, capture, get critiqued, fix": ① build (Fable 5.2, one subagent per room)
  -> ② screenshot (taken while building, sent) -> ③ critique (subagent looks at the screen and points out issues)
  -> ④ fix (fix flagged spots first). "When to stop — end condition from the #39 prompt: when a critic who cannot see the code
  raises no issue bigger than 'trivial'".
- Time: several hours; hit the daily limit and continued next day. Cost: about $315 at API rates.
- Public: full prompt & data. One subagent per room was the model's own decision.
- Reusable technique: build-shoot-critique-fix loop (template 2-01).

### #36 Rooftop pickleball game (rooftop pickleball) — @chongdashu, 2026.11.10 — [06:40-07:03]
- Made: Unreal 5.9 game (controls SHIFT RUN / Z DRIVE / X DINK).
- Model: Fable 5.2. Category game. Tags combining other AI tools / driving external tools / up-front design. Badge other tools
  "Unreal 5.9 · Tripo". Term Blueprint.
- Tools/chain: Claude Code -> Unreal 5.9 + Blender (props) + Tripo (characters); concept art by image generation;
  ElevenLabs sound.
- Prompt: not shown. Time / cost: not stated in video. Public: play link.
- Key choice: logic "C++ instead of Blueprints" so the AI can read and compare code.
- Reusable technique: prefer text-native representations (C++ over visual graphs) when an agent maintains them.

### #35 Volume slider (volume slider "Daybreak Switch") — @vib3coded, 2026.11.10 — [07:03-07:30]
- Made: glass-capsule knob over a pixel-art room; knob position = time of day = story; music builds in layers.
- Model: Fable 5.2. Category web. Tags up-front design / one-shot / shaders. Terms WebGL2 · Web Audio.
- Tools/chain: WebGL2 + Web Audio, no libraries.
- Prompt (on screen, first sentence verbatim): 'Make "Daybreak Switch", No. 062 in a series of web material
  studies … (no libraries; raw WebGL2 + Web Audio + a 2D pixel buffer)'. ~6,000-char spec, anatomy A4 4/4.
- Time: 10 min. Cost: $8.43. Public: full prompt.
- Reusable technique: numbers for materials and sound; a single backbone mapping (control = time = narrative).

### #34 Half-day 3D action game (half-day wuxia action game 雾锁山门) — @op7418, 2026.11.12 — [07:30-07:58]
- Made: wuxia 3D action game.
- Model: Fable 5.2. Category game. Tags making a skill / visual feedback loop / combining other AI tools. Badges other tools
  "Tripo · Jimeng"; opened by the channel. Term skill.
- Tools/chain: tools "Tripo · Jimeng command line".
- Prompt: not shown. Skill first sentence (on screen, Chinese verbatim): "这类项目失败的原因几乎从来不是代码写不出来，
  而是没人看过画面、没人听过声音、没人真的按过键。"
- Process: not one-shot — the creator played it 7 times flagging problems, then packaged the experience as a skill.
- Time: about 6 hours. Scale: 450M tokens (the original post's "4.5B" is a typo) · HTML 30MB. Cost: not stated in video.
- Public: play link · skill (address op7418.github.io/guizang-game-skill).
- Reusable technique: turn human playtest findings into a skill that forces look/listen/press checks.

### #33 Glowing shader effects (glowing booster shader effects) — @Dstudio_ai, 2026.11.13 — [07:58-08:22]
- Made: glowing booster effects on a 3D VRM avatar (白雪ルナ).
- Model: Fable 5.2. Category 3D effects. Tags combining other AI tools / human finishing / driving external tools. Badge other tools
  "character Tripo · Blender MCP". Terms shader, VRM.
- Tools/chain: tools "self-made kit · Tripo · Blender MCP"; creator never opened Blender.
- Prompt (on screen): earlier instruction "Use models made in Tripo for about 90% of it". Japanese chat visible: the
  user asked for a mode that makes the added shaders easy to see (dark shader except glow/effects); the agent added an
  "エフェクトだけ見る" viewer mode in fx-preview.html (localhost:8766), rebuilt the Blender file with the same values,
  and exposed plume length as `build_fx.py PLUME_LEN (0.14)`.
- Process: tuning "effect length set by a human with sliders" — tunables exposed as sliders for the human.
- Time / cost: not stated in video.
- Caveats: when the model built everything itself, the creator had to impose the 90% Tripo ratio.
- Reusable technique: specialist generator for assets with a fixed reuse ratio; expose tunables as sliders.

### #32 Babylon, 600 BC (Babylon 600 BC) — @literallydenis, 2026.11.12 — [08:22-08:41]
- Made: explorable Babylon with in-scene captions (e.g. Ishtar Gate double gate; South Palace about 600 rooms; "Heights
  and the number of animal rows are reconstructed"); camera presets PANORAMA...NIGHT; light GOLDEN/AFTERNOON/MORNING/BLUE.
- Model: Fable 5.2 · agent swarm. Category 3D / history. Tags giving reference material / visual feedback loop / long autonomous run.
  Badge doubtful comments "same shapes repeated".
- Tools/chain: tools "three.js · historical sources · plans".
- Prompt: not shown. Time: 8 hours. Cost: not stated in video. Not public: "list of reference sources".
- Process: Fable reportedly looked up history texts and plans and fixed the scene against them.
- Caveats: identical buildings in a grid; sources undisclosed.
- Reusable technique: ground historical scenes in sources and label reconstructed parts on screen.

### #31 3D diary (3D paper diary) — @Xian0063, 2026.11.11 — [08:41-09:02]
- Made: 2027 ring planner with stickers, washi tape, stamps in 3D on the web.
- Model: Opus 5.5 -> Fable 5.2. Category web. Tags splitting work across models / giving reference material / combining other AI tools. Badge opened
  by the channel (address xianxie6.github.io/animals-planner-2027).
- Tools/chain: image prompts (7) for assets.
- Process: usage was limited, so Opus 5.5 made every feature work first; Fable 5.2 then polished only materials
  against video of a real diary ("making it work" vs "making it look real" solved separately).
- Prompt: not shown (7 image prompts public). Time / cost: not stated in video.
- Public: play link · 7 image prompts.
- Reusable technique: cheap model first, expensive model for final polish against real footage (template 2-03).

---

## Part 3 — ranks 30-21

### #30 Nature scene preview (nature scene preview) — @polinaaAi, 2026.11.10 — [09:33-10:00]
- Made: game-like FPS nature video.
- Model: "Fable 5.2" (creator's claim). Category video. No technique tags. Badge doubtful comments "many comments saying it is
  'real game footage'".
- Tools/chain: not stated in video.
- Prompt: public — says "no enemies, violence or HUD" (no enemies, violence or HUD), yet the video shows shooting.
- Time: 30 min render. Cost: $37 in tokens. Public: no play link or code.
- Caveats: many say it is real game footage; unverifiable.
- Reusable technique: compare the shared prompt against the result when vetting showcases.

### #29 Webcam X-ray mirror (webcam X-ray mirror) — @HashemGhaili, 2026.11.11 — [10:00-10:21]
- Made: "X-Ray Mirror" — skull/brain/muscle layers follow your face; reveal modes (lens follows fingertip, whole
  head...), FIT TO MY HEAD sliders; footnote: real 3D dataset of one adult scaled to your head, not a medical tool.
- Model: Fable 5.2. Category web. Tags giving reference material / combining other AI tools. No badge.
- Tools/chain: data "BodyParts3D anatomy model"; tracking "MediaPipe face tracking".
- Prompt: not shown. Time / cost: not stated in video. Public: download.
- Feature: the video never leaves the computer (video stays in the browser).
- Reusable technique: open science data + a tracking model, described in words, yields a working tool.

### #28 Lanternfall — @loktar00, 2026.11.11 — [10:21-10:45]
- Made: auto-battler, lantern party (WARDEN, REAVER, FLETCHER, LAMPLIGHTER) crossing the dark; all models and
  animation in code.
- Model: Fable 5.2. Category game. Tags visual feedback loop / iterative improvement / procedural generation. Badge opened by the channel
  (address loktar00.github.io/lanternfall). Term skeletal animation.
- Tools/chain: tools "three.js · skeletal animation".
- Creator reply (on screen, verbatim): "Ask it to use skeletal animations and to analyze the walk cycle frame by
  frame until it decides it's correct."
- Time: about 5.5 h; creator intervened 16 times (~45 min). Cost: not stated in video. Public: play link.
- Reusable technique: motion self-check (template 3-01).

### #27 Flight over flower fields (flight over flower fields) — @LexnLin, 2026.11.10 — [10:45-11:08]
- Made: flyover (pasque flower, rivers, waterfall with double rainbow, flower-shaped meadow).
- Model: Fable 5.2 conducting + Opus 5.5 subagents. Category 3D. Tags task decomposition / up-front design / visual feedback loop.
  Badge doubtful comments "comments doubting the '30 minutes'". Term subagent.
- Rules: rule "one file per subagent · no editing shared files"; every scene is a function of time, so only fixed
  frames are re-rendered.
- Prompt: not shown. Time: 30 min (creator). Cost: not stated in video. Public: plan document · code repository.
- Reusable technique: file-per-subagent + time-parametrised scenes for partial re-render.

### #26 1.04 million nanobots (1.04M nanobots) — @chrisjdimarco, 2026.11.12 — [11:08-11:27]
- Made: 1.04 million nanobots morphing into a hand, whale, rocket.
- Model: Fable 5.2. Category 3D / simulation. Tags up-front design / physics simulation / size & performance optimization. No badge.
- Tools/chain: tools "three.js · GPU computation per bot". Scale 1.04M · 60fps.
- Process: order "one bot → room → swarm"; neighbour checks on one representative per grid cell.
- Prompt / time / cost: not stated in video.
- Reusable technique: small-to-large staging (template 3-02).

### #25 Self-walking robot creature (self-walking robot creature) — @pingouh, 2026.11.12 — [11:27-11:49]
- Made: two-legged robot that walks by computation, no pre-made animation.
- Model: Fable 5.2. Category 3D / animation. Tags physics simulation / iterative improvement / up-front design. Badge other tools
  "Blender · Unreal 5.8".
- Tools/chain: order "sketch → Blender → three.js prototype → Unreal 5.8".
- Process: hundreds of simulations to find and fix falls; walking/running finished in a light three.js prototype,
  then ported to Unreal.
- Prompt / cost: not stated in video. Time: two days.
- Reusable technique: validate in a prototype, then move to the engine (template 3-02).

### #24 Blender driven by Python (Blender driven by Python) — @alexmichael, 2026.11.10 — [11:49-12:09]
- Made: documentary-style dinosaurs by water.
- Model: Fable 5.2. Category video. Tag driving external tools. No badge.
- Tools/chain: tools "Python → Blender"; creator's answer "no image or video generation models used".
- Prompt / time / cost: not public "prompt · cost · source of the dinosaur model".
- Note: almost every Blender feature can be called from Python.
- Reusable technique: bpy scripting gives an agent the whole of Blender without an MCP.

### #23 Mirror Earth (mirror Earth) — @mattshumer_, 2026.11.10 — [12:09-12:34]
- Made: browser game of the real Earth with live weather (Times Square, helicopter to orbit, "BREAK ANYTHING.";
  controls WASD, Shift, B, C, H, P).
- Model: Fable 5.2. Category game. Tags giving reference material / up-front design. Badge opened by the channel.
- Tools/chain: hosted on spawn.co (spawn.co/@mattshumer/earth).
- Creator write-up (on screen, verbatim): "One agent owning the whole thing end-to-end is the best pattern here."
  tip "one agent all the way through · art style by example".
- Status: still in production. Time / cost: not stated in video.
- Caveats: many comments report it fails to load. Narrator: opposite of #42's ten-way split.
- Reusable technique: lock art style with examples first; one agent end-to-end (template 3-03).

### #22 A video sent to editors (video to editors) — @ChrisGPT, 2026.11.10 — [12:34-12:53]
- Made: vertical motion graphic "final_FINAL_v7.mp4" — "to: every video editor", "I'M", "2D?", SHAPE MORPH, POP,
  CHROME REFLECTIONS, LIGHT + SHADOW "3D".
- Model: Fable 5.2 (creator: 100% including music). Category video. Tag one-shot. No badge.
- Tools/chain / prompt: not stated in video. Time: 20 min · one request. Cost: not stated in video.
- Limit: limit "the model cannot hear sound" (creator); audio criticised in comments.
- Reusable technique: a human should judge audio (Limits #4).

### #21 3D flower field (3D flower field) — @mixie3D, 2026.11.14 — [12:53-13:13]
- Made: every flower is 3D.
- Model: Fable 5.2. Category 3D. Tags driving external tools / human finishing. Badges promo "account of the editor company Mixar";
  human artist involved "directed by a team artist". Term Cycles.
- Tools/chain: tools "Mixar (Blender-based editor) · Cycles render".
- Prompt: method "recursive prompt" (no explanation). Time / cost: not stated in video.
- Reusable technique: none verifiable — method undisclosed, human artist directed.

---

## Part 4 — ranks 20-11

### #20 History of computer graphics (history of computer graphics) — @aollivier82, 2026.11.11 — [13:43-14:10]
- Made: the same lighthouse-at-sea scene redrawn at each era's graphics level (1980 wireframe ... 2026 photoreal).
- Model: Fable 5.2 (creator: 99% of the creative work). Category video. Tags open request / one-shot. Badge doubtful comments "points out
  that the graphics for each year differ from reality".
- Prompt: not published · one-line topic. Tools: unknown (creator: logs were deleted). Time / cost: not stated in video.
- Caveats: differs from real history (2001 -> 2026 jump).
- Reusable technique: for factual topics, give a timeline first.

### #19 Windows 11 inside a foldable phone (Windows 11 on a foldable) — @ammaar, 2026.11.12 — [14:10-14:33]
- Made: Windows 11 ARM running on a foldable phone via a whole virtual PC.
- Model: Gemini 4 Carbon (only Gemini work in the 50). Category devices. Tags task decomposition / long autonomous run. No badge.
  Term JIT translator.
- Tools/chain: tools "Antigravity agent swarm" (Antigravity app and Google AI Studio "Build with Gemini 4 Carbon"
  visible). Built "virtual PC · JIT translator · virtual devices".
- Prompt / cost: not stated in video. Time: 2 hours.
- Public: code repository (requires an Apple silicon Mac); replication also needs a Windows installer.
- Reusable technique: agent swarm on a decomposed systems project (non-Claude data point).

### #18 3D scene without external assets (3D scene without external assets) — @chetaslua, 2026.11.13 — [14:33-14:57]
- Made: 90-second film of red and white dragons; one HTML, no image/model/sound files.
- Model: Fable 5.2. Category 3D. Tags giving reference material / iterative improvement / combining other AI tools. Badge other tools "Midjourney
  images as reference".
- Tools/chain: tools "three.js · shared agent bulletin board".
- Process: three steps — Midjourney image as reference -> recreate exactly in code -> 12 h of only saying what looks
  off. Agents saved tokens by reusing each other's work via a shared bulletin board.
- Prompt: not shown. Time: 12 hours. Cost: not stated in video. Public: source code.
- Reusable technique: recreate a reference image in code, revise by pointing at defects (template 4-02).

### #17 Product intro video made in 10 minutes (10-minute product video) — @mathiaschpl, 2026.11.10 — [14:57-15:16]
- Made: promo video for the creator's own browser extension (Weespy: "Weespy tells you all about Higgsfield").
- Model: Fable 5.2 only · no skills, plugins or MCP. Category video / ad. Tags one-shot / human finishing. Badge promo
  "ad for their own service".
- Prompt: not published — "not a prompt but a process". Music: picked in advance by a human.
- Time: 10 min (run time only; preparation undisclosed). Cost: not stated in video.
- Reusable technique: none verifiable; treat "10 minutes" as run time (Limits #2).

### #16 Dreamlike boat journey (dream boat journey "What the Water Keeps") — @kevin_t_ngo, 2026.11.10 — [15:16-15:36]
- Made: game sailing through eight dreamlike worlds.
- Model: Fable 5.2. Category game. Tag combining other AI tools. Badges other tools "Suno v6 · Tripo"; opened by the channel
  (address what-the-water-keeps.vercel.app).
- Tools/chain: trailer music "composed by Fable from CC0 instrument samples"; game music Suno v6; characters Tripo.
- Prompt / time / cost: not stated in video. Public: play link.
- Tip: with recorded samples, a model that can't hear still composes with real instrument timbres.
- Reusable technique: compose from CC0 recorded samples rather than synthesised tones.

### #15 Walking into a sketch (walk into a sketch) — @XRarchitect, 2026.11.13 — [15:36-15:56]
- Made: walkable space from a hand sketch with style switches (realistic, cel-shaded, night).
- Model: Fable 5.2. Category 3D / architecture. Tags combining other AI tools / giving reference material. Badge other tools "space by World Labs
  Atlas". Terms Gaussian splat, post-processing.
- Tools/chain: order "hand sketch → image → Atlas 3D → three.js"; Fable's part "first-person movement · art-style switching · post-processing".
- Prompt / time / cost: not stated in video. Public: no try-it link.
- Reusable technique: another tool builds the space, Fable builds the experience (Limits #6).

### #14 PC assembly (PC assembly video) — @MrTacticalX, 2026.11.13 — [15:56-16:27]
- Made: 35-second PC-parts assembly video (HELIX CPU, KYRO RAM, VOLTARC PSU, NOVAFORCE GPU, GLACIA AIO).
- Model: Fable 5.2 · 3 agents. Category 3D. Tags task decomposition / up-front design / visual feedback loop. Badge doubtful comments
  "comments asking 'isn't that an external model?'".
- Tools/chain: tools "Blender (run without a window) · ffmpeg".
- Prompt (on screen, summary of public instructions): "Don't build it yourself, be the manager. Hand one subagent a complete
  brief, and compare against the target image at least three times before the final render".
- Process: plan approved first; target image vs test render compared and fixed >= 3 times, then final render.
- Time: 7 h 41 min. Cost: $138.82; sequel (Fable + Opus 5.5) $118.66.
- Public: the whole method (X article).
- Reusable technique: manager-only main agent + one subagent with a complete brief (template 4-01).

### #13 Robotics education site (robotics learning site) — @0xMovez, 2026.11.11 — [16:27-16:50]
- Made: "Robotics Lab" — 8 real boards (Arduino Uno R3, Arduino Nano, Arduino Mega 2560 R3, ESP32 DevKit V1,
  NodeMCU (ESP8266), Raspberry Pi Pico, STM32 Blue Pill, Raspberry Pi 4 Model B) rotatable in 3D; part cards;
  assembly kit (19 parts, "low parts first"), soldering and wiring missions.
- Model: Fable 5.2. Category web / education. Tags procedural generation / physics simulation. Badge opened by the channel (address
  robotics-lab-app.vercel.app).
- Tools/chain: method "boards in code, without photos or 3D files" (down to traces and silkscreen).
- Prompt / time / cost: not stated in video. Public: play link.
- Caveats: mistakes like cold solder joints are hard to learn in a simulation.
- Reusable technique: procedural, code-only replicas of real hardware for teaching.

### #12 The dream video (the dream video) — @anabology, 2026.11.10 — [16:50-17:21]
- Made: 4-minute music video from the request "make the video you dream of"; production log public.
- Model: Fable 5.2. Category video. Tags combining other AI tools / human finishing / up-front design. Badge other tools
  "Suno · GPT Image · Seedance 2.5". Term SVG.
- Tools/chain: tools "set of 13 SVGs → GPT Image → Seedance 2.5 · song by Suno".
- Prompt: the dream-video request (exact text not shown). Box lessons from the production log (verbatim): "The video model does
  exactly what it reads".
- Human role: request · plan approval · 1 memo · picking the song. Time: about 9 hours · two requests. Cost: not stated in video.
- Caveat: first version failed on the song — Fable, unable to hear, picked the worst track from descriptions ->
  rule: humans pick songs by ear.
- Reusable technique: human picks music (template 4-03); write video-model prompts literally.

### #11 The ultimate video from a one-line request (one-line ultimate video) — @suna_gaku, 2026.11.10 — [17:21-17:45]
- Made: "FABLE 5.2 — ONE-PROMPT DEMO REEL" ("プロンプト1つ。素材ゼロ。すべてコード。"), incl. a raymarched mandelbulb
  section with its own code overlay, and an original song.
- Model: Fable 5.2 · medium reasoning effort. Category video. Tags open request / one-shot / long autonomous run.
- Prompt (on screen, Japanese verbatim): "今の実力を見せつける最強の動画を見せて" (show me the ultimate video that
  shows what you can do now).
- Process: unprompted, it composed an original song first. Time / cost: not stated in video.
- Public: original request · write-up.
- Creator tips: Fable is slow — hand it everything you want at once; Fable designs, Opus or Codex implements.
- Reusable technique: batch requests for slow models; split design vs implementation across models.

---

## Part 5 — ranks 10-1

### #10 Blender room from a single prompt (Blender room from one prompt) — @rileybrown, 2026.11.10 — [18:15-18:46]
- Made: film of Claude working through the night at a desk (captions "It began with one sentence.", "Then it worked
  through the night.").
- Model: Fable 5.2. Category 3D. Tags up-front design / combining other AI tools / cost control. Badge other tools "render RunPod ·
  music ElevenLabs". Term RunPod.
- Tools/chain: tools "Blender · web page view · 10 GPUs".
- Prompt (on screen, opening verbatim): "Hey I want you to create a video using Blender like we have in the past…".
  Note: the laptop UI inside the film (typed "Build a world no one has seen. Then make the film.", "Spawning 8
  agents in parallel, one worktree each", 7:12:04 elapsed, 214/214 tests) is film content, not the creator's prompt.
- Process: the laptop screen is a web page that draws any given moment, captured as 1,345 frames and placed on the
  in-Blender screen; one file of typing timestamps drives screen, keyboard and SFX in sync.
- Time: render 51 min 43 s. Cost: render $5.75 on 10 GPUs; not public "Claude usage cost".
- Reusable technique: time-indexed render page + one shared timing file for A/V sync.

### #9 From floor plan to 3D house (floor plan to 3D house) — @everestchris6, 2026.11.11 — [18:46-19:13]
- Made: walkable 3D house from a floor plan (plan overlay "12' CEILING HEIGHT").
- Model: Fable 5.2. Category 3D / architecture. Tags visual feedback loop / verify with numbers / up-front design. Badge promo "business pitch ·
  pushes joining a community".
- Tools/chain: tools "Blender · three.js · light baking".
- Prompt (on screen): principle verbatim "the builder never grades its own work."; autonomous run (EN summary) "I will not answer
  questions. Decide for yourself and keep going".
- Process: verification "a fresh critic per room · up to 5 issues" — each room's render + real photos to a fresh critic, numeric fixes
  until it passes.
- Time / cost: not stated in video. Public: full prompt (original post).
- Caveats: commenters doubt dimensional accuracy (a 30 cm wall error gives it away).
- Reusable technique: fresh critic per unit, numeric fixes capped at 5 (template 5-01).

### #8 New York open world CROSSTOWN — @mattshumer_, 2026.11.11 — [19:13-19:43]
- Made: browser open world of part of Manhattan (Empire State, Flatiron, flyable helicopter).
- Model: Fable 5.2. Category game. Tags visual feedback loop / giving reference material / long autonomous run. Badge hype wording
  "Rockstar 8 years vs Fable 7 days". Term gauntlet loop.
- Prompt: key instruction one line, "use a gauntlet loop" (exact text not shown).
- Diagram "gauntlet loop: make it pick the real one": ① build (Fable 5.2, a few NYC blocks first) -> ② side by side (built
  scene + real NYC photo) -> ③ blind judgement (a separate AI picks which is real) -> ④ fix (fix what gave it away
  first). Creator tips: when the loop stalls, start fresh · start with a few blocks, not the whole city.
- Time: 12 hours in at time of posting. Cost: not stated in video. Public: play link · B-key feedback.
- After launch: five updates in a day from player feedback. Creator: "not GTA".
- Reusable technique: spot-the-real blind discrimination loop (template 5-02).

### #7 Running Meta ads (Meta ad campaign) — @andreysuperior, 2026.11.14 — [19:43-20:05]
- Made: an agent team ran a Meta ad campaign from scratch to publishing (phone video, overlay "Fable 5.2 + Meta Ads",
  Ads Manager "Create new campaign").
- Model: Fable 5.2 · agent team. Category agents. Tags driving external tools / cost control. Badge doubtful comments "authenticity doubted ·
  demo account".
- Tools/chain: method "operate the browser screen directly instead of the API".
- Safety: safeguard "daily budget cap · human approval above it" (creator recommendation).
- Prompt: not public "prompt · agent setup". Time / cost: not stated in video.
- Caveats: authenticity doubts (demo account) unanswered.
- Reusable technique: spend cap + human approval above it (template 5-03).

### #6 Oil-painting-like game (oil-painting game) — @BlendiByl, 2026.11.11 — [20:05-20:33]
- Made: walk through a forest that looks painted in oil (presets Autumn wood, Aurora).
- Model: Fable 5.2. Category game. Tags verify with numbers / size & performance optimization / procedural generation. Badge opened by the channel
  (address patch.gg/blendi/oil-paint).
- Process: not a filter — one brushstroke per 3D point (~1.5M per frame).
- Tips (two): strokes fixed in world space so they don't slide as you move; a jitter + frame-time test script lets
  the model check in numbers (verification "jitter · frame-time measurement script").
- Prompt: not stated in video. Time: under 1 hour. Cost: not stated in video. Scale: 200 fps on RTX 4090.
- Public: open source · play link.
- Reusable technique: instrument what the model can't perceive (jitter/frame time) with scripts.

### #5 Zeno's paradox (Zeno's paradox) — @anxuanng, 2026.11.10 — [20:33-20:59]
- Made: zoom that halves the distance between two fingertips down to atoms (on-screen ruler 2.83 cm, halved 0 times
  ... 493 µm fingerprint ridges ... 74.9 µm dead skin cells ... 42.2 nm keratin filaments ... 2.74 nm, halved 23
  times, atoms of keratin).
- Model: Fable 5.2. Category video / science. Tags giving reference material / driving external tools / up-front design. Badge community note
  "points out it mixes the paradox with atomic physics". Terms Protein Data Bank (PDB), community note.
- Tools/chain: tools "own 3D engine driven via MCP"; data "real keratin structure from PDB · real-size ruler".
- Prompt / time / cost: not stated in video. 24M views (most-watched work).
- Caveats: Community Note says it mixes the paradox with atomic physics; creator agreed.
- Reusable technique: make the model use real data (PDB, real scale).

### #4 First-person shooter built from scratch (FPS from scratch) — @felixrieseberg (Anthropic employee), 2026.11.10 — [20:59-21:29]
- Made: dockyard FPS (objective "CUT THE THREE UPLINK RELAYS", "HOLD E — CUT RELAY B").
- Model: Fable 5.2. Category game. Tags one-shot / long autonomous run / procedural generation. Badge doubtful comments "request continued
  from an earlier conversation · 'one-shot' debate". Term cache.
- Prompt (on screen, opening verbatim): "You know, you should also build me a FPS."; narration quotes the paragraph's
  scope line "AAA quality, but keep the scope to one small level". Creator quote (verbatim): "the age of prompt
  engineering is basically over".
- Process: 8 hours · no human feedback. Cost: about $550 at API rates · 445M input tokens (mostly cached).
- Result: textures and models all shader code; result "1 HTML file, about 1.4MB". Public: play link.
- Caveats: continued an earlier conversation, so "one-shot" is debated.
- Reusable technique: ambitious quality bar + tight scope ("one small level"); long cached runs are cheap per token.

### #3 A cell built in code (cell built in code) — @claudeai (Anthropic official launch post), 2026.11.11 — [21:29-21:52]
- Made: illustrated animal cell built organelle by organelle (footer "Audio and visuals rendered with Claude Code").
- Model: Fable 5.2. Category 3D / science. Tags task decomposition / up-front design. Badge Anthropic official. Made by Kevin Ngo (creator of #16).
- Process: method "one organelle at a time in code" (not the whole cell at once).
- Explanation cards (on screen, verbatim): "Cell membrane — A film of fats, two layers thick, with protein gates.
  Really 5 nanometers thick. Drawn far thicker."; "Nucleus — Stores DNA: the instructions for making proteins.
  About 2 meters of DNA, drawn as loose thread…"; "Nucleolus — Builds ribosomes, in two halves".
- Prompt: not public. Time / cost: not stated in video.
- Reusable technique: label where a scientific drawing departs from reality.

### #2 Van Gogh's Starry Night ride (Starry Night ride) — @ebbyamir, 2026.11.11 — [21:52-22:21]
- Made: Van Gogh riding a bike through The Starry Night.
- Model: Fable 5.2. Category game. Tags giving reference material / shaders / iterative improvement. Badge opened by the channel (address
  starrynightrider.com).
- Process: (from the site code) sky centre is a scan of the painting; outside it shaders extend it with colours and
  stroke angles measured from the original; code comments keep abandoned approaches with reasons.
- Controls: F key to get off and walk · T key theatre mode. Time: 6-8 hours (while doing other work). Prompt / cost: not stated in video.
- After launch: comment requests became features within a day.
- Caveats: strong backlash against AI art.
- Reusable technique: extend the original instead of discarding it; keep a "tried and abandoned, why" log in comments.

### #1 A 32-year-old Jeep (32-year-old Jeep) — @zulali, 2026.11.11 — [22:21-22:50]
- Made: diagnostics and memory work on a 1994 Jeep with no diagnostic port, via a $3 Arduino Nano (off-screen work).
- Model: Fable 5.2 only edited the video. Category hardware. Tags driving external tools / combining other AI tools / making a skill.
  Badge other tools "diagnostics Claude Code · memory Codex". Term Arduino.
- Tools/chain: equipment "$3 Arduino Nano"; Claude Code did diagnostics, Codex the memory work. On screen the Claude
  Code session reports the engine computer's inverted-logic echo, a 1k pull-up on wire A overpowering the transmit
  line, reflashing the Nano, "battery 12.38 V and no stored fault codes", a 12-second engine-off sample.
- Human role: wiring and driving only.
- Rules (on screen, AGENTS.md verbatim): rule 1 "Reading is safe; three things are not just reading. Ask before each
  one"; rule 2 "Wire color is not evidence" (translation: wire colour is not evidence. Measure it yourself).
- Time / cost: not stated in video. Public: code · AGENTS.md · skill.
- Reusable technique: reads free, risky actions gated per action; measure instead of trusting labels (template 5-03).

---

## Coverage audit (vs `5xOdW1uoqLg.md` section B)
COMPLETE = section B already held every substantive fact the video gives. FIXED = this audit added card fields, verbatim
on-screen text, badges, links or caveats that B lacked. No factual error was found in B.

| # | Status | Added in this file |
|---|---|---|
| 50 | COMPLETE | (card wording only) |
| 49 | FIXED | verbatim on-screen prompt, effort High, attached-assembly folder |
| 48 | COMPLETE | — |
| 47 | FIXED | public "open source planned", card tags |
| 46 | FIXED | prompt "Paint the Starry Night", comparison-video badge, robot try-out link |
| 45 | COMPLETE | (demo UI details) |
| 44 | FIXED | verbatim creator reply, other-tools badge, storyboard sheet |
| 43 | COMPLETE | — |
| 42 | FIXED | full diagram, preview-vs-plan and 2-px rules, label-error badge, "blog summary" source caveat |
| 41 | FIXED | verbatim prompt "Build me Leonardo da Vinci's flying machine", sim UI |
| 40 | COMPLETE | — |
| 39 | FIXED | opened-by-channel + address noniv.github.io/abyssal-garden |
| 38 | FIXED | ~9 named agent cursors in Blender (parallel agents), card fields |
| 37 | FIXED | structure diagram build-shoot-critique-fix + stop rule |
| 36 | COMPLETE | — |
| 35 | COMPLETE | — |
| 34 | FIXED | Chinese verbatim skill sentence, address op7418.github.io/guizang-game-skill |
| 33 | FIXED | Japanese chat evidence (effects-only viewer mode, PLUME_LEN tunable) |
| 32 | FIXED | in-scene captions labelling reconstructed parts, presets |
| 31 | FIXED | address xianxie6.github.io/animals-planner-2027, opened-by-channel |
| 30 | COMPLETE | — |
| 29 | COMPLETE | (app UI details) |
| 28 | FIXED | address loktar00.github.io/lanternfall, opened-by-channel |
| 27 | COMPLETE | — |
| 26 | COMPLETE | — |
| 25 | COMPLETE | — |
| 24 | COMPLETE | — |
| 23 | COMPLETE | (controls) |
| 22 | COMPLETE | — |
| 21 | COMPLETE | — |
| 20 | COMPLETE | (tools unknown because records were erased) |
| 19 | COMPLETE | — |
| 18 | COMPLETE | — |
| 17 | COMPLETE | (product name Weespy) |
| 16 | FIXED | address what-the-water-keeps.vercel.app |
| 15 | COMPLETE | — |
| 14 | COMPLETE | — |
| 13 | FIXED | full 8-board list, address robotics-lab-app.vercel.app |
| 12 | COMPLETE | (4-minute length) |
| 11 | COMPLETE | — |
| 10 | FIXED | clarified the in-film "Build a world…" UI is film content, not the creator's prompt |
| 9 | COMPLETE | — |
| 8 | COMPLETE | — |
| 7 | COMPLETE | — |
| 6 | FIXED | address patch.gg/blendi/oil-paint |
| 5 | COMPLETE | (full ruler sequence) |
| 4 | COMPLETE | — |
| 3 | FIXED | verbatim explanation-card text |
| 2 | COMPLETE | (F/T key controls) |
| 1 | COMPLETE | (Claude Code screen excerpts) |

**Final count: 50/50 cases covered — 31 COMPLETE, 19 FIXED, 0 errors corrected.**
Also covered: the 5 template slides match the narration; the 2 bonus works (@semichenkko, @leo114119) are in A5/A7.

## Techniques/tools not yet in the ontology (proposals; nothing edited)
Checked with `scripts/onto.py find` and INDEX/entries greps on 2026-12-11. Most techniques from this video are already
entries (strat-blind-critic-subagent, strat-layout-contract-file-ownership, strat-reference-image-first-build,
strat-small-to-large-staged-build, strat-model-split-build-vs-polish, strat-spec-prompt-priorities-done-condition,
strat-instrument-unperceivable-quality, strat-ground-in-real-data, strat-human-gate-irreversible-actions,
strat-claude-director-specialist-generators, strat-agent-readable-artifact-formats, strat-3d-scene-realism-lighting,
tool-creative-asset-generators, model-claude-fable-5-2). Remaining gaps:

1. **INDEX keyword gaps (UPDATE INDEX lines only).** These terms are in entry bodies but return nothing in INDEX, so
   lookups miss them: `gauntlet|spot-the-real|blind judge` -> strat-blind-critic-subagent; `skeletal|walk cycle|skeleton` ->
   strat-instrument-unperceivable-quality; `acting|character sheet|acting direction` -> strat-claude-director-specialist-generators;
   `Arduino|AGENTS.md rules|wire color` -> strat-human-gate-irreversible-actions; `MediaPipe|BodyParts3D|PDB` ->
   strat-ground-in-real-data; `RunPod|Higgsfield|filmera|Jimeng` -> tool-creative-asset-generators.
2. **UPDATE strat-layout-contract-file-ownership** (#42): add the two diagram rules missing from the entry — each
   subagent renders a preview through the shooting camera and compares it with the plan; no detail smaller than 2 px
   on screen. Also note #42's prompt is a company-blog summary, not the real transcript.
3. **UPDATE strat-instrument-unperceivable-quality** (#34): add the skill's address op7418.github.io/guizang-game-skill
   and the verbatim Chinese first sentence, so the skill can be fetched and evaluated (candidate skill entry
   `skill-guizang-game` after a look at its contents).
4. **UPDATE tool-creative-asset-generators**: add Mixar (Blender-based 3D editor whose company drove it with Fable 5.2,
   #21; promo, method undisclosed) and spawn.co (host where #48/#23 games are published).
5. **UPDATE strat-prompt-cache-friendly-sessions** (#4): real data point — an 8-hour autonomous build used 445M input
   tokens, mostly cache hits, for ~$550 API-equivalent; supports keeping long runs in one append-only session.
6. **UPDATE strat-agent-readable-artifact-formats** (#27): every scene written as a function of time so only the
   fixed frames are re-rendered (the #10 shared timestamp file is already in the entry; #27 is not in any entry).
7. **UPDATE strat-vet-ai-showcase-claims**: add three checks the entry lacks — model-version label errors in the clip
   (#42 shows "Fable 5.5"; the post says 5.2), in-film UI that looks like a prompt but is film content (#10 "Build a
   world no one has seen…"), and "one-shot" claims that continued an earlier conversation (#4).
8. **NEW (watch, optional) model-gemini-4-carbon** or a line in a competitor note: Gemini 4 Carbon + Antigravity agent
   swarm (#19) and GPT-6 Astra leading on a same-prompt robot-arm test (#46, YAM arm, interventions disclosed). Today
   these sit only inside model-claude-fable-5-2; a separate watch entry helps model-choice lookups.
