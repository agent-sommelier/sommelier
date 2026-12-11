---
id: skill-img2threejs
type: skill
title: img2threejs - reference photo to procedural three.js model
summary: "Rebuilds a reference-photo object as code-only, part-by-part three.js model w/ quality gates; A/B: much closer to photo, ~4x time, ~5x cost"
keywords: [photo to 3d, image to 3d, threejs, 3d model, game props, 3d asset, three.js model, reference photo, procedural model, 3d from picture, web 3d object, photo to model]
tags:
  activity: [creative-coding, game-dev]
  object: [3d, web-ui]
  technique: [verification]
status: active
alternatives: [tool-creative-asset-generators]
implements: [strat-reference-image-first-build]
superseded_by: none
source_url: https://github.com/img2threejs/img2threejs
install: "npx --yes img2threejs@latest install   (then restart the agent; optional domain plugins via npx @img2threejs/img2)"
signals: {stars: 22968, last_commit: 2026-12-10, license: Apache-2.0, official: no}
last_verified: 2026-12-11
---
## What
Skill + Python/Node tooling that turns one reference image into a procedural three.js model: per-part spec, material
regions matched against a material registry, renders from fixed cameras and a per-region comparison gate before
acceptance; resumable state checklist. Optional domain plugins (character, cs2, interior, pixi2d).

## When to use / not
- Use: game props or product objects that must match a reference photo, delivered as code (no mesh files).
- Not: rough placeholder shapes (plain Claude is fine and 4x faster); organic scans (use a 3D generator).

## Measured (A/B, 1 run)
Tin wind-up robot photo: skill version matched claws, goggle eyes and glossy paint, ~30 separate parts with an
exploded view; baseline decent but proportions/paint off. 7.2 -> 29.2 min (4x), cost 4.9x.

## vs alternatives
- tool-creative-asset-generators (Tripo etc.): mesh output, faster, but external account and not code.
- strat-reference-image-first-build: the general practice; this skill automates the compare loop for three.js.

## Notes
Needs Python + Node; installer links the skill into every agent it finds (check `doctor`).

## Sources
- https://github.com/img2threejs/img2threejs (README install, opened 2026-12-11)
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; [01:07]-[02:50])
