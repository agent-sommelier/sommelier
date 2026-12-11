---
id: skill-anthropic-pptx
type: skill
title: pptx (Anthropic official presentation skill)
summary: "Official PowerPoint skill: create decks (html2pptx), edit templates, read/extract slides and notes, render thumbnails for visual QA."
keywords: [ppt, powerpoint, slides, presentation, slide deck, pptx, edit slides, pitch deck, slides template, make a presentation, speaker notes, edit powerpoint]
tags:
  activity: [presentation, document-processing]
  object: [slides]
  technique: [verification]
status: active
alternatives: [skill-ppt-master, skill-kami]
related: [skill-anthropic-theme-brand]
superseded_by: none
source_url: https://github.com/anthropics/skills/tree/main/skills/pptx
install: "/plugin install document-skills@anthropic-agent-skills"
signals: {stars: 206664, last_commit: 2026-12-04, official: yes}
last_verified: 2026-12-11
---
## What
Builds slides from HTML via html2pptx or edits OOXML of an existing template; thumbnail grid for checking.
Available in this environment as `anthropic-skills:pptx`.

## vs alternatives
- skill-ppt-master: native shapes, animations, charts, narration, own templates; prefer for polished decks from documents.
- skill-kami: static PDF/PNG/PPTX one-pagers with strong typography.

## Notes
Source-available license. Visual quality is functional rather than designer-grade.

## Sources
- https://github.com/anthropics/skills
