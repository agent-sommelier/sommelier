---
id: strat-korean-translation-localization
type: strategy
title: Korean translation and localization with Claude (glossary + review loop)
summary: "Translate with Claude: glossary, chunk by section, back-check meaning, Korean naturalness pass, keep agreed English terms; human spot-check."
keywords: [translation, korean translation, english translation, localization, glossary, translationese, subtitle translation, translate to korean, translate to english, localize, translation glossary, translate document, translate website, awkward translation, translate my app]
tags:
  activity: [translation, writing]
  object: [korean, docx, slides]
  technique: [prompting, verification, subagent]
status: active
related: [strat-video-production-pipeline, strat-windows-korean-utf8]
alternatives: []
superseded_by: none
source_url: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview
signals: {official: no}
last_verified: 2026-12-13
---
## What
No extra tool is needed - current Claude models translate Korean<->English well; quality comes from the process.
1. Glossary: `glossary.md` table (source term | Korean | keep-English? | note). Include product names, UI labels, and
   terms the user prefers in English (e.g. "skill", "PR"). Give it to every chunk.
2. Brief: audience, register (formal vs casual polite), what not to translate (code, URLs, placeholders like `{name}`).
3. Chunk by section (headings, subtitle blocks), keep structure 1:1; for SRT keep cue ids and timecodes untouched.
4. Back-check: a second pass (or subagent) compares source vs target for omissions, numbers, negations, then a
   naturalness pass (skill-im-not-ai rules: translationese, overused passives, stiff nominal endings).
5. Human spot-check the 10% that matters (titles, legal, prices); add fixes to the glossary.

## When to use / not
- Use: docs, slides, captions, UI strings, blog/SNS localization.
- Not: certified/legal translation without a professional reviewer.

## Pros / Cons
- + Consistent terminology across files; cheap; glossary compounds over time.
- - Long single-shot translations drift; always chunk and diff.

## vs alternatives
- mcp-deepl: official DeepL MT (documents keep layout, glossaries); cheaper for bulk, weaker on tone - Claude post-edit.

## Notes
- Korean output files: embed Korean fonts (Pretendard, Noto Sans KR) in PDF/PPTX/PNG pipelines (skill-kami, pptx,
  ffmpeg subtitles) or Hangul falls back to boxes; on Windows read/write with UTF-8 (strat-windows-korean-utf8).
- UI strings: keep a key -> string file (JSON/ICU) so length checks and placeholder checks can be scripted.

- Independent case (Microsoft's Co-op Translator, documentation translated in chunks): labelled chunks that must come back
  intact, rejected and retried on missing or reordered labels; a chunk-join bug broke Markdown tables; long documents were
  sometimes shortened; meaning, terminology and readability still needed human review. That post does not mention a
  glossary, so the glossary step here rests on this entry's own reasoning (Microsoft Developer Community, 2026-10-22).

## Sources
- https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview (Anthropic; now an overview that points to
  "Prompting best practices" for techniques; opened 2026-12-13)
- https://techcommunity.microsoft.com/blog/azuredevcommunityblog/what-production-taught-us-about-reviewing-ai-translations/4566948
  (MinseokSong, Microsoft Developer Community Blog, 2026-10-22; chunked LLM translation with integrity checks, failures, human review)
- feedback/eval/round-1/coverage.md (gap 2026-12-11)
