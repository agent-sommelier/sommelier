# What is logged (sommelier:recommend §6, loaded on demand)

- `find` logs every lookup itself (chosen needs, lookup words without paths, URLs or numbers, top ids, hit/weak/miss,
  choice mode, session id), `gap` and `learn` their topic and ids, to `<root>/logs/<host>.jsonl`. The hooks add session starts (with an `auto` flag for subagent or
  unattended sessions), hints shown and reads of knowledge files (relative paths only; no prompt text, command text
  or project paths).
- `<root>/logs/inventory/<host>.md`: the skills and plugins installed on this PC (refreshed once a day), used for the
  `, local` mark.
- `<root>/state/<host>/`: per-session hint and snapshot files, the corpus cache, the daily maintenance record.
- `<personal>/lookup-log.md` (append-only notes, §6) and everything else under `personal/` are the user's files.
- Nothing is sent anywhere. The only network use is the daily download of the public knowledge release (no account,
  no identifiers). `logs/` and `state/` are listed in `<root>/.gitignore`, so a personal git repo does not carry them.
- `sommelier:setup` → doctor reads these logs for the consult rate, hint follow-through and unresolved gaps.
