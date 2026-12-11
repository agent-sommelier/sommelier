---
id: strat-sns-card-news-pipeline
type: strategy
title: Card news / carousel images - copy, HTML template, PNG render, critic, gated post
summary: "Write slide copy, fill 1080x1350 HTML template, render PNGs via browser screenshot (or Canva), blind-critic pass, human-approved posting."
keywords: [card news, carousel, instagram, instagram card news, slide images, make images, thumbnail, social post, carousel images, instagram carousel, 1080x1350, carousel template, card news images, instagram slides, post images]
tags:
  activity: [sns-management, design, writing]
  object: [instagram, image, korean]
  technique: [browser-automation, verification, human-gate]
status: active
alternatives: []
related: [tool-postiz, strat-video-production-pipeline, tool-playwright-cli]
superseded_by: none
source_url: https://playwright.dev/docs/screenshots
signals: {official: no}
last_verified: 2026-12-11
---
## What
1. Copy: one idea per slide (hook, 3-6 body slides, CTA) in a `slides.json`; marketing skills for hooks; Korean pass
   with skill-im-not-ai so it does not read as translationese.
2. Template: one HTML/CSS file at 1080x1350 (4:5 feed; 1080x1920 for stories), brand colors/fonts as CSS variables,
   Pretendard or Noto Sans KR loaded locally, safe margins, `word-break: keep-all` so Hangul words do not split.
3. Render: a script loops slides -> Playwright `page.setViewportSize(1080,1350)` + `page.screenshot()` (or
   `chrome --headless --screenshot --window-size=1080,1350`) -> `01.png...`. Alternative: mcp-canva brand template
   autofill, or Claude Design in claude.ai (feat-claude-app-create-surfaces).
4. Check: Claude views the PNGs (text overflow, contrast, typos) and a blind critic subagent scores hook clarity.
5. Post: tool-postiz or the Instagram Graph API only after a human approves (public action).

## When to use / not
- Use: recurring carousels/card news where layout repeats and copy changes.
- Not: one-off highly visual pieces - design directly in Canva or with skill-anthropic-canvas-design.

## Pros / Cons
- + Free, reproducible, version-controlled; batch dozens of slides; exact Korean typography control.
- - Template setup takes an hour; photo-heavy styles need image assets (tool-creative-asset-generators).

## vs alternatives
- skill-instagram-agent-skill (watch): bundled carousel command; less control, third-party.
- strat-content-repurposing-skill-chain: upstream - turns long content into the slide copy.

## Notes
- Instagram crops the grid preview to about 3:4; keep key text centered.

## Sources
- https://playwright.dev/docs/screenshots ; https://www.canva.dev/docs/connect/canva-mcp-server-setup/
- feedback/eval/round-1/coverage.md (gap analysis 2026-12-11)
