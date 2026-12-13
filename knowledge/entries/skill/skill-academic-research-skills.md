---
id: skill-academic-research-skills
type: skill
title: Academic Research Skills (Imbad0202)
summary: "Staged academic pipeline: literature research, writing, simulated peer review, revision and finalization with citation checks."
keywords: [paper, academic research, literature review, write a paper, peer review, research, academic paper, thesis, citation check, research paper, dissertation, journal submission, cite sources, related work]
tags:
  activity: [research, writing]
  object: [pdf]
  technique: [subagent]
status: active
alternatives: [skill-k-dense-scientific-skills, skill-last30days, skill-notebooklm, skill-anthropic-deep-research]
superseded_by: none
source_url: https://github.com/Imbad0202/academic-research-skills
install: "/plugin marketplace add Imbad0202/academic-research-skills && /plugin install academic-research-skills"
signals: {stars: 60570, last_commit: 2026-12-13, official: no}
last_verified: 2026-12-13
---
## What
research -> write -> review -> revise -> finalize, with role-played reviewers and integrity checks
(fabricated-citation detection). Human approval gate at each stage; the claim-audit pass is opt-in
(`ARS_CLAIM_AUDIT=1`). Licence CC BY-NC 4.0 (non-commercial).

## When to use / not
- Use: drafting, reviewing and revising a paper where you stay the author and check every claim.
- Not: commercial deployment (licence), empirical data analysis or formal modelling (an independent
  evaluation rates it stronger on writing and review), or unattended runs.

## vs alternatives
- skill-k-dense-scientific-skills: domain tools/databases (bio, chem, stats) rather than the writing pipeline.
- skill-notebooklm: ARCHIVED Sep 2026 (unmaintained, do not install) - for a fixed corpus use a Claude Project
  (feat-claude-app-memory-projects) instead.
- skill-last30days: recent community discussion, not literature.

## Notes
Always verify citations manually; pipeline is long and token-heavy. Audit-gating quality depends on a
user-supplied calibration set (independent evaluation, 2026-11).

## Sources
- https://github.com/Imbad0202/academic-research-skills (README v3.24.6, opened 2026-12-13)
- https://bhanneke.github.io/RISE/projects/academic-research-skills/ (B. Hanneke, RISE catalog, scored 2026-11-24; independent evaluation: strong transparency and claim-audit harness, CC BY-NC limits deployment, weaker on empirical analysis)
