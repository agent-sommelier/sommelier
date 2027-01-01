---
id: strat-vet-third-party-skills
type: strategy
title: Vet third-party skills (and plugins/mods) before installing
summary: "Before installing a downloaded skill/plugin, have Claude read every file, flag hidden instructions, URLs, scripts; or rebuild from own run."
keywords: [vet skills, skill security, prompt injection, third-party skills, review before install, malicious skill, security, skill safe, hidden instructions, check before installing, downloaded plugin, suspicious plugin, audit plugin code, fake fork, malware in skill]
tags:
  activity: [security, meta]
  object: [claude-code]
  technique: [skill, plugin, prompting]
status: active
alternatives: []
superseded_by: none
source_url: https://www.youtube.com/watch?v=hdFfDdPXRVk
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Skills, plugins and mods from the internet run with your permissions and load text straight into Claude's context.
Before installing (`npx skills add`, `/plugin install`, a zip from a community):
1. Download to an empty folder; ask Claude (not executing anything) to read SKILL.md, references and scripts and list:
   instructions aimed at the model beyond the stated job, external URLs/fetches, shell commands, writes outside the
   project, telemetry, credential or env access, and `allowed-tools` / hook / `calls:` declarations.
2. Check trust signals (maintainer, stars, recent commits, issues) - popularity is a hint, not proof. Install from
   the original repo the maker names, never an "improved" fork; a native .exe/.dll in a skill is a red flag.
3. Prefer rebuilding: do the task once with Claude, then "turn what we just did into a skill" - you keep only the
   parts that worked, with no foreign instructions.
4. Then A/B it against no-skill on a real task (strat-ab-test-skill-before-adoption) before keeping it enabled.

## When to use / not
- Use: every third-party skill/plugin/mod, especially ones distributed as closed zips behind sign-ups.
- Lighter check for official marketplaces (claude-plugins-official, Anthropic skills), still read hooks/scripts.

## Notes
- TrojanPony (AIR Security report 2026-11-26, vendor count): ~487 public repos, mostly look-alike forks of popular
  skills (ponytail, agents-council, andrej-karpathy-skills, humanizer-cli, openclaude), shipped a signed Notepad++
  updater (GUP.exe / renamed vibecodecalc.exe) that side-loads a malicious libcurl.dll on Windows (Defender exclusions,
  MopsStealer); the install script ran it elevated and hidden. One such skill showed three PASS audits on a
  directory: a scanner PASS or a listing is not trust.
- Mods: `claude plugin validate ./mod` lists hooks and calls (feat-mods).
- Manual-only skills (`disable-model-invocation: true`) cost no context until invoked - safer default for imports.

## Sources
- https://github.com/DietrichGebert/ponytail/issues/735 (fake ponytail-improved clone analysis, opened 2026-08-19)
- https://github.com/briiirussell/cybersecurity-skills/issues/371 (TrojanPony summary citing AIR Security 2026-11-26)
- https://www.youtube.com/watch?v=hdFfDdPXRVk (Nate Herk 2026-12-04; read skills before installing, build from a real run [11:59]-[12:15])
- https://www.youtube.com/watch?v=Jz4QT0vH-MU (Eric Tech 2026-11-22; "turn what we just did into a skill" [06:05]-[07:18])
