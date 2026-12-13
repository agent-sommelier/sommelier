---
id: strat-claude-as-local-universal-interface
type: strategy
title: Claude Code as a universal interface to your computer and personal tools
summary: "Use Claude Code for local chores - ffmpeg edits, Whisper transcripts, CSV analysis, disk cleanup - and to build small personal CLIs."
keywords: [computer tasks, file cleanup, personal tools, video editing, csv analysis, pc automation, local chores, clean up downloads, personal cli, convert files, rename photos, not just coding, free up disk space, transcribe audio, batch convert]
tags:
  activity: [automation, data-analysis, document-processing]
  object: [claude-code]
  technique: [prompting, skill]
status: active
alternatives: []
related: [tool-ffmpeg]
superseded_by: none
source_url: https://github.com/ykdojo/claude-code-tips
signals: {evidence: medium, official: no}
last_verified: 2026-12-13
---
## What
- Describe the outcome, let Claude pick the tool: "cut 0:30-1:10 from this video and make a 720p GIF" (ffmpeg),
  "transcribe these voice memos" (Whisper), "which customers churned last quarter?" (CSV + pandas),
  "free 20 GB" (`docker system prune`, cache dirs - review before deleting).
- Personal software: ask for tiny tools around your life (a Slack CLI on the Node SDK, a receipt renamer,
  a bookmark search) - ykdojo tip 37; keep them in a `~/tools` repo with a CLAUDE.md.
- Turn repeats into skills so the next request is one line.
- Get output out: `/copy`, write to a file and open it, or publish an HTML artifact (tip 33).

## When to use / not
- Use: one-off chores with fiddly CLI flags; data questions on local files; glue between apps.
- Not: destructive operations without a dry run; files you shouldn't send to a cloud model.

## Pros / Cons
- Pros: no need to remember tool syntax; builds reusable personal tooling over time.
- Cons: permission prompts; risk of deleting the wrong thing - ask for a plan/dry-run first.

## Cases
- Every's team: CSV of a year of content performance analysed, card transactions turned into a categorised expense page
  (Every, 2025-10-09). Advice there: start Claude Code in a dedicated folder, not the root, since it can reach whatever
  folder it starts in.
- Cleanup gone wrong: one user report (unverified, via AI Incident Database 1719, 2026-09-19) says a sub-agent repairing
  copies followed Windows directory junctions into the live project and deleted about 48,000 files. Deletions made
  through Bash are not covered by `/rewind`.

## vs alternatives
- strat-agent-readable-artifact-formats: design the files/tools so Claude can operate them well.

## Sources
- https://github.com/ykdojo/claude-code-tips (tips 10, 29, 33, 37; opened 2026-12-13, not archived)
- https://every.to/source-code/how-to-use-claude-code-for-everyday-tasks-no-programming-required (Katie Parrott, Every,
  2025-10-09; non-coding local use: CSV analysis, expense report, folder-scope warning)
- https://incidentdatabase.ai/cite/1719/ (AI Incident Database; single unverified report of mass deletion)
