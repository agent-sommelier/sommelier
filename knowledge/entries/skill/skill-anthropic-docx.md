---
id: skill-anthropic-docx
type: skill
title: docx (Anthropic official document skill)
summary: "Official Word skill: create, edit and read .docx with tracked changes, comments, styles and images via docx-js and OOXML editing."
keywords: [word, word document, docx, edit document, track changes, word template, edit word file, word comments, ms word, redline, word formatting, create word doc]
tags:
  activity: [document-processing, writing]
  object: [docx]
  technique: []
status: active
alternatives: [skill-kami]
related: [skill-anthropic-theme-brand]
superseded_by: none
source_url: https://github.com/anthropics/skills/tree/main/skills/docx
install: "/plugin install document-skills@anthropic-agent-skills"
signals: {stars: 206664, last_commit: 2026-12-04, official: yes}
last_verified: 2026-12-11
---
## What
New docs via docx-js; edits via unpacked OOXML with redlining (tracked changes) workflow; pandoc for reading.
Available in this environment as `anthropic-skills:docx`.

## When to use / not
- Use: the deliverable must be .docx, redlines, templates (.dotx).
- Not: shareable living docs (Claude Docs / Google Docs are better) or plain markdown.

## vs alternatives
- skill-anthropic-doc-coauthoring: the writing process; pair with docx for the output format.
- skill-kami: visually designed PDF/PNG instead of editable Word.
- skill-anthropic-docs: default for shareable documents (claude.ai Doc, exports to Word/PDF); use docx only when Word/tracked changes/templates are required.

## Notes
Source-available license. Needs node/python/pandoc/LibreOffice for some operations.

## Sources
- https://github.com/anthropics/skills
