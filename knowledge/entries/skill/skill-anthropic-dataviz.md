---
id: skill-anthropic-dataviz
type: skill
title: dataviz (Anthropic chart, data visualization and dashboard skill)
summary: "Installed official skill, read before any chart/plot/dashboard: form heuristic, validated palette, mark specs, light/dark; any library"
keywords: [chart, graph, visualization, data visualization, dashboard, plot, visualize data, kpi tiles, make a chart, bar chart, line chart, pretty charts]
tags:
  activity: [data-analysis, design]
  object: [web-ui, spreadsheet]
  technique: [verification]
status: active
alternatives: [skill-antv-chart-visualization, skill-k-dense-scientific-skills, skill-visual-explainer]
related: [strat-data-analysis-compute-verify, skill-anthropic-xlsx]
superseded_by: none
source_url: https://claude.ai
signals: {official: yes}
last_verified: 2026-12-11
---
## What
Anthropic-provided skill (`dataviz`) loaded in Claude Code / Claude desktop sessions. Read it before writing the first
line of chart code, picking colors, building KPI tiles or laying out a dashboard - in HTML/React artifacts, inline
SVG, matplotlib/plotly/d3/Recharts, PNG, or Slack. Teaches a design-system-agnostic method: chart-form heuristic,
color formula with a runnable validator, mark specs, interaction rules; default palette in `references/palette.md`
(swap for your brand). When a first-party doc connector renders live charts, it says to hand over the rows, not a PNG.
Check your session's skill listing: if it is there, nothing to install.

## When to use / not
- Use: every chart or dashboard, whatever the library; pair with strat-data-analysis-compute-verify for the numbers.
- Not: diagrams/flowcharts (skill-excalidraw-diagram), explainer pages (skill-visual-explainer).

## vs alternatives
- skill-antv-chart-visualization: third-party (watch) G2/G6 renderers; only if AntV output is required.
- skill-k-dense-scientific-skills: statistics + plotting code recipes; dataviz is the visual-design layer on top.
- skill-visual-explainer: whole HTML explainer pages, not chart craft.

## Sources
- Session skill listing (Claude desktop, 2026-12-11): description of `dataviz`.
