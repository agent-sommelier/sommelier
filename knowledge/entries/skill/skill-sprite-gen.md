---
id: skill-sprite-gen
type: skill
title: sprite-gen - game sprite sheets via an image model
summary: "Skill + Python CLI: image model (Codex/ChatGPT or Grok login) draws rows; alpha cleanup, frame slicing, atlas + manifest; A/B big, 1 run"
keywords: [sprite, sprite sheet, pixel art, game character, walk animation, 2d game, walk cycle, texture atlas, game assets, character animation, sprite frames, indie game art]
tags:
  activity: [game-dev, design]
  object: [image]
  technique: [cli]
status: active
alternatives: [tool-creative-asset-generators]
superseded_by: none
source_url: https://github.com/aldegad/sprite-gen
install: "Ask Claude to install github.com/aldegad/sprite-gen as a skill; CLI: python3 -m venv .venv && pip install -e ."
signals: {stars: 4619, last_commit: 2026-12-05, license: Apache-2.0, official: no}
last_verified: 2026-12-11
---
## What
From one base image: row-by-row generation with identity lock, chroma background -> real alpha, per-pose frame
extraction, runtime atlas with `manifest.json`, Aseprite/Phaser export, preview GIFs, qa notes. Video mode: a still
-> seamless transparent loops via Grok Imagine (needs ffmpeg, img2webp). Curation webview for the last 10%.

## When to use / not
- Use: 2D game characters/animation where code-drawn pixels look poor.
- Not: when you have no ChatGPT (Codex) or Grok subscription/API key, or need fully offline output.

## Measured (A/B, 1 run)
8-frame walk cycle: 96px cells with real art vs baseline 32px pixels drawn in code; packaging (atlas, GIFs) the same
on both sides. Verdict big; ~1x time, 1.8x cost + Codex usage.

## Notes
- Uses your own credentials; a call on an API key is billed per call (it warns first). `pixel-draw` can run on the
  Claude Code login.

## Sources
- https://github.com/aldegad/sprite-gen (README, opened 2026-12-11)
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; [07:26]-[08:45])
