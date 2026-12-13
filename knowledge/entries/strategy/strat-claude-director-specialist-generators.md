---
id: strat-claude-director-specialist-generators
type: strategy
title: Claude as director - specialist generators make the assets
summary: "Claude plans, scripts, wires the pipeline; specialist 3D/video/music/image models make assets; fix a reuse ratio, humans make taste calls."
keywords: [combine ai tools, tool combination, director, video generation prompt, acting direction, character sheet, storyboard, ai director, asset pipeline, specialist generators, ai film, 3d assets, orchestrate generators, multi tool pipeline]
tags:
  activity: [creative-coding, video-production, automation]
  object: [3d, audio, music]
  technique: [prompting, mcp]
status: active
alternatives: []
superseded_by: none
source_url: https://youtu.be/5xOdW1uoqLg
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
"Combine other AI tools" was the #2 technique in the video's top 50 Claude works (15/50). Division of labour:
- Claude: script, storyboard reading, plan, prompts for each generator, glue code, assembly, timing.
- Specialists (tool-creative-asset-generators): Tripo 3D, Seedance video, Suno/ElevenLabs audio, Midjourney/GPT
  Image references, World Labs spaces - called via MCP/CLI.
- Human: taste calls the model cannot perceive - pick the song by ear, approve plan and key stills.
Rules seen:
- Fix an explicit ratio so Claude doesn't rebuild everything itself: "Use models made in Tripo for about 90% of it" (#33).
- When Claude prompts a video model (#44, #12, lesson "the video model does exactly what it reads"): template 1-3
  "Write out each character's acting. Motion dynamic like Pixar/Disney characters." - motion looked robotic until
  acting was scripted; keep faces consistent with a character sheet image.
- Pipeline example #12 (~9 h, two requests): 13 SVG sets -> GPT Image -> Seedance 2.5; Suno songs; human did the
  request, plan approval, one memo and the song pick; full log public.
- Split roles when crediting results (#15: World Labs built the space, Claude the walk-through and style shifts).

## When to use / not
- Use: films, trailers, games, 3D worlds, music videos - assets beyond what code can draw well.
- Not: "no external assets" challenges or when licences/costs of generators are unacceptable.

## Pros / Cons
- Pros: best-in-class assets; Claude's context stays on orchestration; humans touch only taste decisions.
- Cons: more accounts, keys and costs (often undisclosed in showcases); generator variance; audio still needs ears.

## Cases
- Solo creator (AI Werewolf video): Claude Code with a "Director" skill chained OpenAI/Google images, Seedance/Veo/Kling
  video, ElevenLabs voice and ffmpeg edits; total spend $45 ($27.76 for the final video), retries a large share; Claude
  could not watch the result so timing drifted; the human chose style, narrator voice by ear and approved outputs; a
  stray `git reset` wiped two months of uncommitted assets (hiper2d, DEV Community).

## vs alternatives
- tool-creative-asset-generators: the catalogue of tools; this entry is how to direct them.
- strat-agent-readable-artifact-formats: keep assets/timelines in text formats Claude can edit.

## Sources
- https://dev.to/hiper2d/my-video-generation-pipeline-that-built-itself-459n (Aliaksei Zelianouski, DEV Community; Claude Code
  as director over image, video, voice and ffmpeg tools; costs, limits, what the human did)
- research/videos/5xOdW1uoqLg-cases.md (per-case audit, 2026-12-11: #44 creator reply + storyboard sheet, #33, #15, #12, #21)
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16; #44 [02:43]-[03:08], template 1-3 [04:30], #33 [07:58]-[08:15],
  #15 [15:37], #12 [16:51], technique ranking [23:50], limits [26:14])
