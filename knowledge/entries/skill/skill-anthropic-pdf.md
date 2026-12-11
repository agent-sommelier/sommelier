---
id: skill-anthropic-pdf
type: skill
title: pdf (Anthropic official document skill)
summary: "Official PDF skill: extract text/tables, merge/split/rotate, fill forms, watermark, OCR scans, and create PDFs via Python libraries."
keywords: [pdf, edit pdf, extract pdf, merge pdf, ocr, split pdf, pdf text extraction, fill pdf form, scanned pdf, watermark, pdf tables, pdf to csv, pdf to text, combine pdfs, read a pdf]
tags:
  activity: [document-processing]
  object: [pdf]
  technique: []
status: active
alternatives: [skill-kami]
superseded_by: none
source_url: https://github.com/anthropics/skills/tree/main/skills/pdf
install: "/plugin install document-skills@anthropic-agent-skills"
signals: {stars: 206664, last_commit: 2026-12-04, official: yes}
last_verified: 2026-12-11
---
## What
pypdf/pdfplumber/reportlab recipes plus form-filling scripts. Powers Claude.ai's file features; available in this
environment as `anthropic-skills:pdf` without installing.

## When to use / not
- Use: any PDF processing; fillable forms; extracting tables.
- Not: designing beautiful new documents from scratch (Kami gives better typography).

## vs alternatives
- skill-kami: layout/typesetting templates for new PDFs; prefer for polished output.

## Notes
Document skills are source-available (proprietary license), not open source. Runs local Python scripts.

## Sources
- https://github.com/anthropics/skills
