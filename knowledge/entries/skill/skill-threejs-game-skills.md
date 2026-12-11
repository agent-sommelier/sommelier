---
id: skill-threejs-game-skills
type: skill
title: threejs-game-skills - 10-skill three.js browser game pipeline
summary: "10 skills via /threejs-game-director: TS/Vite scaffold, VFX, UI, Playwright playtests, QA shots; A/B: same gameplay, better eng, ~2x cost"
keywords: [web game, threejs game, game development, browser game, game qa, playtest, three.js game, vite game, game vfx, 3d web game, make a 3d game, game prototype]
tags:
  activity: [game-dev, creative-coding, testing]
  object: [3d, browser]
  technique: [verification]
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/majidmanzarpour/threejs-game-skills
install: "npx skills add majidmanzarpour/threejs-game-skills --skill '*' -a claude-code -g -y"
signals: {stars: 3655, last_commit: 2026-12-10, license: MIT, official: no}
last_verified: 2026-12-11
---
## What
`threejs-game-director` routes to specialist skills (gameplay, graphics/AAA VFX, UI, asset generation, audio,
debugging, release verification); 10 skills since threejs-aaa-vfx-builder was added 2026-11-27. Ships a Vite + TypeScript + three.js scaffold, seeded RNG, deterministic test hooks
and Playwright templates (smoke, visual regression, bot playtest).

## When to use / not
- Use: a browser game you will keep iterating on (structure, tests, evidence files).
- Not: a one-shot toy game - plain Claude produced equally playable games at half the cost.

## Measured (A/B, 3 runs each; 9-skill version, Nov 2026)
All 6 games ran with score/HP/game-over/retry. Skill side: three.js 0.184 + TS + Vite split files, visual.spec.ts,
keyboard playtest, touch test, 10 self-screenshots, final-evidence.md. Baseline: 4 files with all of three.js pasted
into one 54k-line lib file. Verdict small; 2x time, 1.9x cost.

## vs alternatives
- mcp-godot-ai: when the game is a Godot project rather than a web page.

## Sources
- https://github.com/majidmanzarpour/threejs-game-skills (README install, opened 2026-12-11)
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; [02:56]-[04:10])
