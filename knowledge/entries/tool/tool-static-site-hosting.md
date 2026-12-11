---
id: tool-static-site-hosting
type: tool
title: Publishing a static site from Claude Code (Netlify, Vercel, Cloudflare, GitHub Pages, Hostinger)
summary: "Static HTML/CSS hosts Claude deploys to by prompt: Netlify and Vercel MCP, Cloudflare wrangler, GitHub Pages, Hostinger plugin."
keywords: [deploy website, publish homepage, hosting, publish site, connect domain, static site, netlify, vercel, github pages, hostinger, put site online, make website live, share my website, free hosting, website url]
tags:
  activity: [devops, frontend]
  object: [web-ui, github]
  technique: [mcp, plugin, cli]
status: active
alternatives: []
superseded_by: none
source_url: https://docs.netlify.com/build/build-with-ai/agent-setup-guides/set-up-claude-code-for-netlify/
signals: {official: partial}
last_verified: 2026-12-11
---
## What (all official vendor routes)
- Netlify: `claude mcp add --transport http netlify https://mcp.netlify.com/mcp`, or `npx netlify@latest init`
  (sign-in, installs Netlify agent skills + MCP, links the folder). Then "deploy a draft / to production".
- Vercel: `claude mcp add --transport http vercel https://mcp.vercel.com` (OAuth via /mcp); the MCP can deploy to a
  new or existing project (changelog Jul 2026). Best fit for Next.js.
- Cloudflare: Workers static assets, `npx wrangler deploy` with an assets directory (Pages-style hosting).
- GitHub Pages: push to a repo and enable Pages (gh CLI / Actions); free, public repos, no server code.
- Hostinger (watch, sponsored in the source video): hPanel > API > one-click Claude Code plugin with a `hostinger`
  MCP; created a site on a free temporary subdomain, uploaded only the needed files, checked pages over HTTPS;
  domains still connected manually in hPanel. Paid hosting plan.

## When to use / not
- Use: a brochure/landing site built in Claude Code that should go live without learning a deploy pipeline.
- Not: apps with a backend or database (pick the platform for that first).
- Apps with server code or a database: tool-app-deploy-platforms.

## Notes
- Ask Claude to exclude working files (References/, full-size originals, `.claude/`) and list placeholders
  (fake reviews, numbers, contact details) to replace before publishing (strat-ai-ui-tells-checklist).
- Connectors added by a plugin appear only in a new session; OAuth tokens grant site/domain management - scope them.
- Publishing is a public, irreversible-ish action: keep a human confirm step (strat-human-gate-irreversible-actions).

## Sources
- https://docs.netlify.com/build/build-with-ai/agent-setup-guides/set-up-claude-code-for-netlify/
- https://vercel.com/docs/agent-resources/vercel-mcp ; https://vercel.com/changelog/vercel-mcp-can-now-deploy-code
- https://developers.cloudflare.com/workers/static-assets/
- https://www.youtube.com/watch?v=dSBMdZtIsnk (Metics Media, 2026-11-20; Hostinger [23:14]-[28:56], placeholders [10:27])
