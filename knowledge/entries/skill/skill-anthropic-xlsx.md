---
id: skill-anthropic-xlsx
type: skill
title: xlsx (Anthropic official spreadsheet skill)
summary: "Official spreadsheet skill: build and edit .xlsx/.csv with live formulas, formatting and charts; recalculates and checks formula errors."
keywords: [excel, spreadsheet, xlsx, formulas, financial model, clean data, csv file, excel chart, pivot table, budget sheet, fix formula errors, excel report]
tags:
  activity: [document-processing, data-analysis]
  object: [spreadsheet]
  technique: [verification]
status: active
alternatives: [skill-duckdb-skills, skill-k-dense-scientific-skills]
related: [strat-data-analysis-compute-verify]
superseded_by: none
source_url: https://github.com/anthropics/skills/tree/main/skills/xlsx
install: "/plugin install document-skills@anthropic-agent-skills"
signals: {stars: 206664, last_commit: 2026-12-04, official: yes}
last_verified: 2026-12-11
---
## What
openpyxl/pandas with financial-model conventions (inputs blue, formulas not hardcoded), LibreOffice recalculation
script that reports #REF!/#DIV/0!. Available here as `anthropic-skills:xlsx`.

## When to use / not
- Use: deliverable is an Excel file; cleaning messy sheets; models with formulas.
- Not: large-data analytics (DuckDB is faster) or Google Sheets (use the google-workspace skill/connector).

## vs alternatives
- skill-duckdb-skills: SQL over CSV/Parquet/Excel at scale; prefer for analysis rather than spreadsheet output.
- skill-k-dense-scientific-skills: pandas/polars/statistics/plotting skills; prefer for EDA and charts.

## Sources
- https://github.com/anthropics/skills
