---
id: strat-data-analysis-compute-verify
type: strategy
title: Data analysis with Claude - compute every number in code, then verify
summary: "Load data in code, print shape/nulls, compute every figure by query, show it next to the claim, sanity-check totals, chart via dataviz."
keywords: [data analysis, excel analysis, statistics, verify numbers, jupyter, dashboard, analyze csv, sales numbers, jupyter notebook, spreadsheet analysis, wrong numbers, made up numbers, check totals, hallucinated numbers, check calculations]
tags:
  activity: [data-analysis]
  object: [spreadsheet, database]
  technique: [verification, cli]
status: active
related: [strat-ground-in-real-data, strat-windows-korean-utf8, strat-instagram-own-insights]
superseded_by: none
source_url: https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
signals: {official: no}
last_verified: 2026-12-11
---
## What
Failure modes to block: invented numbers, mental arithmetic, silently dropped rows, wrong encoding/types.
1. Load with DuckDB (skill-duckdb-skills) or pandas; print row count, columns/dtypes, nulls, date range, duplicates.
   Korean CSVs: check encoding first (strat-windows-korean-utf8).
2. Every number in the answer comes from code run in this session - no mental math, no "about".
3. Keep the query/cell next to each claim (or a `analysis.sql` / notebook) so it can be rerun.
4. Sanity checks: segment totals add to the grand total, row counts before/after joins and filters, spot-check 3 raw
   rows against the source.
5. Charts with skill-anthropic-dataviz; deliver as artifact/dashboard (feat-claude-app-create-surfaces) or .xlsx with
   live formulas (skill-anthropic-xlsx).
Notebook option: Claude Code edits `.ipynb` cells with its NotebookEdit tool and reads outputs; run with
`jupyter lab` / VS Code; or export a clean `.py` for reruns.

## When to use / not
- Use: any analysis whose numbers someone will act on.
- Not: quick conceptual questions with no data file.

## Pros / Cons
- + Reproducible, auditable numbers; catches join and encoding bugs early.
- - Slower than "just eyeball the sheet" for tiny tables.

## Sources
- https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations
- https://code.claude.com/docs/en/tools-reference (NotebookEdit)
