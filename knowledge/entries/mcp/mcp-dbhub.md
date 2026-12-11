---
id: mcp-dbhub
type: mcp
title: DBHub (Bytebase) - universal SQL database MCP
summary: "Token-conscious MCP for Postgres, MySQL, SQL Server, MariaDB, SQLite with read-only mode, row limits and query timeouts."
keywords: [database, sql, postgres, mysql, query database, dbhub, sql database, sql server, sqlite, read-only database, connect to database, ask my database, safe db queries, mariadb]
tags:
  activity: [backend, data-analysis]
  object: [database]
  technique: []
status: active
alternatives: [mcp-supabase]
superseded_by: none
source_url: https://github.com/bytebase/dbhub
install: "claude mcp add dbhub -- npx @bytebase/dbhub --dsn <DSN> --readonly"
signals: {stars: 4116, last_commit: 2026-12-10, official: no}
last_verified: 2026-12-11
---
## What
Bytebase's open-source DB gateway: schema exploration, SQL execution, multiple DSNs, few tools by design.

## When to use / not
- Use for schema questions, read-only analytics, debugging data issues across SQL engines.
- Not a migration manager; for Supabase-specific ops use the Supabase MCP.

## Pros / Cons
- + Small tool surface (low context cost), multi-engine, guardrails.
- - README warns read-only mode is a guardrail, not a permission boundary - use a least-privilege DB user.

## vs alternatives
- mcp-supabase: vendor-managed, project-level ops; prefer on Supabase.
- Google MCP Toolbox for Databases (googleapis/mcp-toolbox, 17k stars): config-defined tools for cloud DBs; prefer on GCP.

## Sources
- https://github.com/bytebase/dbhub
