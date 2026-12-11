---
id: tool-app-deploy-platforms
type: tool
title: "Deploying apps with a backend: Vercel, Cloudflare Workers, Fly.io/Render, Docker, dev containers"
summary: "Full-stack hosts for Claude: Vercel (Next.js, MCP), Cloudflare Workers + D1, Fly.io/Render via Dockerfile; dev containers for local runs."
keywords: [deploy, server deploy, backend deploy, docker, cloudflare, vercel, hosting, deploy app, backend hosting, cloudflare workers, fly.io, render.com, put online, publish website, go live]
tags:
  activity: [devops, backend]
  object: [web-ui, database, github]
  technique: [cli, mcp]
status: active
alternatives: [tool-static-site-hosting]
superseded_by: none
source_url: https://code.claude.com/docs/en/devcontainer
signals: {official: yes}
last_verified: 2026-12-11
---
## What (official vendor CLIs/MCPs Claude can drive)
- Vercel: serverless functions + Next.js; `vercel` CLI or Vercel MCP (`https://mcp.vercel.com`, can deploy); Postgres/KV via Marketplace.
- Cloudflare Workers: `npx wrangler deploy`; D1 (SQLite), KV, R2, Queues; free tier generous; Cloudflare MCP servers for docs/bindings.
- Fly.io / Render / Railway: run any Dockerfile (long-running servers, websockets, workers); `fly launch` / `fly deploy`, Render `render.yaml`.
- Supabase (mcp-supabase) as managed Postgres + auth + storage behind any of the above.
- Dev containers: Claude Code's reference `.devcontainer` runs Claude and the app in an isolated container with a
  firewall - safer for unattended runs and identical across machines (docs `devcontainer`, `sandbox-environments`).

## When to use / not
- Use: the app has server code, a database or background jobs. Pick the database first, then the host.
- Not: static sites - tool-static-site-hosting is simpler and free.

## vs alternatives
- tool-static-site-hosting: Netlify/Vercel/Cloudflare/GitHub Pages for HTML/CSS only.

## Notes
- Production deploys, DNS and paid plan changes are human-gate actions; let Claude prepare and run preview deploys.
- Put secrets in the platform's secret store, never in the repo (strat-secrets-handling).

## Sources
- https://code.claude.com/docs/en/devcontainer ; https://code.claude.com/docs/en/sandbox-environments
- https://vercel.com/docs/agent-resources/vercel-mcp ; https://developers.cloudflare.com/workers/wrangler/ ; https://fly.io/docs/launch/
