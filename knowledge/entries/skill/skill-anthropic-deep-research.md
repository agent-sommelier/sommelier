---
id: skill-anthropic-deep-research
type: skill
title: deep-research (Anthropic multi-source research skill)
summary: "Installed official skill: coordinates research subagents across many sources, synthesizes a narrative cited report; needs the Agent tool"
keywords: [deep research, research, investigation, market research, comparison research, research cost, sources, in-depth research, research report, compare alternatives, multi-source, cited research, narrative report, thorough research, research a topic]
tags:
  activity: [research, writing]
  object: [web-data, claude-code]
  technique: [subagent]
status: active
alternatives: [skill-last30days]
related: [strat-task-start-playbook]
superseded_by: none
source_url: https://claude.ai
signals: {official: yes}
last_verified: 2026-12-11
---
## What
`anthropic-skills:deep-research`: for prompts that need research across multiple sources (compare options, trends,
markets, literature) AND a synthesized narrative report. It fans out research subagents, so it needs the Agent/Task
tool; without one, research directly. Uses whatever search tools the session has (built-in WebSearch/WebFetch, MCPs,
connected knowledge bases).
Check your session's skill listing: if it is there, it works in Claude Code and Cowork.

## When to use / not
- Use: multi-source desk research inside Claude Code/Cowork when you want the report as a file or follow-up work.
- Not: a single fact lookup (one WebSearch), or scripted, repeatable fan-out over hundreds of items (feat-dynamic-workflows).

## vs alternatives
- feat-claude-app-research: same job in the claude.ai chat UI, no setup; prefer when not in a repo/session.
- skill-academic-research-skills: peer-review style academic pipeline with citation checks.
- skill-last30days: recency-scored social/web sweep for "what happened lately".

## Notes
- Subagents multiply token use; cap breadth in the prompt. Verify key numbers at the cited source.
- Research cost tiers (Anthropic multi-agent research post; pricing doc; checked 2026-12-11):
  | Tier | Shape | Rough cost |
  |---|---|---|
  | Quick fact check | 1 agent, 3-10 tool calls (a few WebSearch + official-doc WebFetch) | tens of k tokens, 1-3 min |
  | Comparison | 2-4 subagents x 10-15 calls each | agents ~4x chat tokens |
  | Deep research (this skill, `/deep-research`) | >10 subagents, cross-checks | multi-agent ~15x chat tokens |
  Token use alone explained ~80% of BrowseComp performance variance, so depth is bought with tokens. API web search
  is $10 per 1,000 searches plus result tokens; web fetch has no surcharge (page ~2.5k, docs ~25k, PDF ~125k tokens).
  Whether quick checks may run without asking is undecided -> proposals/2026-12-11-gap-research-tiers.md.

## Sources
- Session skill listing (Claude desktop, 2026-12-11): description of `anthropic-skills:deep-research`.
- https://www.anthropic.com/engineering/multi-agent-research-system (4x/15x tokens, scaling rules, 80% variance)
- https://platform.claude.com/docs/en/about-claude/pricing (web search / web fetch pricing)
