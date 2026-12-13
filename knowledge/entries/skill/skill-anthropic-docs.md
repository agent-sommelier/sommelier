---
id: skill-anthropic-docs
type: skill
title: docs (Anthropic skill for claude.ai Docs via the Claude Docs connector)
summary: "Installed official skill: default for docs to keep/share; editable, commentable claude.ai Doc; exports Word/PDF/MD/Google Docs"
keywords: [document, write a document, report, proposal, resume, cover letter, claude docs, shared document, report doc, shareable doc, export to word, editable doc, export to pdf, write a resume, policy document]
tags:
  activity: [writing, document-processing]
  object: [claude-app, docx, pdf]
  technique: [artifact]
status: active
alternatives: [skill-anthropic-docx]
related: [skill-anthropic-google-workspace]
superseded_by: none
source_url: https://claude.ai
signals: {official: yes}
last_verified: 2026-12-13
---
## What
`anthropic-skills:docs` drives the "Claude Docs" connector: makes a claude.ai Doc (editable, shareable, comment
threads) for reports, proposals, resumes, letters, policies, guides. Exports to Word, PDF, Markdown or Google Docs, so
"I need a file to send" is not a reason to pick .docx. Flow: call the connector guide first, create the doc with
headings only, then fill it.
Available when it appears in your session's skill listing and the connector is connected.
Per the help center: docs start private, share by link or invite, export to Word, PDF, Markdown, HTML,
plain text or Google Docs; charts do not refresh by themselves; not available in Claude Code.

## When to use / not
- Use: any document meant to be kept, shared, commented on, printed or signed.
- Not: Word explicitly requested, tracked changes, or editing an existing .docx/template (skill-anthropic-docx);
  plans/summaries asked in chat stay in chat; repo docs belong in the codebase.

## vs alternatives
- skill-anthropic-docx: local .docx files with tracked changes/templates.
- feat-claude-app-create-surfaces: the same Docs surface used from the claude.ai UI.
- skill-anthropic-doc-coauthoring: a writing workflow, not a storage/sharing surface.

## Sources
- https://support.claude.com/en/articles/16923645-get-started-with-claude-docs (official help center: Claude Docs, plans, sharing, export, limits)
- Session skill listing (Claude desktop, 2026-12-11): description of `anthropic-skills:docs`; Claude Docs connector instructions.
