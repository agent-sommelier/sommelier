---
id: skill-anthropic-doc-coauthoring
type: skill
title: doc-coauthoring (Anthropic official)
summary: "Official structured co-writing workflow for docs, proposals and specs: context gathering, section-by-section drafting, reader testing."
keywords: [document writing, co-authoring, proposal, technical document, writing, draft, draft a proposal, technical spec doc, section by section, write together, rfc document, write a report, structured writing, long document]
tags:
  activity: [writing, planning]
  technique: [subagent]
status: active
alternatives: [skill-humanizer, skill-anthropic-docx, skill-anthropic-docs]
superseded_by: none
source_url: https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring
install: "/plugin install example-skills@anthropic-agent-skills"
signals: {stars: 206664, last_commit: 2026-12-04, official: yes}
last_verified: 2026-12-11
---
## What
Three stages: gather context (ask, ingest files), refine structure and draft each section with the user, then
"reader test" the doc with a fresh subagent that has no context to find gaps.

## When to use / not
- Use: design docs, RFCs, proposals, decision docs written with the user.
- Not: quick emails/notes; marketing copy (see marketing skills).

## vs alternatives
- skill-humanizer: post-edit pass to remove AI-writing tells; complementary.
- skill-anthropic-docx: when the deliverable must be a Word file.

## Sources
- https://github.com/anthropics/skills
