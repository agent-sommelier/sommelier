---
id: strat-anthropic-prompting-current-models
type: strategy
title: "Anthropic: prompting best practices for Claude 5.x models"
summary: "Be explicit with reasons, XML structure, effort instead of emphasis, no 'show your reasoning' text; bare end_turn in loops = report."
keywords: [prompting, write prompts, prompt guide, opus prompting, system prompt, ambitious prompt, xml tags, prompt best practices, how to prompt, caps emphasis, prompt claude, all caps, better prompts, ignores instructions, prompt not working]
tags:
  activity: [ai-engineering, writing]
  object: [claude-api, claude-code]
  technique: [prompting, effort]
status: active
alternatives: []
related: [strat-spec-prompt-priorities-done-condition, strat-deprecated-thinking-keyword-ladder, strat-claude-app-context-layers]
superseded_by: none
source_url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
signals: {official: yes}
last_verified: 2026-12-11
---
## What (actionable rules)
1. Brief like a brilliant new colleague: explicit goal, context, constraints, and WHY each instruction matters.
2. Structure with XML tags; a few well-chosen examples; wrap pasted material (`<pasted_content id=...>`).
3. Effort is the depth dial: start at the model default (Opus 5.5 medium), lower effort before adding prompt text,
   raise to xhigh/max only on measured gains. No ALL-CAPS/IMPORTANT boosters.
4. Thinking is always on for Fable/Opus 5.5: remove "write your reasoning in the response" (can trigger
   `reasoning_extraction` refusals); use thinking `display: "summarized"` / `"updates"` instead.
5. Agent loops: a text-only `end_turn` is a report, not completion - keep a checklist, auto-continue at most 2-3 times;
   add elapsed-time budget lines for multi-agent work.
6. Ask for confirmation before irreversible/shared-system actions; add anti-overengineering and
   "don't special-case to pass tests" guidance; `<investigate_before_answering>` so it reads code before claiming.
7. Dampen subagent overuse; on Opus 5 remove self-verification instructions (over-verification).
8. Drop sampling params (temperature/top_p/top_k removed in API 2026-10-21) and forced tool_choice on Fable.
9. Write exceptions, not absolutes: the model reads "never" as absolute - "ask for approval before deleting files"
   instead of "never delete files"; true never-events go in deny rules/hooks (Fable 5.2 guide).
10. "be ambitious" + the full scope ("empty and error states, save flow wired, keyboard nav") when you want more than
   the smallest thing that satisfies the request - it states scope, not effort (Claude Code best-practices page).
11. Ownership sentence (Fable 5.2 guide): "You are the owner and long-term maintainer of this codebase, and its design
   is up to you." Duplicate consolidation <10% -> ~75% of runs, but +70-80% output tokens and unrequested changes
   (tests, docs, sometimes behavior); PR summaries omit small changes. Leave it out when the user owns the code and
   wants minimal change - a "no drive-by refactors" line doesn't cancel it.
12. When Claude hands you manual steps (install X, fetch Y), reply "you do it" - it often can (practitioner tip).
- Customer-facing text (Greenkokki AI demo): a bare "reply to this 1-star review" invented a cause and promised a free
  redo; adding "address every complaint, add nothing not in the review, ask me before offering compensation" fixed
  it. Give conditions + result shape; hand screenshots/files instead of retyping.
- Divergent plans (practitioner): ask for a plan plus two more from different angles, then which is most likely
  to work and why; for business ideas/copy, review with subagent personas incl. a skeptic and a non-customer.

## When to use / not
- Writing system prompts, skill bodies, subagent briefs, scheduled-task prompts, API apps.

## vs alternatives
- strat-spec-prompt-priorities-done-condition: template for big task prompts.
- strat-deprecated-thinking-keyword-ladder: the outdated "think harder" ladder this replaces.

## Sources
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-5
- https://platform.claude.com/docs/en/about-claude/model-deprecations
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2 (Say who owns the code; Be explicit about exceptions)
- https://code.claude.com/docs/en/best-practices.md ("be ambitious")
- https://www.youtube.com/watch?v=Z2alL7ve3bg (Greenkokki AI 2026-11-14; review demo [02:31]-[05:05])
- https://www.youtube.com/watch?v=hdFfDdPXRVk (Nate Herk 2026-12-04; [02:46]-[03:13], [05:55]-[07:18], [07:49]-[08:05], panel [10:40]-[10:55])
