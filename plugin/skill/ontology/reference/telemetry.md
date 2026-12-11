# Telemetry (ontology skill §6, loaded on demand)

- `find` logs every lookup itself (words, top ids, hit/weak/miss, choice mode, session id) to this PC's usage log
  `~/.claude/ontology-usage/<host>.jsonl` (outside the repo). Hooks add session starts (with an `auto` flag for
  subagent/unattended sessions), hints shown and reads of ontology files (repo-relative paths only; no prompt text,
  command text or project paths).
- The SessionStart sync writes a sanitized copy to `$ONTO/personal/usage/<host>.jsonl` (last 5000 lines, < 1 MB) for
  `onto.py stats` and the weekly job's miss list. The first self-logged `find` writes
  `~/.claude/ontology-state/telemetry_since`; `doctor` counts consult rates only from that point and says "data is
  still thin" below 5 sessions or 3 days.
- `$ONTO/personal/lookup-log.md` (append-only, the §6 note lines) is committed by the sync.
- Nothing here leaves the user's own repo: `onto.py export-common` never includes `personal/`.
