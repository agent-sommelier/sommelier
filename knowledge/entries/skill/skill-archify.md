---
id: skill-archify
type: skill
title: Archify - interactive architecture and workflow diagrams as one HTML file
summary: "Idea, plan, workflow or codebase -> one self-contained interactive HTML diagram (click to expand); JSON->HTML CLI, compare/delta mode"
keywords: [architecture diagram, diagram, structure diagram, workflow diagram, process map, interactive diagram, archify, system diagram, html diagram, flowchart, clickable diagram, visualize codebase, system overview]
tags:
  activity: [architecture, writing]
  object: [diagram, codebase]
  technique: [artifact]
status: active
alternatives: [skill-excalidraw-diagram, skill-visual-explainer, tool-graphify]
superseded_by: none
source_url: https://github.com/tt-a1i/archify
install: "npx skills add tt-a1i/archify -g   (README also offers an llms.txt install prompt)"
signals: {stars: 107400, license: Apache-2.0, version: v3.3.5, official: no}
last_verified: 2026-12-11
---
## What
Agent writes typed JSON; a zero-dependency Node CLI (`validate`, `preview`, `deliver`, `doctor`) compiles it into a
self-contained HTML/SVG diagram (10 types: architecture, sequence, workflow...). Extras: one-page explainer answers,
Architecture Diagnosis (cycles, coupling, hotspots for JS/TS, Python, Java, Go, Rust, C/C++), story videos, PR
walkthroughs, and `compare architecture base.json head.json` -> Architecture Delta page.

## When to use / not
- Use: explaining a system or an AI-agent team workflow to staff/outsourcers as one file; PR architecture deltas.
- Not: hand-drawn sketch style (skill-excalidraw-diagram); prose explainers (skill-visual-explainer).

## vs alternatives
- skill-excalidraw-diagram: hand-drawn look with a render-check loop; editable in Excalidraw.
- skill-visual-explainer: HTML explainer pages for concepts; less structured diagram schema.

## Notes
- Many copies exist on skills.sh; install from tt-a1i only. Video presents it for non-code business workflows.

## Sources
- https://github.com/tt-a1i/archify (README, opened 2026-12-11)
- https://www.youtube.com/watch?v=4vMut4ZEUoY (Onkeuteuri, 2026-12-08; [07:18]-[07:42])
