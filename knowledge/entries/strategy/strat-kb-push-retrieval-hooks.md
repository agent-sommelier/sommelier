---
id: strat-kb-push-retrieval-hooks
type: strategy
title: Push knowledge into sessions with hooks instead of relying on recall
summary: "Instructions to consult a KB are followed only most of the time; a UserPromptSubmit hook injecting top matches makes lookup deterministic."
keywords: [retrieval hook, auto inject, prompt hook, ignored instructions, enforce, session start, userpromptsubmit, inject context, ignores instructions, knowledge injection, always look up, auto lookup, forgets to check]
tags:
  activity: [ai-engineering, meta]
  object: [knowledge-base, claude-code]
  technique: [hooks, retrieval, memory]
status: active
alternatives: [strat-kb-skill-description-triggers]
superseded_by: none
source_url: https://code.claude.com/docs/en/best-practices
signals: {official: yes}
applies_when: "sessions keep forgetting to consult a knowledge base, rule file or skill"
last_verified: 2026-12-11
---
## What
CLAUDE.md, rules and model-invoked skills are non-deterministic: Claude decides whether a line applies. Hooks are
run by the harness every time. Two cheap patterns:
- **SessionStart** (`startup|resume|clear|compact`): inject a tiny core (notices, rules) via stdout or
  `additionalContext` (cap 10,000 chars per string; overflow is replaced by a file path + 2,000-char preview).
- **UserPromptSubmit**: a script matches the prompt against the KB index and, only above a score threshold,
  injects 1-3 candidate lines ("possibly relevant: id - summary"). Retrieval happens without the model choosing to.

## When to use / not
- Use: a lookup must happen before certain kinds of work; activation logs show sessions skipping it.
- Not: for mere preferences (Anthropic: if you have hooks for preferences, delete them); keep the hook set small.

## Pros / Cons
- Pros: deterministic; works across every session and project; tiny token cost when gated by score.
- Cons: hook runs on every prompt (keep it <200 ms, stdlib only); false-positive hints add noise; needs
  maintenance and a kill switch.

## vs alternatives
- strat-kb-skill-description-triggers: pull model (Claude chooses); cheaper but measured activation ~50-55%
  without hooks vs 100% with a forced-evaluation hook in one community test (Sonnet 4.5, 22 prompts).

## Notes
- Prefer `command` hooks (deterministic) over `prompt`/`agent` hooks (another model decides).
- Match KB terms as substrings of the prompt (term-in-prompt), which tolerates Korean particles attached to a noun.
- Dedupe per session (remember already-shown ids in a temp file keyed by session_id).
- CLAUDE.md imports outside the working dir are skipped in Cowork desktop sessions; a SessionStart hook is a backup.

## Sources
- https://code.claude.com/docs/en/best-practices
- https://code.claude.com/docs/en/hooks
- https://code.claude.com/docs/en/memory
- https://scottspence.com/posts/measuring-claude-code-skill-activation-with-sandboxed-evals
