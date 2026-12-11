---
id: strat-code-wins-over-stale-instructions
type: strategy
title: "'The code wins' precedence line for stale CLAUDE.md / AGENTS.md"
summary: "User CLAUDE.md line: if instructions and existing code disagree, code wins and flag the conflict; paper: agents obeyed stale rules."
keywords: [stale instructions, conflicting instructions, code wins, claude.md conflict, rule precedence, claude.md, outdated claude.md, conflicting rules, stale agents.md, docs disagree, trust the code, code disagree, outdated rules, old instructions, follows old rules]
tags:
  activity: [coding, meta]
  object: [claude-code, codebase]
  technique: [memory, prompting]
status: watch
alternatives: [strat-lean-claude-md-agents-import, strat-karpathy-coding-guidelines]
superseded_by: none
source_url: https://arxiv.org/abs/2610.30571
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Instruction files rot: they keep asking for a convention the code no longer uses. Add one precedence sentence to
the user-level file (`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`), e.g. "When the instructions and the existing
code disagree, the code wins - and tell me about the discrepancy so the instruction gets fixed."
- Evidence (arXiv 2610.30571, Xu & Wu, submitted 2026-10-22, not yet peer reviewed): 40 synthetic Python projects
  whose instruction file asked for a convention the code didn't use (print vs logging), Claude Code + Codex CLI,
  320 runs. Without the sentence 90.1% of choices followed the stale file; Claude Code noticed the conflict in
  79/80 runs and still followed it; Codex rewrote existing code to match the file in 20/80 runs (tests then failed
  in 17). With the sentence, choices following the code rose from 4.2% to 91.4% and test pass rate to 100%.

## When to use / not
- Use: repos where the code is the trusted source and instruction files are maintained loosely.
- Not (or scope it): repos mid-migration, where CLAUDE.md deliberately records the NEW convention and the old code
  is what you are moving away from - the sentence would make agents copy the legacy pattern. There, state the
  migration explicitly ("new code uses X; old Y is being removed") or enforce it with a lint rule.

## Pros / Cons
- Pros: one line; aligns with Anthropic's "CLAUDE.md = only what Claude can't see in the code".
- Cons: inverts the usual instruction > tool-output precedence; single small synthetic study, two agents, Python only.

## vs alternatives
- feat-doctor-prompt-audit / strat-lean-claude-md-agents-import: fix the root cause by keeping instruction files
  short and current; this line is a safety net for the drift that remains.

## Sources
- https://arxiv.org/abs/2610.30571 ("Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix")
- https://www.youtube.com/watch?v=hdFfDdPXRVk (Nate Herk 2026-12-04; [03:17]-[03:44])
