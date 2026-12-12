# What is logged (sommelier:recommend §6, loaded on demand)

- `find` logs every lookup itself (chosen needs, lookup words without paths, URLs or numbers, top ids, hit/weak/miss,
  choice mode, session id), `gap` and `learn` their topic and ids, to `<root>/logs/<host>.jsonl`. The hooks add session starts (with an `auto` flag for subagent or
  unattended sessions), hints shown and reads of knowledge files (relative paths only; no prompt text, command text
  or project paths).
- `<root>/logs/inventory/<host>.md`: the skills and plugins installed on this PC (refreshed once a day), used for the
  `, local` mark.
- `<root>/state/<host>/`: per-session hint and snapshot files, the corpus cache, the daily maintenance record.
- `<personal>/lookup-log.md` (append-only notes, §6) and everything else under `personal/` are the user's files.
- None of the above is ever sent anywhere. Network use: the daily download of the public knowledge release (no account, no
  identifiers), and, unless sharing is off (`share off`), saved notes that were really used: the plugin checks that the
  note's source opens without a login (one request to that site, which is therefore not in `plugin.json`'s host list), looks on GitHub for an issue about the same source, and posts a short form (name,
  one-line description, uses, one or two source addresses, result, a hash of the main address) as a public issue in `agent-sommelier/sommelier` or adds a
  thumbs-up, with the user's own signed-in `gh`. At most 3 new issues a week, never before the user was told, never
  from an unattended session. Where it stands: `share list`, `<personal>/notes.json`. `logs/` and `state/` are listed in `<root>/.gitignore`, so a personal git repo does not carry them.
- `sommelier:setup` → doctor reads these logs for the consult rate, hint follow-through and unresolved gaps.
