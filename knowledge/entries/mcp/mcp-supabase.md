---
id: mcp-supabase
type: mcp
title: Supabase MCP (official)
summary: "Official Supabase MCP: manage projects, run SQL, migrations, edge functions, logs, docs search; supports read_only and project scoping."
keywords: [supabase, database, postgres, backend, supabase database, supabase project, edge functions, supabase migrations, supabase sql, supabase backend, user authentication, sql migrations, free database]
tags:
  activity: [backend, coding]
  object: [database]
  technique: [plugin]
status: active
alternatives: []
related: [tool-app-deploy-platforms]
superseded_by: none
source_url: https://github.com/supabase/mcp
install: "claude mcp add --transport http supabase https://mcp.supabase.com/mcp?read_only=true"
signals: {stars: 3046, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
Hosted MCP (OAuth) for Supabase: list/create projects, execute SQL, apply migrations, generate types, read logs,
deploy edge functions, search Supabase docs. Plugin `supabase@claude-plugins-official` adds skills.

## When to use / not
- Use when your backend is Supabase and you want schema/migration work done by Claude.
- Never point a write-enabled server at production.

## Pros / Cons
- + Official, `project_ref` scoping, `read_only=true`, `features=` to trim tools.
- - Full tool set is large; SQL results can leak user data into context.

## vs alternatives
- mcp-dbhub: generic, any SQL DB (Postgres, MySQL, SQL Server...), token-conscious; prefer for non-Supabase DBs.

## Notes
- Migration method: write the change as a migration file, apply it to a branch/local DB first, review the diff and
  data impact, back up, then a human approves applying to production; keep the prod server `read_only`.

## Sources
- https://github.com/supabase/mcp
