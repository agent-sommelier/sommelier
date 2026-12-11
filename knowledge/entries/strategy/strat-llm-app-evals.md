---
id: strat-llm-app-evals
type: strategy
title: Evals for an LLM app (golden set, code + model graders, regression on change)
summary: "Define success, build a golden set from real inputs, grade with code first and LLM rubrics second, rerun on every prompt/model change."
keywords: [evals, evaluation, llm evaluation, prompt testing, regression test, quality measurement, test set, golden set, prompt regression, eval set, llm judge, grade outputs, test my prompts, compare prompts, prompt got worse]
tags:
  activity: [ai-engineering, testing]
  object: [claude-api]
  technique: [verification, prompting]
status: active
related: [strat-product-rag-retrieval, tool-llm-observability]
superseded_by: none
source_url: https://platform.claude.com/docs/en/test-and-evaluate/develop-tests
signals: {official: yes}
last_verified: 2026-12-11
---
## What
1. Success criteria: specific, measurable (accuracy on X, format valid, refusal rate, latency, cost per task).
2. Golden set: 30-200 real or realistic inputs incl. edge cases and adversarial ones; expected output or rubric each.
   Version it in the repo.
3. Graders, cheapest first: exact/regex/JSON-schema/code checks -> LLM rubric graders (clear PASS/FAIL criteria, a
   different or stronger model, short text to judge) -> human review on a sample to calibrate the judge.
4. Run several samples per case (outputs vary); track mean score and cost/latency per task.
5. Regression gate: rerun on every prompt, tool, retrieval or model change; block on drops. New model release ->
   rerun and try removing harness parts (strat-harness-subtraction-per-model).

## When to use / not
- Use: anything shipped to users or run unattended (classifiers, extractors, RAG answers, agents).
- Not: one-off personal prompts.

## Pros / Cons
- + Turns "seems better" into numbers; makes model upgrades and cost cuts safe.
- - Upfront work; LLM judges drift - pin the judge model and keep code graders where possible.

## Notes
- For Claude Code plugins/skills specifically, `claude plugin eval` (feat-plugin-eval) implements this with a no-plugin baseline.
- Observability tools (Langfuse, Braintrust, Phoenix) store traces and run evals at scale: tool-llm-observability.

## Sources
- https://platform.claude.com/docs/en/test-and-evaluate/develop-tests
- https://code.claude.com/docs/en/plugin-evals
