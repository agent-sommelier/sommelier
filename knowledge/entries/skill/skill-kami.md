---
id: skill-kami
type: skill
title: Kami (tw93) document layout and export
summary: "Layout rules and templates so agents export well-typeset PDF, PNG and editable PowerPoint from content (reports, resumes, one-pagers)."
keywords: [document layout, export pdf, report design, resume, print layout, kami, typeset pdf, one-pager, resume pdf, make a pdf, nice looking pdf, printable report, export to powerpoint]
tags:
  activity: [writing, document-processing, design]
  object: [pdf, slides]
  technique: []
status: watch
alternatives: [skill-ppt-master, skill-visual-explainer]
superseded_by: none
source_url: https://github.com/tw93/Kami
install: "npx skills add tw93/kami -a claude-code -g -y"
signals: {stars: 12796, last_commit: 2026-12-05, official: no}
last_verified: 2026-12-13
---
## What
"Good content deserves good paper": typographic rules + HTML templates rendered to PDF/PNG/PPTX. By tw93
(author of Pake/Mole); strong CJK typography support.

## When to use / not
- Use: polished reports, one-pagers, resumes, printable handouts, Korean/CJK documents.
- Not: editing existing PDFs or forms (use skill-anthropic-pdf).

## vs alternatives
- skill-anthropic-pdf: manipulation (merge, fill forms, extract); prefer for processing.
- skill-ppt-master: full native-PPTX deck generation; prefer for slide decks.
- skill-visual-explainer: HTML explainer pages/diagrams; prefer for technical visual recaps.

## Notes
`watch`: no independent source found (December 2026). Maintained (MIT, no open issues); nine built-in
document templates plus a landing page; sample PDFs in the README.

## Sources
- https://github.com/tw93/Kami (README, opened 2026-12-13)
