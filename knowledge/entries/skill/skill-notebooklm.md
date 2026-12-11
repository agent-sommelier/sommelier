---
id: skill-notebooklm
type: skill
title: notebooklm-skill (PleasePrompto)
summary: "ARCHIVED repo (Sep 2026), do not install - queried NotebookLM notebooks via browser automation; use a Claude Project instead."
keywords: [notebooklm, ask documents, source-grounded answers, research, notebook lm, ask my documents, notebooklm skill, notebooklm notebooks, query notebooklm, google notebooklm, notebooklm alternative, query my pdfs]
tags:
  activity: [research]
  object: [pdf, browser]
  technique: [browser-automation]
status: watch
alternatives: []
pending_proposal: [prop-2026-12-11-deprecate-notebooklm]
superseded_by: none
source_url: https://github.com/PleasePrompto/notebooklm-skill
signals: {stars: 7810, last_commit: 2026-09-10, official: no, archived: yes}
last_verified: 2026-12-11
---
## What
Python + headless Chrome logs into NotebookLM once (persistent auth), manages a notebook library and asks
questions; answers come only from the uploaded sources, reducing hallucination and Claude-side tokens.

## When to use / not
- Use: large personal document corpora already in NotebookLM.
- Not: if you can load the documents into Claude directly or use a RAG/MCP connector.

## vs alternatives
- skill-academic-research-skills: Claude-native research/writing pipeline.

## Notes
- Repo archived Sep 2026 (README: no longer maintained; `gh api` archived=true, checked 2026-12-11). Do not install;
  use a maintained fork (check its activity first) or an alternative: put the documents into a Claude Project
  (feat-claude-app-memory-projects) or load them directly. Deprecation needs user approval (status stays `watch`) -> pending proposal
  proposals/2026-12-11-deprecate-notebooklm.md.
- `watch`: unofficial browser automation of a Google product (may break; ToS grey area); stores a Google session
locally - use a dedicated account. Install: clone into ~/.claude/skills and `pip install -r requirements.txt`.

## Sources
- https://github.com/PleasePrompto/notebooklm-skill
