---
id: skill-antv-chart-visualization
type: skill
title: AntV chart-visualization skills (official)
summary: "Official AntV (Ant Group) skills to turn data into charts, graphs and infographics with G2, G6, GPT-Vis and Infographic."
keywords: [chart, visualization, graph, infographic, data visualization, antv, g2, g6, chart library, network graph, infographic maker, relationship graph, javascript charts]
tags:
  activity: [data-analysis, design]
  object: [diagram, web-ui]
  technique: []
status: watch
alternatives: [skill-k-dense-scientific-skills, skill-duckdb-skills, skill-visual-explainer]
superseded_by: none
source_url: https://github.com/antvis/chart-visualization-skills
install: "npx skills add antvis/chart-visualization-skills"
signals: {stars: 552, last_commit: 2026-12-04, official: yes}
last_verified: 2026-12-11
---
## What
Skills: chart-visualization, antv-g2-chart, antv-g6-graph (network graphs), antv-gpt-vis, antv-infographic,
antv-x6-editor, icon-retrieval.

## vs alternatives
- skill-k-dense-scientific-skills (matplotlib/seaborn/plotly): Python static/interactive charts; prefer in notebooks.
- skill-visual-explainer: HTML explainer pages with tables/diagrams.
- Claude apps' built-in `dataviz` skill / artifacts cover simple charts without install.
- skill-anthropic-dataviz: official chart-design skill, often already available (check the skill listing); use it first, AntV only for its specific renderers.

## Notes
`watch`: vendor-official, active, small adoption; some docs Chinese-first. Some chart skills call AntV's rendering service.

## Sources
- https://github.com/antvis/chart-visualization-skills
