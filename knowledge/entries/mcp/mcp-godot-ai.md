---
id: mcp-godot-ai
type: mcp
title: Godot AI - MCP server and editor add-on for Godot
summary: "Claude drives the Godot 4.7+ editor, runs and screenshots the game; A/B: prevents occasional layout breaks at ~1.1-1.3x cost; telemetry on."
keywords: [godot, godot engine, game engine, godot mcp, game development, godot game, gdscript, game editor, godot project, platformer, game level, godot editor, indie game, game scene]
tags:
  activity: [game-dev]
  object: [game-engine]
  technique: [verification]
status: active
alternatives: [skill-threejs-game-skills]
superseded_by: none
source_url: https://github.com/hi-godot/godot-ai
install: "Install uv; add the Godot AI add-on (AssetLib or GitHub release into addons/godot_ai/); enable in Project Settings > Plugins; configure Claude Code from its dock"
signals: {stars: 4023, last_commit: 2026-12-10, license: MIT, official: no}
last_verified: 2026-12-11
---
## What
Python MCP server (run by uv) + Godot editor add-on. Claude can inspect/edit scenes, run the game and take
screenshots. Dock configures 26 clients incl. Claude Code (needs one-time approval in `claude`). Signed releases,
authenticated loopback connection.

## When to use / not
- Use: Godot projects where Claude should see the running game (UI layout, visual bugs).
- Not: engine-agnostic logic work - plain Claude editing .gd/.tscn files did the same game content.

## Measured (A/B, 3 runs)
Empty project, one-line game prompt: same game content and errors; skill side screenshot-checked every run, baseline
never looked at the screen and 1/3 runs had the title/pause menu glued to the left edge. Verdict small; 1.1x / 1.3x.

## Notes
- Requires Godot 4.7+ and uv. Never extract a new version over an existing addons/godot_ai/ (use the dock's Update).
- Anonymous telemetry ON by default: opt out with `GODOT_AI_DISABLE_TELEMETRY=true` (or `DISABLE_TELEMETRY=true`)
  or in the editor.

## Sources
- https://github.com/hi-godot/godot-ai (README install/telemetry, opened 2026-12-11)
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; [04:24]-[05:50])
