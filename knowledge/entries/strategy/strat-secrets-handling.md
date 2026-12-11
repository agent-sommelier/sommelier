---
id: strat-secrets-handling
type: strategy
title: Keep secrets out of prompts, repos and logs (agent era)
summary: "Secrets in env/secret stores, never chat or committed files; deny-read .env, scan with gitleaks + GitHub push protection, rotate on leak."
keywords: [secrets, secret key, password, api key, key leak, environment variables, git history, token management, .env, secret scanning, gitleaks, rotate keys, pasted token, accidentally committed, hide api key]
tags:
  activity: [security, devops]
  object: [github, codebase]
  technique: [permissions, hooks, human-gate]
status: active
related: [tool-youtube-data-api, tool-app-deploy-platforms]
superseded_by: none
source_url: https://github.com/gitleaks/gitleaks
signals: {official: no}
last_verified: 2026-12-11
---
## What
1. Never paste keys into chat; Claude reads them only via env vars (`$env:NAME`, `.env` loaded by the app) or a
   secret store (1Password CLI `op run`, GitHub/cloud secret managers, Managed Agents credential vaults).
2. Block reads: `permissions.deny` for `Read(./.env)`, `Read(./.env.*)`, `Read(~/.ssh/**)`, secret folders (deny rules
   hold in every permission mode; see the pending safety-layers proposal on strat-permission-allowlist-sandbox-yolo).
3. `.gitignore` `.env*`, token/credential JSON (OAuth client secrets, `token.json`); commit a `.env.example` only.
4. Scan: gitleaks (31.7k stars, MIT) as pre-commit hook or CI (`gitleaks git -v`, `gitleaks dir .`); GitHub secret
   scanning + push protection on the repo (GitHub MCP exposes a secret-scanning tool for ad-hoc checks).
5. MCP configs: prefer OAuth or header/env keys over keys in URLs; user-scope configs stay out of the repo.
6. On a leak: revoke/rotate first, then clean history (deleting the commit does not un-leak it).

## When to use / not
- Use: any project with API keys, OAuth clients, deploy tokens; before enabling auto/bypass modes.

## Pros / Cons
- + Cheap, layered; most leaks are caught at commit time. - Scanners miss custom formats; add custom gitleaks rules.

## Sources
- https://github.com/gitleaks/gitleaks ; https://docs.github.com/en/code-security/secret-scanning
- https://code.claude.com/docs/en/permissions (deny rules) ; https://code.claude.com/docs/en/github-actions (secrets guidance)
