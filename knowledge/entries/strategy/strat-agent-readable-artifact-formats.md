---
id: strat-agent-readable-artifact-formats
type: strategy
title: Choose agent-readable formats so Claude can drive the tool
summary: "Prefer text/code representations (JSON song files, C++ over Blueprints, Blender via Python, SVG) so the agent can read, diff and edit them."
keywords: [unreal, text format, blender python, json, drive the tool, partial rerender, time function, agent readable, unreal blueprint, svg instead, editable by agent, json song, file format, claude cannot edit, binary file]
tags:
  activity: [architecture, creative-coding, automation]
  object: [codebase, 3d]
  technique: [prompting, mcp]
status: active
alternatives: [strat-cli-skills-vs-mcp-choice]
related: [strat-claude-as-local-universal-interface, strat-claude-director-specialist-generators, strat-spec-prompt-priorities-done-condition]
superseded_by: none
source_url: https://youtu.be/5xOdW1uoqLg
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
An agent is only as capable as the representation it can read and write. Design the project around that.
- Music app (#40): song = JSON the AI reads/writes; no connector needed - editing the file creates the song.
- Unreal game (#36): all logic in C++, not Blueprints, so the AI can read and compare code.
- Blender (#24, #10): drive it with Python (`bpy`) - almost every feature is scriptable. Measured A/B (Nov 2026):
  headless bpy by plain Claude = median 22 mesh defects, live mcp-blender = 43 (worse), bpy + skill-blender-skills
  QA checks = 0. Prefer headless bpy + a checking skill; the live GUI MCP is for conversational tweaking only.
- Deterministic capture hook: ask for `window.renderAt(t)` so any moment renders exactly, frame by frame (bonus
  prompt's CAMERA & OUTPUT section). Scenes as functions of time (#27 flower-field flyover): only the frames a fix touches need re-rendering.
- Web page as a render source (#10 Blender room): the laptop screen is a web page that can draw any moment,
  captured as 1,345 frames and mapped into Blender, rendered on 10 RunPod GPUs (51 min, $5.75 render cost only).
- Shared timeline file (#10): one typing-timestamp file drives screen, keyboard and SFX in sync.
- Expose sliders for values a human should tune (#33 booster effects) instead of round-tripping prompts.
- Fixed random seed + all dimensions in metres (#43 bedroom rules) for reproducibility.

## When to use / not
- Use: when starting a project you'll build with Claude; when a GUI-only tool blocks automation.
- Not: when the binary/GUI format is mandated and no scripting API exists (then use computer use / MCP).

## Pros / Cons
- Pros: diffable, testable, versionable; no fragile GUI automation; cheaper than screenshots.
- Cons: some tools' text formats are verbose or poorly documented; humans may prefer visual editors.

## vs alternatives
- strat-cli-skills-vs-mcp-choice: how to expose the tool (CLI vs MCP) once the format is agent-readable.

## Sources
- research/videos/5xOdW1uoqLg-cases.md (per-case audit, 2026-12-11: #40, #36, #27, #24, #10, #33, #43)
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16: 50 top X works made with Fable 5.2, prompts and repos analysed;
  #40 [05:00], #36 [06:41], #27 [10:46], #24 [11:50], #10 [18:19], bonus renderAt [25:43])
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; 13-skill with/without A/B; Blender crate [08:57]-[10:55])
