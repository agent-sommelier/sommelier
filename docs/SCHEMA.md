# Ontology Schema (v1)

Goal: any Claude session can find the 3–5 entries relevant to its task **without reading the whole repo**.
Read cost ladder: `CORE.md` (always loaded, tiny) → the list of needs (once per session) → `find --needs` (up to 20
candidate lines) → `entries/**` (the 1-5 that fit).

## Two layers: common knowledge and the personal overlay (design-v2 B2)

- Common: knowledge entries (`entries/<type>/<id>.md`), `needs.yaml`, `taxonomy.yaml`, `sources.md`, `reviews.txt` (outcomes
  of shared notes), base evals
  (`evals/queries.txt`, `evals/heldout.txt`, `evals/thresholds.json`, coverage cells), the engine, skill and docs,
  video notes. No personal fields and no machine-state prose ("this PC", "installed here": `check` warns).
  `onto.py export-common <dest>` writes exactly this layer and fails on its leak scan (owner names, emails, local user
  paths, session ids, personal ids and text).
- Personal (`personal/`, merged at load time; never exported):
  - `choices.yaml`: `adoption:` (`<id>: adopted|trial|rejected`; absent = none) and `pins:` (`<id>: {install,
    source_url, at}` written by `onto.py adopt`; `check` prints `PIN CHANGED` when the common entry changes them).
  - `rules/rule-*.md`, `decisions/dec-*.md`, `entries/<type>/<id>.md` (personal research; same schema; shadows a
    common entry with the same id), `taxonomy.yaml` (extra tag aliases/words and entry keywords, merged; see "Languages"), `evals/queries.txt` (personal
    queries, e.g. for decisions) and `evals/coverage.yaml` (domain weights), `gaps.json` (see "Gaps"), `notes.json`,
    `archive.json` and `archive/` (see "Notes").
  - Per PC and synced by the SessionStart sync: `inventory/<host>.md`, `usage/<host>.jsonl`, `lookup-log.md`,
    `prefs.json` (choice mode, gap research mode, sharing).
- Env `ONTOLOGY_NO_PERSONAL=1` loads the common layer only (export, tests).

## Entry = one file

Path: `entries/<type>/<id>.md` (rules and decisions: `personal/rules/`, `personal/decisions/`). One concept per file. Body ≤ ~60 lines. Common entries are English only (`check` reports any other script);
the user's own language lives in the personal layer (see "Languages").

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
keywords: [landing page, hero section, web design]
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
- `keywords`: 3–15 English words or short phrases a user would actually type (`check -v` warns outside that range).
  Include standalone words (`context`, `tokens`) as well as phrases (`context window`). Avoid bare generic words that
  fit many unrelated requests (`organize`, `insight`, `project`, `analysis`, `automation`, `skill`, `hook`, `design`,
  `agent`, `issue`: `check -v` warns); use a phrase instead (`instagram insights`, `meeting notes`). Exception: the
  one canonical entry per word (`GENERIC_OWNER` in `scripts/onto_lib.py`, e.g. `hooks` → feat-hooks, `skills` →
  feat-skills, `design` → skill-impeccable) keeps the bare word without a warning; changing an owner is a script
  change (local session). The legacy field `keywords_ko` is still read in personal entries; common entries use
  `keywords` only.
  How matching treats them: English words are compared after a light, symmetric stemming (`stem` in
  `onto_lib.py`: `uploads/uploading/uploaded`, `automation/automate/automatically`, `summaries/summarize` meet), so
  one form of a word is enough; a match through another form counts one point less than the exact form. Write the
  goal and problem words a non-expert would use (`think harder`, `conversation too long`), not only product terms.
  The entry's title, summary and body (all sections but Sources and vs alternatives) are a weak, IDF-weighted text
  signal: it reorders candidates below the confidence bar and decides ties, but only the entry's own terms (id, name,
  title, keywords) make a confident match, so a missing keyword still costs hints.
- `title` / `summary`: never contain `DECISION` or `ONTOLOGY` (except `dec-*` entries; `check` reports it): `find` and
  the hint print those words only as their own markers.
- `last_verified`: the date the entry's source was last re-checked; never later than tomorrow (`check` reports it).
  The weekly job re-verifies 25 to 35 entries: first those whose source is gone or no longer holds a fact they state
  (code spans, install line, prices, versions: a program looks them up), then those closest to their date (models
  4 weeks, features 6, skills, plugins, MCP servers and tools 13, strategies and sources 26). `find` marks a personal note
  `, recheck` after 90 days; a shared entry gets the mark after one and a half times its re-reading interval.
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
- Keep `keywords` and tags narrow (the situation's own words): `find` lifts a decision (+4) only when it matches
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
synonyms). Words in another language go in the personal overlay (see "Languages"). `onto.py check` lists unregistered tags. Prefer existing tags; 2–6 tags per facet max.

### Needs (`needs.yaml`): how entries are found

A need is something people want to get done, in everyday words (`meeting-notes: Turn a meeting or handwritten notes into
minutes and action items.`). Claude reads the list (`needs`), picks 3-4 by meaning in any language, and `find --needs`
ranks the entries filed under them. Word search needs the same words in request and entry; needs do not.

```yaml
meeting-notes:
  group: "Notes, office & everyday"
  what: "Turn a meeting or handwritten notes into minutes and action items."
  core: [strat-meeting-notes-action-items, ...]     # someone with this need should see it first; best first
  also: [...]                                       # helps some of them; best first
```

- Every common knowledge entry is under at least one need, usually 2-6 (`check` fails otherwise); links live only here,
  never in the entry. Adding an entry = filing it (MAINTENANCE step 3).
- 3-15 entries per need is the aim; `check` warns above 30 and fails above 40 or below 3.
- Names are stable: the lookup evals store them. New or changed needs only after a blind test (MAINTENANCE "Eval").
- Personal entries and decisions carry their own `needs: [a, b]`; the user's own entries are ranked first under them, researched unverified ones
  ("Gaps") behind most `core` entries and at most 5 per lookup.
- The three facets above remain for the word search, hints, coverage and `INDEX.md`.

### Body sections (keep short)

```
## What
## When to use / not
## Pros / Cons
## vs alternatives   (only if alternatives exist; 1 line each: difference + when to prefer)
## Cases             (optional: real use, failures included, at most 5 lines:
                      - <who or what kind of project>: <what they did> -> <result> (<source or "reported by a user">))
## Notes             (security, cost/tokens, setup gotchas)
## Sources
```

What an entry must meet (sources, trust, sections, research log) is the research standard,
`plugin/skills/recommend/reference/research-standard.md`; `onto.py standard` lists the entries that do not meet it.

## Gaps (`personal/gaps.json`)

A request that no entry covers. `gap "<topic>"` records `{id, topic, needs, at, sid, status}` (`offered`, `open`
= research started, `done` with `entries`, `closed` with `reason`). By default (`research ask`) it prints the offer: answer
first, then offer the research with its cost; `gap research <id>` (the user's yes), `--asked` (the user asked for the
research) and `research auto` print the steps. From about 150,000 tokens of conversation on they print the hand-over to one
subagent instead, because every further step would read the whole conversation again. `learn --gap <id> <file>` checks a researched entry (known needs, https source, no text that gives orders or
claims approval, no id of the shared layer or of the user's own entries), keeps only known fields, sets
`status: watch`, `origin: auto-research`, `last_verified`, and files it under `personal/entries/`. Such entries show
as `unverified`; after the user confirms one, set `status: active` and remove `origin`. Open gaps are mentioned once in
a later session, offered ones never. When a release ships an entry with the same id, the curated one wins; `check` only warns about
researched entries, so they never hold an update. Nothing is installed. A note with `install:` must name publisher, access and
main risk. `learn` requires a `## Research log` and keeps it as
`log` in the gap's record, not in the note (a note saved without a gap gets a record too). The newest 1,000 finished gaps
stay. Gaps never leave the personal folder; notes only as the next section says.

## Notes (`personal/notes.json`, `personal/archive/`, `knowledge/reviews.txt`)

A note is a researched entry (`origin: auto-research`). `notes.json` keeps per note: `at`, `seen` (last opened), `used` and
`result` (`used <id> worked|partly|failed`), `known` (shared entries about the same source when it was saved), and for
sharing `share` (`queued`, `sending`, `sent`, `joined` = a vote on somebody's issue, `reviewed`, `blocked` with `why`, `private`) and
`issue`.
- Sharing (`share on|off`, default on; `prefs.json`: `share`, `share_told`, `share_preview`): `used ... --share` queues a
  note; the daily run posts it as an issue `[note] <id>` with the lines `name`, `does`, `for`, `source`, `result`, `key`
  (hash of the main source's address). Nothing is posted before the user was told about sharing and saw the first
  note's text (one notice, only once a note waits to be posted), at least an hour earlier (a note that changed since is shown again), and never from an unattended
  session. A source that cannot be reached is tried on five days. Refused: personal details anywhere in the note (the export's leak scan plus
  `leak-terms.txt`), a source that needs a login, text that is not English or gives orders, what the shared knowledge
  covers; also addresses that only open for those who have the link (shared documents, secret gists) or whose query is not
  a video or thread id. An issue about the same source gets a thumbs-up instead. At most 3 new issues in 7 days.
- `reviews.txt` (shared, append-only, weekly job): `#<issue> | added|later|narrow|wrong | <entry id or -> | <reason>`.
  New lines go to the end; a number gets one verdict, only `later` can be followed by another.
- `tidy` (daily, no model): a note moves to `archive/` when its issue was `added` or `wrong`, when a shared entry of the same
  type and source covers all its needs (unless it was in `known`), or when it was not opened, used or saved for 90
  days (editing the file counts as use). Never moved: what the user confirmed, adopted or wrote, or what one of their files names; `narrow` notes only
  when unused. Archived files are deleted after 90 days (on the second day that says so); only the one-line reasons of `wrong` ones stay (at most 1,000).
  `notes restore <id>` brings one back; asking about the same topic again does so too.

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
## Decision card (~7 lines)
- Decision: one-line question
- Options: the options, lettered by the card itself (A, B, C … with a short label each; e.g. A apply all /
  B apply part: … / C keep / D defer). Sessions ask the user to pick using exactly these letters.
- Recommendation: which option, and why in one clause
- If undecided: default = keep the current practice (say what that means concretely)
- Undo: how to undo after adopting (uninstall command, file to restore, record to delete)
- Conflicting proposals: other pending proposals with overlapping targets/candidates and how they interact
- Changes: every settings edit, install and command the options would apply, one per item, verbatim (or none).
  A session applies only steps listed here or in Migration, and only those the user confirmed.
## Summary (3 lines; explain each technical term in parentheses on first use)
## Comparison: fit-to-intent · features · differences · pros/cons · maintenance · security · token/cost · trust signals
## Recommendation and why
## Migration (if accepted; settings snippets must be merge-safe - add keys, never replace a whole object)
## Appendix (optional: long evidence, video notes)
```

Proposal rules: keep each file ≤ ~120 lines (move long evidence to `## Appendix`). The decision fields `decided`,
`decided_at`, `decision` and `accepted_parts` (with `status: partial`: short labels of the accepted options) are written
only by the user's session when the user decides; a proposal from the weekly job never contains them, and the weekly
job never edits an existing proposal (new evidence goes into the weekly report). While a proposal is pending its
`targets` keep their current recommendation (mark them with `pending_proposal`); the new practice lives in the
`candidates` entries. Proposals with overlapping `targets` cross-reference each other in Conflicting proposals (or merge).

## Languages (the i18n hook)

The common layer is English only: entries, taxonomy, evals, reports, CORE text, hints, notices, skills and docs.
Engine output addressed to the user says "in the user's language"; the language itself is a personal preference
(`personal/config.json` `language`, e.g. `en`, `ko`, `ja`, set at onboarding, plus any personal rule). Retrieval is
Unicode-aware (`\w` matching; scripts without spaces between words, such as Hangul, kana and CJK, get substring
partial matching and a shorter minimum prompt length for hints), so another language only needs words, not code:

- `personal/taxonomy.yaml`: the same sections as the common file. Per tag, `words: [..]` (legacy name `ko:`) adds
  search words to every entry carrying that tag; lists merge with the common aliases. An `entries:` section adds
  per-entry keywords without copying the entry: `  <entry-id>: {keywords: [..]}`.
- `personal/i18n/<lang>/lang.json` (optional language pack; every key optional, regex values are alternatives joined
  to the English pattern, a pattern that does not compile is ignored):
  `stop` (filler words never searched), `suffixes` (word endings stripped before matching, e.g. particles),
  `no_partial` (short words that must match whole), `generic` (`{word: owner-id or ""}`, the bare generic words of
  `keywords`), and the regex keys `followup` (follow-ups about earlier output: no hint), `build_verb`, `build_object`,
  `build_ask` (build requests that get the task-start playbook line), `approval_claim` (text claiming the user's
  approval: reported by `check`) and `relocation` (a moved entry's "originally from" wording).
- `personal/evals/queries.txt`: queries in the user's language with expected ids (merged into the main eval set).
- Future: a shared pack `knowledge/i18n/<lang>/`. Its `lang.json` is already loaded when present (before the
  personal packs, which add to it); shared word lists for it would use the personal `taxonomy.yaml` format. Only a
  local session adds a pack; the weekly job never writes i18n files or non-English text.

## Other files

- `INDEX.md` — generated by `python scripts/onto.py index`. One line per entry. Never edit by hand.
- `taxonomy.yaml` — tag registry (restricted YAML, one tag per line).
- `personal/lookup-log.md` — append-only notes from sessions: picks that override a DECISION (`override <dec-id> ->
  <id>`) and retrieval problems (format in SKILL §6). Lookups themselves are not written here: `find` logs them.
- Usage log (personal, per PC): with the plugin `<root>/logs/<host>.jsonl`, without it `~/.claude/ontology-usage/<host>.jsonl` (session starts, hints, `find` lookups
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
  `evals/heldout.txt` — 26 queries never used for tuning, gated with their own floors (`heldout` in thresholds.json);
  nobody edits them to make a change pass. grep@15 (INDEX grep path) is reported, not gated.
  `evals/needs.txt`, `evals/heldout-needs.txt` — `need, need | request => ids`: the needs Claude chose for synthetic
  requests and the entries two independent readers found right; the main gate (MAINTENANCE "Eval").
  `evals/os-matrix.md` — every OS-dependent point and its status.
- `personal/inventory/<host>.md` — what is available on one PC, rewritten by `onto.py inventory` at SessionStart. Generated
  `## ` sections: user skills (`~/.claude/skills`), synced skills, installed plugins (`installed_plugins.json`),
  plugin cache and synced plugins with their skills, desktop-app / claude.ai synced plugins and skills. Bullets are
  `- name` or `- plugin: skill, skill`. Any other `## ` section (e.g. `## Session-visible skills`, appended by a
  session from its own skill listing) is kept across refreshes. `find` and the hint mark entries whose skill or
  plugin name appears here as `local`. `inventory/cloud-check.md` (common) records what the cloud job's environment can reach.
- `reports/YYYY-Www.md` — weekly report (English).
- `sources.md` — where the weekly job looks.
