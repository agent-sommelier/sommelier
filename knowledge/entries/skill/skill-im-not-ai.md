---
id: skill-im-not-ai
type: skill
title: im-not-ai - Korean AI-text humanizer (humanize-korean)
summary: "Korean humanizer skill: detects/rewrites translationese, mechanical parallelism and 80+ other AI tells in Korean text; Claude/Codex/Copilot"
keywords: [humanizer, korean, cover letter, remove ai tone, translationese, korean editing, natural writing, polish sentences, korean humanizer, korean ai text, korean writing polish, korean cover letter, sounds like ai, ai detector, natural korean]
tags:
  activity: [writing, sns-management]
  object: [korean]
  technique: [plugin, prompting]
status: active
alternatives: [skill-k-skill]
related: [strat-sns-card-news-pipeline, strat-korean-translation-localization]
superseded_by: none
source_url: https://github.com/epoko77-ai/im-not-ai
install: "/plugin marketplace add epoko77-ai/im-not-ai  then  /plugin install humanize-korean@im-not-ai"
signals: {stars: 7000, license: MIT, version: v2.5.4, official: no}
last_verified: 2026-12-11
---
## What
`/humanize-korean` (or the Korean phrase for "remove the AI feel"): pre-scores the text, then routes light / standard
/ heavy rewrites; also `humanize-scan` (quick check whether a rewrite is worth it) and `humanize-redo`. The plugin
ships 9 subagents (diagnostician, finalizer...). Optional `commit-ko` (Korean commit messages) via
`./install.sh --extras`. Versions for Codex, Copilot and Gemini CLI, plus a ZIP for the Claude/ChatGPT web apps.

## When to use / not
- Use: Korean blog posts, product detail pages, SNS captions, emails that read like translated AI output.
- Not: English text (skill-humanizer); evading AI detectors.

## vs alternatives
- skill-humanizer: English Wikipedia-tell catalogue; weak on Korean.
- skill-k-skill: its `korean-humanizer` is one skill in a 150-skill Korean bundle; im-not-ai is the dedicated,
  deeper option (scan + routed rewrite). Compare both on your own text before adopting one.

## Notes
- Tip (video): give 2-3 of your own past writings as style samples first.
- Multi-agent rewrite = more tokens than a single-pass humanizer; use `humanize-scan` first on short texts.
- Only dedicated Korean humanizer found as of 2026-12-11 (k-skill bundles a lighter one); no need to search again unless the weekly job finds a new candidate.

## Sources
- https://github.com/epoko77-ai/im-not-ai (README, opened 2026-12-11)
- https://www.youtube.com/watch?v=4vMut4ZEUoY (Onkeuteuri, 2026-12-08; [06:07]-[06:38])
