---
id: strat-3d-scene-realism-lighting
type: strategy
title: Realism tricks for code-built 3D scenes - lighting first, deliberate imperfection
summary: "Photoreal look for code-built 3D scenes: lighting first (one low sun + haze), deliberate imperfection, baked light, world-space styles"
keywords: [realism, realistic, photorealistic, looks real, lighting, light baking, realistic 3d, baked lighting, looks fake, 3d scene lighting, three.js scene, soft shadows, atmosphere haze]
tags:
  activity: [creative-coding, design]
  object: [3d]
  technique: [prompting]
status: watch
alternatives: []
related: [strat-reference-image-first-build, strat-blind-critic-subagent]
superseded_by: none
source_url: https://youtu.be/5xOdW1uoqLg
signals: {evidence: low, official: no}
last_verified: 2026-12-11
---
## What
Concrete instructions to put in a 3D prompt or spec (from the video's top Claude works; creator claims):
- Lighting before detail: "one low sun + light haze" beats adding more geometry (#42 company tip, 10-agent city).
- Deliberate imperfection: windows offset by a few mm, ~5% of roof tiles removed on purpose (#42) - perfect grids
  read as fake (critics noted identical buildings in a grid in #32).
- Pre-bake path-traced lighting instead of real-time lights so it looks real on laptop GPUs; no 3D assets or
  textures needed (#43 code-built bedroom, repo public).
- Reproducibility rules: fix the random seed, every dimension in metres (#43).
- Painterly styles: place strokes at 3D points fixed in world space so they don't slide with the camera (#6,
  ~1.5M strokes/frame at 200 fps).
- Extend real material: scan of a painting at the centre, shaders continue it with measured colours and stroke
  angles (#2 Starry Night ride).
- Scale tricks: one representative per cell for neighbour checks to run 1.04M GPU agents at 60 fps (#26).

## When to use / not
- Use: three.js/WebGPU scenes, Blender scenes driven by Claude, product/architecture visualisation.
- Not: stylised flat UI; when real assets/photogrammetry are available (use them instead); engine, gameplay,
  simulation or performance work (voxel engines, GPU particle sims, walking physics) - those need staged builds and
  measurement (strat-small-to-large-staged-build, strat-instrument-unperceivable-quality), not look tricks.

## Pros / Cons
- Pros: cheap prompt lines with big perceived-quality gains; numbers Claude can verify.
- Cons: anecdotal (single showcases); tuned for looks, not physical accuracy.

## vs alternatives
- strat-reference-image-first-build: a target image fixes the look; these tricks close the last realism gap.
- strat-blind-critic-subagent: "spot the real" critic finds which of these tricks is missing.

## Sources
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16; #43 [03:09]-[03:13], #42 [03:29]-[04:04], #32 [08:22],
  #26 [11:09], #6 [20:06]-[20:18], #2 [21:53]-[21:58])
