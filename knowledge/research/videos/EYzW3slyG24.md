# The #1 Claude Video Editing Workflow Just Dropped — Chase AI (2026-12-07, 20:15, 63,901 views) — https://www.youtube.com/watch?v=EYzW3slyG24
Trust: practitioner/influencer (sells the exact skill, player and templates in paid "Chase AI Plus"); signal quality 4/5 — the workflow, all four
prompts and the review UI are shown verbatim on screen, plus one before/after render benchmark; but his `/claude-edit` skill and player are
closed/paid, and "129 videos last month, Claude edited every one" is a self-report.

## Workflow (six steps, f_00016/f_00017; prompts verbatim from slides)
0. Install (slide f_00018, "paste it into Claude Code"): "Set up this computer for video editing with Claude Code: install Python 3.12,
   Node.js 22, ffmpeg, git, HyperFrames, Playwright and faster-whisper. Then check that each one actually runs, and tell me what's missing."
   Roles: HyperFrames = motion graphics as code; faster-whisper = transcription with word timings; Playwright = screenshots to check what it
   made; FFmpeg = cutting, cropping, joining.
1. Setup: one folder `claude-edit/` with `raw/`, `references/`, `b-roll/` (optional), `delivered/` (f_00019). Kickoff prompt = steps 1-3 in one
   prompt (extra frame extra/EYzW3slyG24/t_386.jpg):
   01 "My raw video is in raw/ and my references are in references/. Style: [your direction]."
   02 "First check the audio is actually there. Then make a rough cut: remove the dead air, retakes and filler, checking each cut against the
      audio, not just the transcript. Open it in a player in the browser panel so I can listen and trim."
   03 "While I review it, storyboard the motion graphics beat by beat, tied to my words so my trims don't break it. Don't render anything
      until I've approved both."
2. Rough cut: a "cut review page" on localhost in the Desktop Browser pane — waveform timeline, Q/W trim to playhead, S split, Del remove,
   "Approve cut" button (f_00023-f_00027). Check pauses Claude cut too tightly and lip-sync; fix sync by asking Claude or by a clap test [07:59]-[08:30].
3. Storyboard: transcript split into beats (53 beats for a 10-min video), each with timing, 2-3 stills, "You say / On screen / Wording";
   human gives notes per beat ("beat 10 too dark, muddy") before any frames render [08:34]-[10:05] (f_00034-f_00038).
4. Edit prompt (extra/EYzW3slyG24/t_655.jpg): "Build the approved storyboard with HyperFrames, rendering every beat as its own clip so a change
   only re-renders that beat. Have a fresh subagent that didn't build it check the rendered frames. Then open the edit in a player in the
   browser panel, like a video editor: the whole video with a timeline of beats below it, where I can jump to any beat and leave a note at an
   exact second." Player (f_00040-f_00058): beats list with transcript, NOTES / CHECKS / ROUNDS / SOUND tabs, "UNVERIFIED" badge, Approve
   button disabled while checks fail ("Can't approve: 2 failed checks"), notes marked "older picture" when stale, "1 note ready? Say 'go' in chat".
   Claude only applies notes when told "go" or on Approve [13:14]-[13:38]. Claude's own report (f_00054-f_00058): "Rendered in about 6 minutes: 17,645
   frames... 4K: the slices are drawing in the background now, so once you approve, the final is only the changed slices plus the join."
5. Sound (extra t_975.jpg): "The picture is approved. Add sound effects using only the sounds in sounds/, which I've listened to. Keep them quiet
   enough that my voice always wins, no more than about 8 every 30 seconds, then render one preview for me to listen to." Sound cues appear in
   the player's SOUND tab with names (es-knock-wood, es-click-snap) and "stale" flags (f_00069).
6. Final render (extra t_1012.jpg): "Hey, I just finished the video edit. Now I want to render this at either 4K 30fps or 1080p. I'm not totally
   sure what the best way to render this is, so can you check my hardware and do some research on what the best path forward is?"
7. Template it: after video 1 -> "template one"; after video 2 + notes -> "template one, v2"; ten looks for shorts so far (ivory, charcoal,
   charcoal-light, inverse, paper, cobalt, neo-brutalist, collage, blueprint, sky) (f_00074).

## Items
- [NEW] strategy — Staged, modular Claude video edit: rough cut + storyboard stills -> per-beat render -> notes -> sound -> final
  What: never ask for a finished edit in one go; lock timing on an audio-only rough cut and creative direction on per-beat stills (in parallel)
  before rendering anything; then render each beat as its own clip so a note re-renders only that beat; sound last; final render last.
  Evidence: [01:32]-[03:53], [06:16]-[06:33], [10:46]-[12:03]; slides f_00016, t_386, t_655  Confidence: high
  Proposed entry: id=strat-staged-claude-video-edit, tags a:video-production a:sns-management o:youtube o:instagram t:skill t:verification
  t:planning-mode, keywords_ko [video editing workflow, rough cut, storyboard, per-beat render, Claude video editing, cut editing, motion graphics], summary "Edit video with
  Claude in gated stages: audio rough cut + beat stills approved before any render, per-beat clips so notes re-render one beat, sound last."
- [NEW] strategy — Per-segment (per-beat) rendering as an incremental build cache
  What: each beat is its own mini-video; edits re-render one 10-20 s clip instead of the whole timeline; slices pre-render in the background so
  the 4K final is only changed slices + join. Measured: 16-min long-form full 4K render ~34 min before vs 522 s (8.7 min) "after slices and
  GPU footage" (on his machine) [11:17]-[11:58]; slide t_1036.  Confidence: high (shown, one machine)
  Proposed: fold into strat-staged-claude-video-edit (Notes) or add to skill-hyperframes Notes; keywords_ko [partial render, faster render time, 4K render].
- [NEW] strategy — Bespoke review UI in the Browser pane with batched, timestamped notes ("say go")
  What: have Claude build a task-specific review page (cut trimmer, beat player, sound-curation player) on localhost in the Desktop Browser pane;
  the human scrubs and leaves notes pinned to exact seconds/items; Claude applies them only on "go"/Approve; the page shows check status,
  stale flags and blocks Approve while automated checks fail. Generalises to any media/design review loop.
  Evidence: [06:33]-[07:59], [12:24]-[13:38], [15:46]-[16:08]; f_00023, f_00041, f_00058, f_00069  Confidence: high
  Proposed entry: id=strat-custom-review-ui-batched-notes, tags a:video-production a:design a:meta o:web-ui t:verification t:ui-feedback,
  keywords_ko [review page, review UI, feedback notes, timestamp notes, approve button, browser panel], summary "Have Claude build a localhost review page where you
  pin notes to exact seconds/items; it applies them only on 'go', shows check status and blocks Approve while checks fail."
- [UPDATE strat-blind-critic-subagent] strategy — fresh "checker" subagent "that didn't build it" verifies rendered frames before the human sees them
  What: video example — builder renders beats, a fresh subagent inspects one frame per beat (overlapping text, underline errors); failures show
  as CHECKS in the player and block Approve.  Evidence: [11:58]-[12:23], f_00044 ("built the beats: builder / a fresh subagent: checker,
  didn't build it")  Confidence: high
- [NEW] skill/tool — earshot (Leonxlnx/earshot): sound effects for coding agents
  What: agent asks for a sound in words; earshot answers from a catalogue of 922 designs (mostly real recordings rebuilt in code) and renders new
  takes; `earshot build` composes missing sounds from recorded parts and a "listening model" scores fit; also describes any sound file in words
  and numbers (LUFS, peaks). CPU-only, no audio model; ships as CLI, Python package, MCP server and Claude Code plugin; MIT.
  Install (README, f_00067): `npx skills add Leonxlnx/earshot` (agent skills) + `pip install "earshot @ git+https://github.com/Leonxlnx/earshot"`.
  Same author as taste-skill [15:23]-[15:27]. Repo verified via gh: 6,866 stars, created 2026-10-15, pushed 2026-11-22.
  Evidence: [15:12]-[15:35], f_00067  Confidence: high
  Proposed entry: id=skill-earshot, tags a:video-production a:creative-coding a:game-dev o:audio t:skill t:mcp t:cli, keywords_ko [sound effects,
  sound design, sound effect generation, audio, sound library, Earshot], summary "Sound effects for agents that can't hear: ask in words, get real-recording-based
  takes from a 922-design catalogue, with loudness/fit checks; CLI, MCP and plugin." alternatives: tool-creative-asset-generators (ElevenLabs SFX).
- [UPDATE strat-instrument-unperceivable-quality] strategy — sound: curated library + human listening, not model-generated SFX
  What: "If you just tell Claude, go knock out the sound design... it's going to really suck" [15:03]-[15:12]; give it an open-source library
  (earshot), then have Claude build a sound-curation player where you yay/nay each sound and keep ~10-15; prompt only allows "the sounds in
  sounds/, which I've listened to", voice always wins, <= ~8 cues per 30 s.  Evidence: [15:35]-[16:24], t_975  Confidence: high
- [UPDATE skill-hyperframes] skill — catalog + component install + Studio, and the full toolchain
  What: hyperframes.heygen.com/catalog lists transitions, cursors, camera effects, textures, captions etc. with live previews; each has
  `npx hyperframes add <component>` (e.g. ai-answer-rank, falling-lines, ink-bleed-reveal) and a "Copy agent request" button; use the catalog as
  vocabulary for notes ("use real video-editing terms") or paste links [13:41]-[14:39] (f_00061-f_00063). Banner: "HyperFrames Studio: the free
  AI video editor, right in your browser"; also a Desktop app. Standard companion tools: faster-whisper (word timings), Playwright (frame
  checks), ffmpeg (cut/join).  Confidence: high (on screen)
- [NEW] strategy — Ask Claude to check hardware and research the render path before final render
  What: otherwise it may render on CPU despite a strong GPU and take hours; explicitly ask for hardware check + research (GPU encode, slices).
  Evidence: [16:33]-[17:34], t_1012  Confidence: med (anecdote + the 34->8.7 min number)
  Proposed: fold into strat-staged-claude-video-edit; keywords_ko [rendering, GPU encoding, hardware check].
- [NEW] strategy — Versioned edit templates that improve per video ("template one, v2")
  What: after a satisfying edit, tell Claude to save it as a template; next video "do everything in template 1"; upgrade the template with each
  round of notes; keep several looks.  Evidence: [17:41]-[18:27], f_00074  Confidence: high
  Proposed: fold into strat-staged-claude-video-edit (also an instance of strat-compound-engineering-loop).
- [NEW] strategy (SNS growth) — Variant multiplication for Instagram Trial Reels: recolors and alternate spoken hooks
  What: re-edit one video in 5 colourways (sky, sky noir, sky storm, sky sunset, sky vice pastel) and post each as a Trial Reel; he claims they do
  not trigger Instagram's similar-content filter; keep 48 h, boost the winner, cross-post. Or record hooks 1-3 with one body and ask for three
  finished videos.  Evidence: [18:35]-[19:48], f_00075, f_00077  Confidence: med (claim)
  Policy risk: deliberately evading Instagram's duplicate/unoriginal-content detection; may be treated as spam/inauthentic behaviour; use as
  genuine A/B testing of hooks rather than filter evasion.
  Proposed: note under strat-sns-self-improving-content-loop (from 9gZXj1dqp40) or strat-staged-claude-video-edit; keywords_ko [trial reels,
  hook A/B test, reel variants, short-form A/B test].
- [KNOWN tool-faster-whisper] tool — transcription with word timings for cuts.  Evidence: [04:10]
- [KNOWN feat-browser-chrome] feature — Desktop Browser pane hosts the localhost players ("native", no DaVinci/CapCut MCP) [01:15]-[01:31]
- [KNOWN skill-last30days] skill — appears as content in his demo short (78,000 stars claimed) (f_00069); nothing new.
- [KNOWN anti-pattern in strat-small-to-large-staged-build / strat-instrument-unperceivable-quality] — "one-shot skill: raw footage in, finished
  video out" is "setting yourself up for complete disaster" [01:42]-[01:53]; the first edit is almost never the final one.
- [skip] paid `/claude-edit` skill + player (Chase AI Plus lessons 9.1/5.2, f_00039) — closed, not installable; do not record as an entry.

## Measured claims
- 129 videos published last month, all edited by Claude (description); "over 100 videos in the last month" [01:05].
- 10-min video -> 53 beats; another 9:48 video -> 46 beats; full render 9:48 = 17,645 frames in ~6 min (Claude's report, f_00054).
- 16-min long-form full 4K render: ~34 min -> 522 s (8.7 min) after slices + GPU footage (t_1036).
- Sound budget: <= ~8 cues per 30 s; curated library of ~10-15 sounds.

## Outdated / superseded claims
- Implicitly supersedes the common "one skill: raw footage -> finished video" tutorials (and the HyperFrames recipe in skill-hyperframes Notes that
  fixes by timestamp after a full render): lock timing and storyboard before rendering, render per beat.
- Model shown: Opus 5.5, Medium effort, Auto mode (f_00054) — consistent with current ontology; no model claims.

## Notable quotes (<=15 words each, at most 2)
- "Don't render anything until I've approved both." (kickoff prompt, t_386)
- "Have a fresh subagent that didn't build it check the rendered frames." (edit prompt, t_655)
