---
id: feat-memory-claude-md
type: feature
title: "CLAUDE.md, .claude/rules and auto memory"
summary: "Instructions loaded every session (CLAUDE.md, path-scoped .claude/rules) + Claude-written auto memory; AGENTS.md only as fallback."
keywords: [claude.md, memory, instruction file, rules, auto memory, project instructions, agents.md, global settings, remember this, always remember, rules file, coding conventions, every session, forgets my rules, standing instructions]
tags:
  activity: [meta]
  object: [claude-code, codebase]
  technique: [memory, context-management]
status: active
alternatives: [feat-skills]
related: [strat-claude-app-context-layers, strat-code-wins-over-stale-instructions, strat-codebase-onboarding]
implements: [strat-lean-claude-md-agents-import]
superseded_by: none
source_url: https://code.claude.com/docs/en/memory.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- CLAUDE.md levels: managed/org, user `~/.claude/CLAUDE.md`, project `./CLAUDE.md` or `./.claude/CLAUDE.md`,
  personal `./CLAUDE.local.md` (gitignore). Parent dirs load at launch; subdir files load on demand. All concatenated.
- `AGENTS.md`: read only when no CLAUDE.md/.claude/CLAUDE.md/CLAUDE.local.md exists in cwd or above (default
  `claude-md-or-agents-md`; v2.1.277+). To use both, `@AGENTS.md` from CLAUDE.md or set Project instructions to
  `claude-md-and-agents-md`. Loader = built-in plugin `cc-plugin-agents-md@builtin` (`agents-md@builtin` before
  v2.1.285). Imports: `@path/to/file`.
- `.claude/rules/*.md` (and `~/.claude/rules/`): one topic per file; frontmatter `paths:` globs scope a rule to files.
- Auto memory: Claude writes learnings per repo (shared across worktrees); first 200 lines / 25 KB of `MEMORY.md` load.
  On by default; `/memory` shows/deletes entries and toggles it, writing `autoMemoryEnabled` to user settings.
  `--bare`, safe mode and `CLAUDE_CODE_DISABLE_AUTO_MEMORY` (wins either way for one session) override the key.
  Keep each fact (a price, a rule) in exactly one file - a stale duplicate gets used confidently.
- Commands: `/init` (generate/improve CLAUDE.md), `/memory` (edit), `/doctor` (proposes trimming derivable content),
  `/doctor prompt-audit` (old-model prompting patterns; feat-doctor-prompt-audit), `/context`.

## When to use / not
- Put in: exact build/test/lint commands, non-obvious gotchas, team decisions, things you corrected twice.
- Leave out: architecture tours, what Claude can read from code, rules needing enforcement (use hooks), long procedures (skills).

## Notes
- Breaking (2.1.347): with `CLAUDE_CONFIG_DIR` set, `~/.claude` instructions stop loading.
- `MEMORY.md` is no longer presented as instructions Claude must follow exactly (2.1.348): put strict rules in `CLAUDE.md`.
- Target < 200 lines per file; contradictions make Claude pick arbitrarily. Path-scoped rules save context.
- Root CLAUDE.md, unscoped rules and auto memory survive compaction.
- Anthropic (Nov 2026): tell Claude what memory is for, not rigid write rules; store only what can't be recovered
  from the environment; consolidate periodically (cf. feat-managed-agents-dreams).
- With Opus 5.5, ALL-CAPS/IMPORTANT and stack/"where to look" lines are unnecessary and can make results worse.
- The auto-mode classifier also reads CLAUDE.md loaded at launch (not on-demand subdir files or path rules): put
  boundaries like "never force push" in the root CLAUDE.md, or better a deny/ask rule.
- Size limits (docs "My CLAUDE.md is too large"): startup and `/status` warn when a file passes the recommended
  length or all instruction files together pass a combined limit (each CLAUDE.md, rules file and @import counts);
  files over 4 MiB are skipped; oversized subdirectory CLAUDE.md / path-scoped rules are truncated (Claude gets the
  start plus a note to Read the rest). `@imports` organise but don't reduce context.
- Editing CLAUDE.md mid-session keeps the prompt cache; changes load on /clear, /compact or restart.
- Korean teaching framing (Kyle School): CLAUDE.md = "work rules" read at every clock-in, skill = "work manual"
  opened per task, prompt = what you say; global `~/.claude/CLAUDE.md` loads before the project file. Loop: if you say
  the same thing twice, say "add this to CLAUDE.md", then verify in a new conversation (edits load on /clear, /compact
  or restart).

## vs alternatives
- feat-skills: on-demand procedures. feat-hooks: deterministic enforcement.

## Sources
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md (2.1.347, 2.1.348)
- https://code.claude.com/docs/en/memory.md
- https://code.claude.com/docs/en/best-practices.md
- https://www.anthropic.com/engineering/components-of-agent-memory
- https://code.claude.com/docs/en/auto-mode-config.md
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, AIE 2026-11-12; [03:19]-[04:08])
- https://code.claude.com/docs/en/prompt-caching.md (Editing CLAUDE.md mid-session)
- https://www.youtube.com/watch?v=jz9mcLTkeUc (Parker Prompts, 2026-11-17; docs on screen [03:09]-[03:16])
- https://code.claude.com/docs/en/settings-reference.md (autoMemoryEnabled)
- https://www.youtube.com/watch?v=Jz4QT0vH-MU (Eric Tech 2026-11-22; /memory toggle, one fact one place [04:44]-[05:50])
- https://www.youtube.com/watch?v=Pe0JfLJMvik (Kyle School, 2026-11-18, Korean non-developer lesson 3; [05:04]-[13:27])
