---
id: skill-anthropic-theme-brand
type: skill
title: theme-factory + brand-guidelines (Anthropic official styling skills)
summary: "Official skills: theme-factory applies 10 preset or generated color/font themes to slides/docs/pages; brand-guidelines = Anthropic brand"
keywords: [theme, brand, brand colors, brand fonts, style, brand guidelines, consistent styling, theme-factory, apply theme, color theme, color scheme, match my brand, fonts and colors, slide theme]
tags:
  activity: [design, presentation, writing]
  object: [slides, docx, web-ui]
  technique: []
status: active
alternatives: [skill-kami]
superseded_by: none
source_url: https://github.com/anthropics/skills/tree/main/skills/theme-factory
install: "/plugin install example-skills@anthropic-agent-skills"
signals: {stars: 206845, last_commit: 2026-12-04, official: yes}
last_verified: 2026-12-11
---
## What
- theme-factory: toolkit to style any artifact (slides, docs, reports, HTML landing pages) with one of 10 preset
  themes (colors + fonts) or a theme generated on the fly.
- brand-guidelines: applies Anthropic's official colors/typography; useful mainly as a template for writing your
  own brand skill (copy it, swap the values).
- Sibling official skills without own entries: web-artifacts-builder (multi-component React/Tailwind/shadcn
  claude.ai artifacts), internal-comms (status updates, newsletters).

## When to use / not
- Use: make a deck/doc set look consistent fast; base for a personal brand skill.
- Not: building a full design system - Claude Design's design-system flow (feat-claude-app-create-surfaces).

## vs alternatives
- feat-claude-app-create-surfaces: design system from a brand guide inside claude.ai.
- skill-kami: typesetting rules and templates for PDF/PPTX output.

## Sources
- https://github.com/anthropics/skills (theme-factory, brand-guidelines, web-artifacts-builder SKILL.md, 2026-12-11)
