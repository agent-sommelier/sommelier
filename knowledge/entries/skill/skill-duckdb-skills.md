---
id: skill-duckdb-skills
type: skill
title: DuckDB skills (official)
summary: "Official DuckDB skills: query and read CSV/JSON/Parquet/Excel files, attach databases, convert formats, S3 explore, spatial SQL."
keywords: [data analysis, sql, csv analysis, duckdb, parquet, query data, query csv, sql on csv, query excel, json to sql, convert csv, large csv, join csv files, s3 files, geospatial query]
tags:
  activity: [data-analysis]
  object: [spreadsheet, database]
  technique: []
status: active
alternatives: [skill-k-dense-scientific-skills]
related: [strat-data-analysis-compute-verify]
superseded_by: none
source_url: https://github.com/duckdb/duckdb-skills
install: "/plugin marketplace add duckdb/duckdb-skills && /plugin install duckdb-skills@duckdb-skills"
signals: {stars: 630, last_commit: 2026-11-17, official: yes}
last_verified: 2026-12-11
---
## What
Skills: install-duckdb, read-file, query, attach-db (schema exploration), convert-file, s3-explore, spatial,
duckdb-docs, read-memories (query past Claude Code session logs).

## When to use / not
- Use: analysing local data files of any size with SQL; fast aggregation before charting.
- Not: producing formatted Excel deliverables (xlsx skill) or statistical modelling (K-Dense skills).

## vs alternatives
- skill-k-dense-scientific-skills: pandas/polars/statistics/plotting; prefer for EDA + charts in Python.
- skill-antv-chart-visualization: chart rendering; pair after querying.

## Notes
Low stars but vendor-official and the most credible general-purpose data skill found. Needs the DuckDB CLI.

## Sources
- https://github.com/duckdb/duckdb-skills ; https://github.com/VoltAgent/awesome-agent-skills
