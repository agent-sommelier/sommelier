---
id: mcp-blender
type: mcp
title: Blender MCP (ahujasid mcp-for-blender)
summary: "Drives a live Blender session (bpy code, viewport look, CC0 assets, 3D generators); A/B on game asset: more mesh defects than plain Claude."
keywords: [blender, blender mcp, 3d modeling, rendering, 3d automation, 3d scene, live blender, blender viewport, bpy, 3d object, blender python, control blender]
tags:
  activity: [creative-coding, video-production, game-dev]
  object: [3d]
  technique: []
status: active
alternatives: [skill-blender-skills, tool-creative-asset-generators]
related: [strat-agent-readable-artifact-formats]
superseded_by: none
source_url: https://github.com/ahujasid/mcp-for-blender
install: "claude mcp add blender uvx mcp-for-blender  (plus the addon.py Blender add-on, Blender 3.0+, uv)"
signals: {stars: 38200, forks: 3500, official: no}
pending_proposal: [prop-2026-12-11-blender-mcp-vs-skills]
last_verified: 2026-12-11
---
## What
Third-party (not made by Blender) bridge: a Blender add-on opens a local socket; the MCP server exposes tools.
- `execute_blender_code`: arbitrary Python (bpy) in the live session - modeling, materials, lights, Cycles renders.
- `look`: viewport / camera / multi-angle sheets / animation frames / renders - lets Claude see its own result.
- `search_assets` / `import_asset`: Poly Haven CC0 HDRIs, textures, models (no key); Sketchfab, Poly Pizza (keys).
- `generate_3d`: Hyper3D Rodin, Hunyuan3D, Tripo, Meshy, World Labs (keys or paid tier).
- PyPI package renamed `blender-mcp` -> `mcp-for-blender` (old `uvx blender-mcp` still runs).

## When to use / not
- Use: 3D scenes, product shots, animation and renders where a human doesn't want to open Blender (video #33:
  creator never opened Blender; #38/#42 used Blender via Higgsfield's MCP + Cycles).
- Not: unattended/batch renders - run headless `blender -b -P script.py` instead (#14, #37 used headless Blender +
  ffmpeg); web-delivered 3D - three.js in code is lighter.

## Measured (A/B, 3 runs, Opus 5.5)
"Game wooden crate, export FBX": overlapping-face (z-fighting) defects 43/2/94 (median 43) with this MCP vs
median 22 for plain Claude running Blender headless via bpy and median 0 with skill-blender-skills. Faster and
cheaper (0.6x time, 0.9x cost) but the only "none (worse)" verdict of 13 tested skills/MCPs despite the most stars.
Author: use it only to iterate conversationally while watching Blender.

## Pros / Cons
- Pros: very popular; visual feedback via `look`; asset libraries and generators in one place.
- Cons: socket has no auth/encryption - keep it on localhost; arbitrary code execution (save work first; opt-in
  `BLENDER_MCP_SAFE_MODE=1`); anonymous usage telemetry on by default (`DISABLE_TELEMETRY=true`); run one server
  instance only; license GPL-3.0 from v2.4.0 (MIT up to 2.3.4).

## vs alternatives
- skill-blender-skills: headless bpy + mesh QA checks; measured far fewer defects for game-ready assets. Making it
  the default over this MCP is undecided -> pending proposal proposals/2026-12-11-blender-mcp-vs-skills.md.
- strat-agent-readable-artifact-formats: plain bpy scripts in the repo are diffable and need no live session.
- tool-creative-asset-generators: standalone generators when you don't need Blender at all.

## Sources
- https://github.com/ahujasid/mcp-for-blender (README: tools, install, security; opened 2026-12-11)
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; 13-skill with/without A/B [09:10]-[10:55])
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks; #42 [03:29], #38 [05:52], #33 [07:58], #24 [11:50], #14 [15:57])
