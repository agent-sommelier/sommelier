# Migration: from the manual setup (flat personal repo + settings hooks) to the sommelier plugin

For the owner's PCs that run the pre-plugin setup: a personal git repo with the flat layout (`entries/`,
`personal/`, `scripts/`, `skill/`), three hooks in `~/.claude/settings.json`, an `@<old-repo>/CORE.md` import in
`~/.claude/CLAUDE.md`, and a copied user skill `~/.claude/skills/ontology`. Below, `<old-repo>` is that repo's folder
(forward slashes) and `<python>` the interpreter the old hooks use (absolute path recommended on Windows).

Nothing here is applied automatically. The plugin never edits `~/.claude`; steps 4-5 are changes the owner makes (or
approves) by hand, after a backup. Until step 4 is done both setups run, so do steps 1-5 in one sitting and restart
Claude Code only at the end.

## What stays, what changes
- Personal data stays where it is: the plugin uses `<old-repo>` as its personal folder (`root`), reading
  `<old-repo>/personal/` (choices, decisions, rules, evals, prefs, lookup-log) as is. The repo keeps its git history
  and remote; nothing in `personal/` is moved or rewritten.
- The shared knowledge no longer comes from `<old-repo>/entries/` and the git sync: the plugin downloads the public
  release into `<old-repo>/common/` (gitignored) once a day. The old `entries/`, `INDEX.md`, `scripts/`, `skill/`,
  `reports/`, `proposals/` stay in the repo untouched (archive them later, or keep them for the weekly job until its
  cutover, docs/MAINTENANCE.md "Status").
- New, gitignored: `common/`, `common.prev/`, `common.lock`, `logs/` (usage log and inventory, per host),
  `state/<host>/`. Old `personal/usage/*.jsonl` and `personal/inventory/*.md` stay as history; new usage goes to
  `logs/<host>.jsonl` (doctor's consult-rate numbers start fresh).
- `.gitignore` gains these lines (setup appends them and records that it did; uninstall removes exactly them):
  ```
  # sommelier (added by setup)
  common/
  common.prev/
  common.new/
  common.lock
  logs/
  state/
  *.tmp
  ```
- New small files: `personal/config.json` (onboarding answers), `personal/README.md` (if missing),
  `.sommelier-install.json` (what setup created).

## Steps
1. Install the plugin (Claude Code 2.1.323+):
   ```
   claude plugin marketplace add agent-sommelier/sommelier
   claude plugin install sommelier@sommelier --config python=<absolute path of python> --config root=<old-repo>
   ```
   (Without a published repo: `claude plugin marketplace add <local checkout of this repo>`.)
2. Setup against the existing folder, preview first:
   ```
   <python> -I <plugin>/scripts/sommelier.py --root <old-repo> setup --dry-run
   <python> -I <plugin>/scripts/sommelier.py --root <old-repo> setup --use-existing
   <python> -I <plugin>/scripts/sommelier.py --root <old-repo> doctor
   ```
   (`<plugin>` = the install path `claude plugin list --json` prints. Or just say "set up sommelier" in a session:
   the `sommelier:setup` skill runs the same steps and asks before each.) `doctor` will list the old hooks as
   duplicates; that is step 4.
3. Check: `... --root <old-repo> find landing page design` prints `DECISION` lines from your own
   decisions and paths under `<old-repo>/common/` and `<old-repo>/personal/`.
4. Proposal, not applied: in `~/.claude/settings.json` (back it up first, e.g. `settings.json.bak-<date>`), remove
   exactly these three hook entries and leave everything else (other hooks, permissions, `pluginConfigs`) as is:
   ```json
   "SessionStart":     [{"hooks": [{"type": "command", "command": "bash <old-repo>/scripts/session_start.sh", "timeout": 30}]}]
   "UserPromptSubmit": [{"hooks": [{"type": "command", "command": "python <old-repo>/scripts/onto.py suggest", "timeout": 10}]}]
   "PostToolUse":      [{"matcher": "Read|Grep|Glob|Skill|Bash|PowerShell",
                         "hooks": [{"type": "command", "command": "python <old-repo>/scripts/onto.py touch", "timeout": 10, "async": true}]}]
   ```
   If an event's array holds only that entry, remove the event key; if it holds others, remove only that object.
   The plugin adds the same three hooks itself (they are listed in /hooks with the plugin as their source).
5. Proposal, not applied: in `~/.claude/CLAUDE.md`, remove the `@<old-repo>/CORE.md` import and the line telling the
   session to read CORE.md if the import did not load (the plugin injects CORE at session start; keeping both injects
   it twice). Move `~/.claude/skills/ontology/` to a backup folder (the plugin's `sommelier:recommend` replaces it;
   keeping both shows two skills with the same triggers).
6. Restart Claude Code. The first session shows CORE with your rules and the `sommelier.py --root <old-repo>`
   lookup command; `doctor` should show no duplicate hooks.
7. Other PCs: `git pull` the personal repo, then steps 1-6 there.

## Rollback
In this order: `sommelier.py --root <old-repo> uninstall --yes` (removes only what sommelier created: `common*`, this
PC's `state/<host>/`, the install record and the `.gitignore` lines; keeps `personal/`, `logs/` and any folder of
yours with one of those names), then close every Claude Code session and run `claude plugin uninstall
sommelier@sommelier` in a terminal (the hooks stay harmless even if a session outlives the plugin folder: they exit 0
when their script is gone), then restore
`settings.json`, `CLAUDE.md` and the skill folder from the backups. The old flat setup works again as before: it never
read `common/`, `logs/` or `state/`.

## Notes
- Choice mode: `personal/prefs.json` is shared by both setups; nothing to migrate.
- The old `onto.py` keeps working from `<old-repo>/scripts/` for maintenance (`check`, `eval`, `guard`) until the
  weekly job moves to this repo.
- The old SessionStart sync commits and pushes some files on its own; with its hook removed (step 4) that stops. Commit
  `personal/` changes yourself (or ask Claude to) from then on.
