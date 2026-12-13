---
id: skill-k-dense-scientific-skills
type: skill
title: Scientific Agent Skills (K-Dense AI)
summary: "177 science and data skills: EDA, statistics, pandas/polars, matplotlib/seaborn/plotly, scikit-learn, bio/chem databases, literature review."
keywords: [data analysis, scientific research, statistics, visualization, machine learning, bioinformatics, scientific analysis, scikit-learn, pandas, matplotlib, eda, chemistry database, lab data analysis, protein data, scientific plots]
tags:
  activity: [research, data-analysis, ai-engineering]
  object: [spreadsheet]
  technique: []
status: watch
alternatives: []
related: [strat-data-analysis-compute-verify]
superseded_by: none
source_url: https://github.com/K-Dense-AI/scientific-agent-skills
install: "npx skills add K-Dense-AI/scientific-agent-skills"
signals: {stars: 60174, last_commit: 2026-12-07, official: no}
last_verified: 2026-12-13
---
## What
Formerly claude-scientific-skills. Includes general data skills (exploratory-data-analysis, statistical-analysis,
statsmodels, polars, dask, matplotlib, seaborn, scientific-visualization, scikit-learn, shap, networkx,
timesfm-forecasting, markitdown) plus 100+ domain skills (scanpy, rdkit, biopython, qiskit, pymatgen...).

## When to use / not
- Use: Python data analysis and charts, ML experiments, scientific workflows. Install only the skills you need.
- Not: installing all 177 (description bloat in every session's context).

## vs alternatives
- skill-duckdb-skills: SQL over files/DBs; prefer for fast querying of large CSV/Parquet.
- skill-anthropic-xlsx: deliverable is a spreadsheet.

## Notes
Repo ships scan_skills.py (Cisco skill-scanner) for its own security checks; some skills call paid external APIs.
`watch`: no independent source found (December 2026). The maintainers' own paper (arXiv 2609.00065) states it
reports no task-level evaluation; their own blog study found a gain on one skill only, and the README now says 177 skills.

## Sources
- https://github.com/K-Dense-AI/scientific-agent-skills (README v2.72.0, opened 2026-12-13)
- https://huggingface.co/papers/2609.00065 (maintainers' resource paper; own corpus-level numbers, no task evaluation)
