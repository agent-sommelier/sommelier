---
id: skill-anthropic-pptx
type: skill
title: pptx (Anthropic official presentation skill)
summary: "Official PowerPoint skill: create decks (pptxgenjs), edit templates, read/extract slides and notes, render thumbnails for visual QA."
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
last_verified: 2026-12-13
---
## What
Creates decks with a pptxgenjs script (structured decks, theme applied afterwards), edits an existing deck or
template by unpacking and changing the slide XML, reads slide text and notes with a script, makes a thumbnail
grid and runs a validator for checking.
Available in this environment as `anthropic-skills:pptx`.

## When to use / not
- Use: any task that touches a .pptx/.potx: new decks, small edits to an existing deck, extracting text and notes.
- Not: designer-grade decks with animations and native charts from long documents (skill-ppt-master).

## vs alternatives
- skill-ppt-master: native shapes, animations, charts, narration, own templates; prefer for polished decks from documents.
- skill-kami: static PDF/PNG/PPTX one-pagers with strong typography.

## Notes
Source-available license. Visual quality is functional rather than designer-grade.

## Sources
- https://github.com/anthropics/skills (skills/pptx/SKILL.md, opened 2026-12-13)
