---
id: skill-humanlayer-rpi
type: skill
title: HumanLayer rpi skill (research questions -> research -> design -> outline -> implement)
summary: "HumanLayer /rpi: neutral research questions -> research -> design/PRD/TDD -> outline -> phased implement; docs in .agents/artifacts"
keywords: [research plan implement, rpi, research questions, prd, technical design, staged implementation, context engineering, implementation plan, humanlayer, phased implementation, complex feature, plan before coding, spec first]
tags:
  activity: [coding, planning, architecture]
  object: [codebase]
  technique: [subagent, context-management, planning-mode]
status: active
alternatives: [tool-bmad-method]
related: [strat-vet-third-party-skills, skill-humanlayer-show-me]
implements: [strat-spec-driven-development-files, strat-research-plan-implement-fic]
superseded_by: none
source_url: https://github.com/humanlayer/skills
install: "npx skills add humanlayer/skills --skill rpi"
signals: {stars: 6100, license: MIT, official: no}
last_verified: 2026-12-11
---
## What
The 2026 packaged form of Dex Horthy's Research-Plan-Implement method (replaces the 2025 `research_codebase` /
`create_plan` / `implement_plan` commands). Manual-only skill (description: use only when invoked by name);
`/rpi <task>` in Claude Code, `$rpi` in Codex.
1. Research QUESTIONS: 2-7 neutral, current-state questions with source pointers; the desired change is saved
   separately (`NN-request-*.md`) so research stays objective.
2. RESEARCH: facts from live code via locator/analyzer/pattern-finder/web-search subagents.
3. One flow, chosen by the user: design discussion (few clear options) | PRD -> TDD (bigger feature, open product
   questions) | TDD only (fixes, refactors) | research only.
4. STRUCTURE OUTLINE: ordered vertical-slice phases, each with result, change outline, tests, automated vs manual checks.
5. IMPLEMENT one phase at a time (outline-implementer agent), ticking checks, pausing for manual verification.
- Docs live in `.agents/artifacts/<branch>/NN-<type>-<desc>.md` with `repos:` (id + sha) frontmatter; authors
  advise not committing them. Precedence on conflict: outline > TDD > PRD > design > research > request.
- Each phase ends by suggesting the next command; run it in a fresh session or after compaction.
- Sub-steps: `/rpi research how X connects to Y`, `/rpi make a PRD`, `/rpi what's next <dir>`, `/rpi implement <dir>`.

## When to use / not
- Use: multi-day features or unfamiliar brownfield code where a reviewed plan saves rework (Dex: ~20k-LOC feature,
  22 merged PRs in ~2 weeks, heavy planning up front).
- Not: small fixes - a direct brief with a done-check is faster (current models plan interactively).

## Pros / Cons
- Pros: human reviews short docs instead of thousands of lines; neutral research avoids confirmation bias; survives resets.
- Cons: ceremony and tokens; artifacts are local files you must curate; quality claims are practitioner-only.

## vs alternatives
- strat-research-plan-implement-fic: the underlying method (write-up); this is the maintained tool.
- strat-spec-driven-development-files / tool-bmad-method: heavier, spec-as-source-of-truth or persona frameworks.
- skill-addyosmani-agent-skills: broader SDLC set with its own spec/plan skills.

## Notes
- Same repo: `show-me`, `visual-pr` (skill-humanlayer-show-me), `improve-claude-md` (conditional `<important if>`
  blocks - untested vs Anthropic's "delete what Claude can see"), `build-iterated-agentic-loop`, `design-control-loop`.
- Read the SKILL.md before installing (strat-vet-third-party-skills).

## Sources
- https://github.com/humanlayer/skills (README + plugins/rpi/skills/rpi SKILL.md, references/workflow.md)
- https://www.youtube.com/watch?v=OU0iA4Xo3Xw (Factory / Dex Horthy, AI Engineer workshop 2026-11-10; RPI [26:19]-[30:13])
