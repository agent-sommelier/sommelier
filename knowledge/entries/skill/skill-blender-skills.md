---
id: skill-blender-skills
type: skill
title: blender-skills (EL4CTEO) - Blender workflows with QA checks
summary: "Blender 5.x agent skills via bpy (modeling, UVs, PBR, baking, rigging, export, asset QA); A/B: z-fighting defects median 22 -> 0, ~2.2x cost"
keywords: [blender, blender skills, 3d modeling, game assets, fbx, 3d assets, uv unwrap, pbr textures, rigging, fbx export, bake textures, blender python, z-fighting, model a character]
tags:
  activity: [creative-coding, game-dev]
  object: [3d]
  technique: [plugin, verification]
status: active
alternatives: []
related: [tool-creative-asset-generators, strat-agent-readable-artifact-formats]
superseded_by: none
source_url: https://github.com/EL4CTEO/blender-skills
install: "/plugin marketplace add EL4CTEO/blender-skills  then  /plugin install blender-agent-skills@blender-agent-skills"
signals: {stars: 6713, last_commit: 2026-12-16, license: MIT, official: no}
last_verified: 2026-12-18
---
## What
Skill pack for Claude Code, Codex, Gemini CLI, Copilot, Cursor: blender-core, modeling, UVs, PBR, baking, rigging,
animation, export and blender-asset-qa (self-checks meshes before export). Drives Blender with Python scripts, no
live socket. Also `npx @el4cteo/blender-skills --project . --agent claude --skills blender-core,blender-asset-qa`
(`--agent`: claude, agents, codex, opencode, gemini, copilot, cursor, all or auto; the npm release can lag the repo).

## When to use / not
- Use: game-ready assets (FBX/GLB for Unity/Unreal) where mesh defects matter.
- Not: conversational tweaking while watching the viewport (mcp-blender is built for that, with lower quality).

## Measured (A/B, 3 runs)
"Game wooden crate, export FBX": overlapping-face (z-fighting) defects 1/0/0 (median 0) vs plain Claude 2..34
(median 22) vs mcp-blender 43/2/94 (median 43). Also exported separate Unity and Unreal variants. 2.3x time, 2.2x cost.

## Notes
Needs Blender 5.2+ (README targets Blender 5.2 LTS and 5.3; 2.1.0 merged workflows into 28 skills plus 45 headless tools).

## Sources
- https://github.com/EL4CTEO/blender-skills (README and docs/install.md, opened 2026-12-18)
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; [08:57]-[10:49])
