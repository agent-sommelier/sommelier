# Ontology Schema (v1)

Goal: any Claude session can find the 3–5 entries relevant to its task **without reading the whole repo**.
Read cost ladder: `CORE.md` (always loaded, tiny) → `INDEX.md` (grep only) → `entries/**` (only matched files).

## Two layers: common knowledge and the personal overlay (design-v2 B2)

- Common: knowledge entries (`entries/<type>/<id>.md`), `taxonomy.yaml`, `sources.md`, base evals
  (`evals/queries.txt`, `evals/heldout.txt`, `evals/thresholds.json`, coverage cells), the engine, skill and docs,
  video notes. No personal fields and no machine-state prose ("this PC", "installed here": `check` warns).
  `onto.py export-common <dest>` writes exactly this layer and fails on its leak scan (owner names, emails, local user
  paths, session ids, personal ids and text).
- Personal (`personal/`, merged at load time; never exported):
  - `choices.yaml`: `adoption:` (`<id>: adopted|trial|rejected`; absent = none) and `pins:` (`<id>: {install,
    source_url, at}` written by `onto.py adopt`; `check` prints `PIN CHANGED` when the common entry changes them).
  - `rules/rule-*.md`, `decisions/dec-*.md`, `entries/<type>/<id>.md` (personal research; same schema; shadows a
    common entry with the same id), `taxonomy.yaml` (extra aliases/ko words, merged), `evals/queries.txt` (personal
    queries, e.g. for decisions) and `evals/coverage.yaml` (domain weights).
  - Per PC and synced by the SessionStart sync: `inventory/<host>.md`, `usage/<host>.jsonl`, `lookup-log.md`,
    `prefs.json` (choice mode).
- Env `ONTOLOGY_NO_PERSONAL=1` loads the common layer only (export, tests).

## Entry = one file

Path: `entries/<type>/<id>.md` (rules and decisions: `personal/rules/`, `personal/decisions/`). One concept per file. Body ≤ ~60 lines. English (Korean only in `keywords_ko`).

### Types and id prefixes

| type | prefix | what |
|---|---|---|
| skill | `skill-` | an Agent Skill (SKILL.md package) |
| plugin | `plugin-` | a Claude Code plugin / marketplace bundle |
| mcp | `mcp-` | an MCP server / connector |
| strategy | `strat-` | a way of working with Claude (prompting, workflow, orchestration, context mgmt) |
| feature | `feat-` | a built-in Claude Code / Claude app feature (hooks, subagents, scheduled tasks…) |
| model | `model-` | a Claude model (ids, strengths, status) |
| tool | `tool-` | an external CLI/app/service used together with Claude |
| rule | `rule-` | a user-approved guideline every session follows (personal layer) |
| decision | `dec-` | a user choice for a situation ("for X use Y") (personal layer) |
| source | `src-` | a place worth re-checking (leaderboard, changelog, channel) |

### Frontmatter — restricted YAML (parsed by `scripts/onto_lib.py`, no PyYAML)

Allowed value forms only: `key: scalar`, `key: [a, b, c]`, `key: {k: v, k2: v2}`, and the one nested block `tags:` with
two-space-indented `facet: [..]` lines. No multi-line strings and no YAML block lists (`key:` followed by `  - a`
lines; `check` reports them). Keys are lower-case ASCII (`^[a-z_]+$`) and each appears once (`check` reports
look-alike letters and repeated keys). Quote a scalar only if it contains `:` or `#` or `,`. No zero-width or bidi
control characters anywhere in the file (`check` reports them).

```yaml
---
id: skill-example
type: skill
title: Example Skill
summary: One line, <=140 chars, what it does and why it matters.
keywords_ko: [디자인, 랜딩페이지]
tags:
  activity: [design, frontend]
  object: [web-ui]
  technique: [skill]
status: active
alternatives: [skill-other]
superseded_by: none
source_url: https://github.com/owner/repo
install: "/plugin install x@y"
signals: {stars: 12000, last_commit: 2026-11-30, official: no}
last_verified: 2026-12-11
---
```

Field rules
- `status`: `active` (usable, current) · `watch` (emerging/unproven — tracked, not recommended by default) · `superseded` (a better replacement exists; user notified) · `deprecated` (should not be used: removed, retired model, broken).
- `adoption` is not stored in entries (`check` reports it): it lives in `personal/choices.yaml`, written by
  `onto.py adopt <id> <adopted|trial|rejected|none>` only on the user's word, and is merged into the loaded entry
  (`find`, INDEX and the hint show it as before). **Never** changed by the weekly job.
- `signals` are trust hints, **not** decision criteria. Stars/rank drop alone never changes `status`.
- `alternatives`: ids of entries that solve the same need - true substitutes only (used to build comparisons).
  Store a link on ONE side only (the loader derives the reverse; `check -v` warns when both sides store it). "See
  also" and packaging relations go in the optional fields below.
- `always: yes` only in `personal/rules/rule-*.md` files that must be in every session (`onto.py index` compiles
  them into CORE.md). Keep these few; `check` reports `always` anywhere else.
- `keywords_ko`: 3–8 Korean words a user would actually type. Include standalone words (`컨텍스트`, `토큰`) as well as
  compounds (`컨텍스트관리`) — queries are space-separated, so compounds alone are hard to hit. Avoid bare generic words
  that fit many unrelated requests (`정리`, `인사이트`, `프로젝트`, `분석`, `자동화`, `스킬`, `훅`, `디자인`, `에이전트`,
  `이슈`: `check -v` warns); use a compound instead (`인스타인사이트`, `노트정리`). Exception: the one canonical entry
  per word (`GENERIC_OWNER` in `scripts/onto_lib.py`, e.g. `훅` → feat-hooks, `스킬` → feat-skills, `디자인` →
  skill-impeccable) keeps the bare word without a warning; changing an owner is a script change (local session).
- `title` / `summary`: never contain `DECISION` or `ONTOLOGY` (except `dec-*` entries; `check` reports it): `find` and
  the hint print those words only as their own markers.
- `last_verified`: the date the entry's source was last re-checked; never later than tomorrow (`check` reports it).
  The weekly job re-verifies the 15 entries `onto.py stale --n 15` lists (adopted/trial first, then the oldest
  date; on the same date vendor entries before strategies and sources).
- `install`: exact command if any, else omit.
- Optional: `models: [...]` for model entries (`api_id`), `applies_when:` one-line trigger for rules/decisions.

Decision entries (`dec-*`, written only by the user's session)
- Required besides the common fields: `applies_when:` (the situation, one line) and `chosen: <id>` (exactly one
  existing id). Optional `considered: [ids]`: the other options the user compared (not the chosen one). `check`
  enforces both; the two fields exist only on `dec-*` entries.
- A decision is the user's recorded preference, not a lock. `find` and the hint print it as
  `DECISION dec-… | choice <id>: fresh` or `... stale: <reason>`; stale = the chosen entry is deprecated, superseded,
  rejected, archived upstream (`signals.archived: yes`) or removed, or the decision itself is deprecated/superseded.
  With the personal choice mode (`onto.py mode`, `personal/prefs.json`, default ask) sessions either
  recommend it and ask (ask) or apply it while fresh (auto); stale choices and installs/settings changes are asked.
- A one-off different pick never edits the decision; it is logged in `personal/lookup-log.md` with the note
  `override <dec-id> -> <id>`. From 2 such lines `find` and the hint add `overridden N times: suggest updating it`.
- Keep `keywords_ko` and tags narrow (the situation's own words): `find` lifts a decision (+4) only when it matches
  on its own terms (base score >= 3), and the hint shows it whenever it does.

Optional link and availability fields (omit when empty; ids must exist). Links are stored in one direction and the
loader derives the other (`alternatives` and `related` both ways, `implements` -> `implemented_by`, `superseded_by`
-> `supersedes`); `find`, the hint, INDEX and comparisons see both. A common entry never links to a personal one.
- `related: [ids]` — see-also of any type that is not a substitute (e.g. a feature a strategy relies on, the
  same product in another packaging). Store it on one side.
- `implements: [strat-ids]` (on feat/skill/plugin/mcp/tool) — the installable or built-in thing that puts a strategy
  into practice. `implemented_by` is derived; storing it is a `check` problem.
- `part_of: <plugin-id>` — a skill entry that ships inside a plugin entry (one-directional field; the plugin's body
  names each part's id, which `check -v` warns about otherwise). Not an alternative.
- `superseded_by` (on the older entry; `supersedes` is derived, storing it is a `check` problem). It may be a list
  for umbrella entries (e.g. several older models).
- `stage:` (feature/model) `ga | beta | preview | experimental` — vendor maturity label. Independent of `status`:
  `status: watch` + `stage: preview` = official but not GA; `watch` without `stage` = unproven community item.
- `os: [windows, macos, linux, web]` (any type) — set only when availability differs by OS; omitted = all platforms;
  WSL2 counts as linux.
- `pending_proposal: [prop-ids]` — the entry is a target of a pending proposal. Its current recommendation stays as
  written; the proposed practice appears only as knowledge plus "-> pending proposal <file>". Remove when decided.
- `signals` may carry `archived: yes` (repo archived upstream) - then say so in Notes and do not recommend installing.

Tag hygiene: do not add `t:skill` / `t:plugin` / `t:mcp` when it only repeats the entry's own type (the INDEX type
column already filters that). Keep them when the entry is *about* skills/plugins/MCP themselves (e.g. a skill that
finds or writes skills, a strategy for vetting plugins).

### Tags — three open facets (see `taxonomy.yaml`)

- `activity` — what the user is doing: design, planning, architecture, coding, testing, research, writing, video-parsing, sns-management, data-analysis, automation, …
- `object` — what it acts on: youtube, instagram, figma, web-ui, pdf, spreadsheet, github, …
- `technique` — how Claude does it: skill, subagent, hooks, mcp, memory, prompting, scheduling, worktree, …

Facets are **open**: add a new tag when nothing fits, and register it in `taxonomy.yaml` with aliases (English
synonyms) and `ko` (Korean words). `onto.py check` lists unregistered tags. Prefer existing tags; 2–6 tags per facet max.

### Body sections (keep short)

```
## What
## When to use / not
## Pros / Cons
## vs alternatives   (only if alternatives exist; 1 line each: difference + when to prefer)
## Notes             (security, cost/tokens, setup gotchas)
## Sources
```

## Proposals (`proposals/YYYY-MM-DD-<slug>.md`)

Anything that changes how sessions behave needs user approval: replacing an entry with a better one, deprecating
something the user adopted, adding/changing a `rule-*`, changing CORE/skill/schema, installing a skill/plugin.

```yaml
---
id: prop-2026-12-11-slug
kind: replace | deprecate | new-rule | change-rule | install | structure | change-settings
status: pending            # pending | accepted | partial | rejected | deferred (only the user changes it)
targets: [skill-old]
candidates: [skill-new]
created: 2026-12-11
---
## 결정 카드 (Korean, ~7 lines)
- 결정할 것: one-line question
- 선택지: the options, lettered by the card itself (A, B, C … with a short label each; e.g. A 전부 적용 /
  B 일부 적용: … / C 유지 / D 보류). Sessions ask the user to pick using exactly these letters.
- 추천: which option, and why in one clause
- 결정 안 하면: default = keep the current practice (say what that means concretely)
- 되돌리기: how to undo after adopting (uninstall command, file to restore, record to delete)
- 충돌하는 다른 제안: other pending proposals with overlapping targets/candidates and how they interact
- 바뀌는 것: every settings edit, install and command the options would apply, one per item, verbatim (or 없음).
  A session applies only steps listed here or in 마이그레이션, and only those the user confirmed.
## 요약 (Korean, 3 lines; explain each technical term in parentheses on first use)
## 비교표 (Korean): fit-to-intent · features · differences · pros/cons · maintenance · security · token/cost · trust signals
## 추천안 + 이유 (Korean)
## 마이그레이션 방법 (if accepted; settings snippets must be merge-safe - add keys, never replace a whole object)
## 부록 (optional: long evidence, video notes)
```

Proposal rules: keep each file ≤ ~120 lines (move long evidence to `## 부록`). The decision fields `decided`,
`decided_at`, `decision` and `accepted_parts` (with `status: partial`: short labels of the accepted options) are written
only by the user's session when the user decides; a proposal from the weekly job never contains them, and the weekly
job never edits an existing proposal (new evidence goes into the weekly report). While a proposal is pending its
`targets` keep their current recommendation (mark them with `pending_proposal`); the new practice lives in the
`candidates` entries. Proposals with overlapping `targets` cross-reference each other in 충돌하는 다른 제안 (or merge).

## Other files

- `INDEX.md` — generated by `python scripts/onto.py index`. One line per entry. Never edit by hand.
- `taxonomy.yaml` — tag registry (restricted YAML, one tag per line).
- `personal/lookup-log.md` — append-only notes from sessions: picks that override a DECISION (`override <dec-id> ->
  <id>`) and retrieval problems (format in SKILL §6). Lookups themselves are not written here: `find` logs them.
- Usage log (personal, per PC): raw `~/.claude/ontology-usage/<host>.jsonl` (session starts, hints, `find` lookups
  with words/top ids/hit|weak|miss, ontology-touching tool calls as repo-relative targets; no prompt text, no command
  text, no project paths; `ONTOLOGY_NO_LOG=1` turns it off). `onto.py export-usage` (SessionStart sync) writes a
  sanitized tail to `personal/usage/<host>.jsonl`; `onto.py stats` reads those, `doctor` the raw log. The first
  self-logged `find` writes `~/.claude/ontology-state/telemetry_since`; `doctor` counts consult rates only from then on
  and only for sessions that started after it (subagent/unattended sessions excluded), and says "data is still thin"
  below 5 sessions or 3 days.
- Personal paths: everything under `personal/` and `~/.claude/ontology-state/` (config.json, per-session state)
  belongs to this user. Never part of `export-common`.
- `~/.claude/ontology-state/config.json` — optional `{"root": "<repo dir>"}`. Repo root order (onto.py
  `resolve_root`): env `ONTOLOGY_ROOT` > config.json > the scripts' own checkout.
- Plugin layout (docs/plugin.md): the plugin sets `ONTOLOGY_ROOT=<root>/common` (the knowledge release) and
  `ONTOLOGY_PERSONAL=<root>/personal`; logs and state go to `<root>/logs` and `<root>/state/<host>`. Entry paths in
  `check` and `find` keep the `personal/...` form for personal files.
- `evals/queries.txt` — retrieval self-test queries with expected ids (`onto.py eval`; the weekly job may append).
  `evals/heldout.txt` — 24 queries never used for tuning, gated with their own floors (`heldout` in thresholds.json);
  nobody edits them to make a change pass. grep@15 (INDEX grep path) is reported, not gated.
  `evals/os-matrix.md` — every OS-dependent point and its status.
- `personal/inventory/<host>.md` — what is available on one PC, rewritten by `onto.py inventory` at SessionStart. Generated
  `## ` sections: user skills (`~/.claude/skills`), synced skills, installed plugins (`installed_plugins.json`),
  plugin cache and synced plugins with their skills, desktop-app / claude.ai synced plugins and skills. Bullets are
  `- name` or `- plugin: skill, skill`. Any other `## ` section (e.g. `## Session-visible skills`, appended by a
  session from its own skill listing) is kept across refreshes. `find` and the hint mark entries whose skill or
  plugin name appears here as `local`. `inventory/cloud-check.md` (common) records what the cloud job's environment can reach.
- `reports/YYYY-Www.md` — weekly Korean report.
- `sources.md` — where the weekly job looks.
