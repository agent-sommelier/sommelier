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
status: watch
alternatives: [skill-visual-explainer, skill-obsidian-skills]
superseded_by: none
source_url: https://github.com/coleam00/excalidraw-diagram-skill
install: "git clone https://github.com/coleam00/excalidraw-diagram-skill.git && cp -r excalidraw-diagram-skill .claude/skills/excalidraw-diagram"
signals: {stars: 5429, last_commit: 2026-03-01, official: no}
last_verified: 2026-12-13
---
## What
Writes .excalidraw JSON for architecture, flows and concept diagrams; renders to PNG via Playwright, inspects
for overlaps/misaligned arrows and iterates.

## When to use / not
- Use: architecture, flow or concept diagrams you want as editable .excalidraw files with a self-check loop.
- Not: very large diagrams in one shot (output limit; build in parts) or read-only explainers.

## vs alternatives
- skill-visual-explainer: HTML/Mermaid pages, richer for tables and diffs; prefer for read-only explainers.
- skill-obsidian-skills (json-canvas): native Obsidian canvases; prefer inside a vault.

## Notes
`watch`: no independent source found (December 2026). No commits since 2026-03; renderer setup needs
Python (uv) + Playwright Chromium. Repo has about 31 open issues.

## Sources
- https://github.com/coleam00/excalidraw-diagram-skill (README, opened 2026-12-13)
