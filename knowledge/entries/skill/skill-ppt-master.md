---
id: skill-ppt-master
type: skill
title: PPT Master (hugohe3)
summary: "Turns documents or topics into native, editable PowerPoint decks with real shapes, animations, data charts, narration and custom templates."
keywords: [ppt, powerpoint, presentation, make slides, slide deck, ppt master, editable powerpoint, document to slides, slides with animations, native pptx, make a presentation, pitch deck, powerpoint file]
tags:
  activity: [presentation, document-processing]
  object: [slides, pdf]
  technique: []
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/hugohe3/ppt-master
signals: {stars: 83753, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
Workflow skill: analyse source material -> plan -> design SVG pages -> convert to native PPTX (DrawingML shapes,
transitions, charts/tables, speaker-note narration audio). Supports your own .pptx templates.

## When to use / not
- Use: designed decks from PDFs/reports; needs editable output.
- Not: quick text-only slides (official pptx skill is lighter).

## vs alternatives
- skill-anthropic-pptx: official, simpler, edits existing decks well; prefer for small edits.

## Notes
Install = clone repo + `pip install -r requirements.txt` (Python 3.10-3.14); dedicated Windows guide. Heavy token use per deck.

## Sources
- https://github.com/hugohe3/ppt-master
