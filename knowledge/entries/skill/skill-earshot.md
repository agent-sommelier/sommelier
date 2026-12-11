---
id: skill-earshot
type: skill
title: earshot - sound effects for agents that can't hear
summary: "Agent describes a sound; earshot renders takes from a 922-design catalogue of recordings rebuilt in code + loudness checks; CLI/MCP/plugin"
keywords: [sound effects, sound, sound design, generate sound effects, audio, sound library, earshot, sfx, game sounds, ui sounds, notification sound, click sound, sound for video]
tags:
  activity: [video-production, creative-coding, game-dev]
  object: [audio]
  technique: [mcp, cli]
status: watch
alternatives: [tool-creative-asset-generators]
related: [skill-taste-skill, strat-staged-claude-video-edit]
implements: [strat-instrument-unperceivable-quality]
superseded_by: none
source_url: https://github.com/Leonxlnx/earshot
install: "npx skills add Leonxlnx/earshot ; pip install \"earshot @ git+https://github.com/Leonxlnx/earshot\""
signals: {stars: 6867, last_commit: 2026-11-22, official: no}
last_verified: 2026-12-11
---
## What
`earshot make "three variations of a footstep on gravel"` -> new takes with duration, peak and LUFS. 922 designs in
384 families (UI sounds, foley, ambience, game, film), 309 learned from public-domain recordings; no audio files in the
repo, everything rendered by code on CPU. `earshot build` composes missing sounds from recorded parts via JSON recipes
and a listening model scores fit; can also describe any sound file. MCP server (20 tools), Claude Code plugin, skills. MIT.

## When to use / not
- Use: SFX for videos, games, app UIs built by Claude; then let a human yay/nay each sound into a small curated
  folder (strat-instrument-unperceivable-quality, strat-staged-claude-video-edit).
- Not: music or voice (ElevenLabs/Suno in tool-creative-asset-generators).

## Pros / Cons
- Pros: local, free, license-clean output; numbers (LUFS, peaks) let the agent check levels.
- Cons: two months old, single author (also made skill-taste-skill); ~350 MB deps; PyPI name `earshot` is another project.

## vs alternatives
- tool-creative-asset-generators (ElevenLabs SFX): hosted generative audio, paid; broader but not recording-based.

## Sources
- https://github.com/Leonxlnx/earshot (README, checked 2026-12-11)
- https://www.youtube.com/watch?v=EYzW3slyG24 (Chase AI, 2026-12-07; [15:12]-[15:35])
