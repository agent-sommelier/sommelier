---
id: skill-humanizer
type: skill
title: Humanizer (blader)
summary: "Rewrites text to remove signs of AI writing (Wikipedia's catalogue of tells) without changing meaning; for human readers, not detectors."
keywords: [humanize text, remove ai tone, natural writing, polish sentences, humanizer, writing, sounds like ai, remove ai writing, ai writing tells, sound more human, robotic tone, reads like chatgpt, rewrite naturally]
tags:
  activity: [writing, sns-management]
  technique: [prompting]
status: active
alternatives: [skill-im-not-ai, skill-marketingskills]
related: [skill-k-skill]
superseded_by: none
source_url: https://github.com/blader/humanizer
install: "/plugin marketplace add blader/humanizer && /plugin install humanizer@humanizer"
signals: {stars: 79141, last_commit: 2026-11-19, official: no}
last_verified: 2026-12-11
---
## What
`/humanizer` pass based on Wikipedia "Signs of AI writing": kills "not X but Y", one-line closers, faux-deep
sayings, rule-of-three, em-dash overuse, promotional tone.

## When to use / not
- Use: blog posts, SNS captions, emails, READMEs before publishing.
- Not: to evade AI detectors (README says detectors still flag most output) or academic-integrity contexts.

## vs alternatives
- skill-anthropic-doc-coauthoring: structures and drafts the doc; humanizer polishes the prose afterwards.
- skill-marketingskills (copy-editing): conversion-oriented copy edits; prefer for landing/ads copy.
- skill-im-not-ai: dedicated Korean humanizer (translationese, 80+ Korean AI tells); prefer for Korean text.

## Notes
English-focused rules; for Korean text effects are limited (forks like humanizer-ru exist for other languages).
Plugin requires Claude Code >= 2.1.142; older: `npx skills add blader/humanizer --global --agent claude-code`.
Voice matching (README "Match your voice"): paste 2-3 sentences of your own writing as a sample; the rewrite follows
its rhythm, word choice and quirks. Facts and numbers stay unchanged.

## Sources
- https://github.com/blader/humanizer
- https://www.youtube.com/watch?v=XJILzLeuAfg (Eralnam / Boston Builder, 2026-11-25; influencer; voice-sample tip [14:41]-[15:07])
