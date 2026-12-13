---
id: mcp-canva
type: mcp
title: Canva AI Connector / MCP server (official)
summary: "Official Canva MCP: create, edit, autofill, export designs (card news, thumbnails, decks); any plan; brand/autofill/resize need a paid one."
keywords: [canva, card news, thumbnail, carousel, poster, instagram post, brand template, canva design, autofill design, resize design, social graphics, canva export, make a banner, presentation design, marketing graphics]
tags:
  activity: [design, sns-management]
  object: [instagram]
  technique: []
status: active
alternatives: [skill-anthropic-canvas-design, skill-instagram-agent-skill]
implements: [strat-sns-card-news-pipeline]
related: [strat-video-production-pipeline]
superseded_by: none
source_url: https://www.canva.dev/docs/connect/canva-mcp-server-setup/
install: "claude mcp add --transport http Canva https://mcp.canva.com/mcp (then /mcp to sign in); or the Canva connector in Claude settings"
signals: {official: yes}
last_verified: 2026-12-11
---
## What
Canva's official remote MCP server (`https://mcp.canva.com/mcp`, OAuth). Claude can generate designs, edit and resize
them, fill brand templates, search your designs and export (PNG/PDF). Two routes: the Canva connector in Claude's
directory (Claude paid plans) or a manual custom MCP entry (Canva's docs: no paid Claude plan needed; Claude Code via
the command above).

## When to use / not
- Use: card news/carousels and thumbnails that must match a brand kit or be edited later by non-developers in Canva.
- Not: fully code-generated, version-controlled visuals - HTML template -> PNG (strat-sns-card-news-pipeline) is free
  and reproducible.

## vs alternatives
- skill-anthropic-canvas-design: original posters/art as PNG/PDF from code, no account.
- feat-claude-app-create-surfaces: Claude Design with a design system, Instagram 4:5 variants inside claude.ai.
- skill-instagram-agent-skill (watch): HTML carousel generator inside a wider Instagram skill pack.

## Notes
- How well Claude designs through it is not evidenced here: the sources say what it can do, not how good the result is. Try one real
  design first; for someone at home in another design tool it also means changing tools.
- Which plan autofill and brand templates need is unclear: Canva's pages disagree (paid plans on the help pages, Enterprise only on
  the MCP page, as search results show them; the pages refuse programs, 2026-12-13). Let the user check their own plan first.
- Canva side (canva.dev MCP access/tools pages, 2026-12-11): connecting works on all plans; free = standard-quality export.
  Pro/Business/Enterprise only: autofill, brand templates/kits, `resize-design`. The help page lists Pro/Teams/Business/
  Nonprofit for the AI Connector (it refuses automated fetches) - re-check; team admins may need to allow the connector.
- The connector acts on your Canva account - review before it deletes or overwrites designs.

## Sources
- https://www.canva.dev/docs/connect/canva-mcp-server-setup/ (redirects to https://www.canva.com/help/mcp-agent-setup/)
