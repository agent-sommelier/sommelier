---
id: strat-anthropic-agent-and-tool-design
type: strategy
title: "Anthropic: building agents, multi-agent orchestration and tool design"
summary: "Simplest pattern that works; orchestrator-workers w/ full briefs, parallel calls; few high-signal namespaced tools; evals from real failures"
keywords: [agent architecture, multi-agent, tool design, orchestration, evals, building agents, orchestrator workers, tool descriptions, mcp tool design, multi-agent orchestration, build an agent, agent best practices, agent patterns, tool naming]
tags:
  activity: [ai-engineering, architecture]
  object: [claude-api, claude-code]
  technique: [subagent, mcp, verification]
status: active
alternatives: []
related: [strat-cli-skills-vs-mcp-choice, strat-harness-subtraction-per-model, strat-one-agent-many-skills, strat-orchestrator-workstream-delegation]
superseded_by: none
source_url: https://www.anthropic.com/engineering/building-effective-agents
signals: {official: yes}
last_verified: 2026-12-11
---
## What (actionable rules)
1. Use the simplest solution; agents only when steps can't be predicted. Patterns: chaining, routing,
   parallelization, orchestrator-workers, evaluator-optimizer. Call the API directly before adopting frameworks.
2. Multi-agent: give each worker an objective, output format, tool guidance and boundaries; scale agent count to
   query complexity; run workers and their tools in parallel; lead plans in thinking; checkpoint and resume.
   Research scaling (multi-agent research post): simple fact-finding = 1 agent, 3-10 tool calls; comparisons = 2-4
   subagents, 10-15 calls each; complex research = >10 subagents with divided responsibilities. Cost: agents ~4x
   chat tokens, multi-agent ~15x; token use alone explained ~80% of BrowseComp variance. Tiers for this ontology:
   skill-anthropic-deep-research (Notes).
3. Tools: prototype as a local MCP server in Claude Code; few high-impact tools, merge chained operations;
   namespace by service/resource; return high-signal output (concise/detailed modes, pagination, truncation);
   unambiguous params (`user_id`); errors that say what to do next. Let Claude refine tools from eval transcripts.
   Third-party evidence (Schmid, Google DeepMind, Nov 2026, Gemini models, 350+ tasks): a bash + image-viewer
   harness matched 7-8 structured file tools on score at up to 2.3x lower $/task; bash alone lost on images
   (binary into context). Next step: one code-execution tool with typed MCP output schemas, secrets kept in a
   host-side proxy (Claude Code: feat-code-mode). For Agent SDK builds start with bash + files + image view.
4. Evals: start with 20-50 tasks from real failures; grade outcomes not paths; read transcripts; a 0% pass rate
   usually means a broken task; clean environment per trial.
5. Parallel teams (C compiler case): make the verifier/CI nearly perfect - Claude optimizes whatever the tests measure;
   short grep-able test output, details in log files; independent pieces with a known-good oracle.

## When to use / not
- Designing MCP servers, subagent/workflow orchestration, Agent SDK apps, eval suites.

## vs alternatives
- strat-cli-skills-vs-mcp-choice: when to expose a tool as CLI+skill vs MCP.
- strat-agent-teams-adversarial-review: Claude Code agent-team application.

## Sources
- https://www.anthropic.com/engineering/building-effective-agents
- https://www.anthropic.com/engineering/multi-agent-research-system
- https://www.anthropic.com/engineering/writing-tools-for-agents
- https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents
- https://www.anthropic.com/engineering/building-c-compiler
- https://youtu.be/AnUH-wLTizU (AI Engineer, Philipp Schmid talk 2026-11-11; [07:15], [13:58])
