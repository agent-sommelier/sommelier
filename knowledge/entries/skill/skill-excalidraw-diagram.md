---
id: skill-excalidraw-diagram
type: skill
title: excalidraw-diagram-skill (Cole Medin)
summary: "Generates Excalidraw diagrams that argue visually, with a Playwright render loop so the agent checks and fixes its own layout."
keywords: [diagram, excalidraw, sketch diagram, architecture drawing, flowchart, hand-drawn diagram, whiteboard diagram, visual argument, visual explainer, concept map, draw boxes and arrows]
tags:
  activity: [writing, architecture, design]
  object: [diagram]
  technique: [verification]
status: active
alternatives: [skill-visual-explainer, skill-obsidian-skills]
superseded_by: none
source_url: https://github.com/coleam00/excalidraw-diagram-skill
install: "git clone https://github.com/coleam00/excalidraw-diagram-skill.git && cp -r excalidraw-diagram-skill .claude/skills/excalidraw-diagram"
signals: {stars: 5429, last_commit: 2026-03-01, official: no}
last_verified: 2026-12-11
---
## What
Writes .excalidraw JSON for architecture, flows and concept diagrams; renders to PNG via Playwright, inspects
for overlaps/misaligned arrows and iterates.

## vs alternatives
- skill-visual-explainer: HTML/Mermaid pages, richer for tables and diffs; prefer for read-only explainers.
- skill-obsidian-skills (json-canvas): native Obsidian canvases; prefer inside a vault.

## Notes
No commits since 2026-03 but stable; renderer setup needs Python + Playwright Chromium.

## Sources
- https://github.com/coleam00/excalidraw-diagram-skill
