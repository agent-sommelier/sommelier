---
id: mcp-deepl
type: mcp
title: DeepL MCP server (official)
summary: "Official DeepL MCP: translate text/docs, rephrase, glossaries, formality; local npx needs an API key, remote server uses DeepL sign-in."
keywords: [deepl, translation, machine translation, glossary, document translation, translation api, translator, formality, rephrase text, deepl api, consistent terminology, translate a manual, translate text, translate to english, accurate translation]
tags:
  activity: [translation]
  object: [korean, docx]
  technique: []
status: active
alternatives: [strat-korean-translation-localization]
superseded_by: none
source_url: https://github.com/DeepL/deepl-mcp-server
install: "claude mcp add deepl --env DEEPL_API_KEY=<key> -- npx -y deepl-mcp-server"
signals: {stars: 122, last_commit: 2026-11-30, official: yes}
last_verified: 2026-12-11
---
## What
DeepL's own MCP server (repo DeepL/deepl-mcp-server, MIT). Tools: `translate-text`, `translate-document`,
`rephrase-text`, source/target languages, writing styles/tones, glossaries (list/info/entries), style rules, custom
instructions. DeepL also offers a remote MCP server (sign in with a DeepL account, no install) - README recommends it.

## When to use / not
- Use: bulk or document translation (DOCX/PPTX/PDF keep layout), glossary-locked terminology, consistent MT output.
- Not: nuanced Korean copy or tone work - translate with Claude (strat-korean-translation-localization) or post-edit.

## vs alternatives
- strat-korean-translation-localization: Claude translates with glossary + naturalness pass; better tone, more tokens.

## Notes
- Exits if `DEEPL_API_KEY` is unset; keep the key in env (strat-secrets-handling). API pricing/free tier changed in
  2026 - check developers.deepl.com before relying on a free quota.

## Sources
- https://github.com/DeepL/deepl-mcp-server (README, checked 2026-12-11)
