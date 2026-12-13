---
id: skill-visual-explainer
type: skill
title: visual-explainer (nicobailon)
summary: "Generates rich self-contained HTML pages or slide decks for diagrams, diff reviews, plan audits, data tables and project recaps."
keywords: [visual explanation, diagram, html report, project summary, slides, visual explainer, html explainer, project recap, diff visualization, plan audit, data table page, visual summary, explain with diagrams, show me visually, pretty report]
tags:
  activity: [writing, data-analysis, presentation]
  object: [diagram, codebase]
  technique: []
status: watch
alternatives: []
implements: [strat-human-readable-agent-prs]
superseded_by: none
source_url: https://github.com/nicobailon/visual-explainer
install: "/plugin marketplace add nicobailon/visual-explainer && /plugin install visual-explainer@visual-explainer-marketplace"
signals: {stars: 11689, last_commit: 2026-11-25, official: no}
last_verified: 2026-12-11
---
## What
Instead of ASCII art or long text, the agent renders a styled HTML page (Mermaid/CSS diagrams, tables,
before/after diffs) and opens it in the browser. Commands for diff review, plan review, project recap.

## When to use / not
- Use: explaining architecture, reviewing a large diff, status recaps for humans.
- Not: editable diagrams for later hand editing (use Excalidraw).

## vs alternatives
- skill-excalidraw-diagram: hand-drawn editable .excalidraw files; prefer when diagrams will be edited.
- skill-kami: print/PDF-oriented documents.
- skill-humanlayer-show-me: lighter, chat-sized visuals (call trees, pseudocode) on demand.
- In Claude apps, artifacts can serve the same purpose without a skill.

## Notes
- `watch`: no independent source found (December 2026). The one blog found (webreactiva.com, 2026-05-22) was written from the repository, not from use.

## Sources
- https://github.com/nicobailon/visual-explainer
