---
id: tool-llm-observability
type: tool
title: "LLM observability: Langfuse, Arize Phoenix, Braintrust"
summary: "Trace, log and evaluate LLM/agent apps: Langfuse (OSS, self-host, Claude Agent SDK guide), Phoenix (ELv2), Braintrust (hosted)."
keywords: [observability, tracing, logging, langfuse, llm monitoring, tracking, prompt logs, phoenix, braintrust, llm tracing, trace agent, log every call, agent sdk tracing, debug llm app, monitor agent]
tags:
  activity: [ai-engineering, testing]
  object: [claude-api]
  technique: [verification]
status: active
alternatives: []
superseded_by: none
source_url: https://github.com/langfuse/langfuse
signals: {stars: 38483, official: no}
last_verified: 2026-12-11
---
## What
- Langfuse (langfuse/langfuse, ~38k stars, MIT core): traces, prompt management, evals, datasets; self-host with
  Docker Compose or cloud; documented Claude Agent SDK integration via OpenInference `ClaudeAgentSDKInstrumentor`.
- Arize Phoenix (Arize-ai/phoenix, ~12.6k stars, Elastic License 2.0): open-source, self-hosted tracing + evals.
- Braintrust: hosted evals/observability; free Starter tier; self-host is Enterprise only.

## When to use / not
- Use: a product that calls Claude in production - see each request's prompt, tools, cost and latency; turn bad traces
  into eval cases (strat-llm-app-evals).
- Not: personal Claude Code sessions (use skill-anthropic-explain-usage / tool-ccusage).

## Notes
- Traces contain user data: self-host or check the vendor's retention/residency first.

## Sources
- https://github.com/langfuse/langfuse ; https://langfuse.com/integrations/frameworks/claude-agent-sdk
- https://github.com/Arize-ai/phoenix ; https://www.braintrust.dev/pricing
