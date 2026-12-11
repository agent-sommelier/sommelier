# OS matrix: every OS-dependent point (Windows, macOS, Linux)

Goal: the ontology behaves the same on all three. Status as of 2026-12-11 (Phase 3/4: the plugin). "Tested" = run on Windows 11 (Python 3.12, Claude Code 2.1.345);
macOS and Linux run in CI (`selftest` and `tests/fresh_user_sim.py`, both network-free; see the end).

| # | Point | Where | Status | Proposed fix (phase) |
|---|---|---|---|---|
| 1 | Interpreter | plugin hooks: `"command": "${user_config.python}"` (exec form) | Same on every OS: the `python` option is required and has no default (Claude Code 2.1.345 does not substitute a userConfig default; an unset option fails every hook with status 1, non-blocking). Bare names depend on PATH: Windows `python3` is usually the Microsoft Store stub (exit 9009 in cmd, 49 under Git Bash); a GUI-launched app on macOS gets the launchd PATH, where `python3` is `/usr/bin/python3`, the developer-tools shim when the Command Line Tools are missing. | Done (round 6): README install lines pass the absolute path (`$(command -v python3)` / `py -c "import sys;print(sys.executable)"`); the in-app `/plugin install` dialog asks for the required value; setup saves the absolute path of its own interpreter when the option is unset, broken or (macOS) a bare name, and leaves a working value alone; the probe detects the Store stub and the macOS shim; CI checks the manifest contract and runs the no-`--config` install with the real CLI. |
| 2 | `-P` flag | maintainer commands use `-P` | Needs Python 3.11+. | Done: the plugin's hooks and children use `-I` (isolated mode, 3.4+), so users need 3.9+; CI runs the plugin simulation on 3.9 too. |
| 3 | Hook shell | plugin/hooks/hooks.json | Exec form (`args` present): no shell on any OS, so bash, Git Bash and PowerShell differences do not apply. | Done (Phase 3): session start is Python (`sommelier.py hook session-start`); session_start.sh is gone from the plugin. |
| 4 | PostToolUse matcher | plugin hooks.json: `Read\|Grep\|Glob\|Skill\|Bash\|PowerShell` | Covers the PowerShell tool on Windows. | Done (Phase 3); selftest checks it. |
| 5 | Path forms | engine, hooks, CORE/SKILL | Engine: `os.path`/`pathlib`, accepts `X:/p`, `X:\p`, `/x/p`, `/mnt/x/p`, `/cygdrive/x/p` when matching tool paths; prints forward slashes. Hook args get `${CLAUDE_PLUGIN_ROOT}` substituted by Claude Code; CORE gets this PC's interpreter, plugin path and root at injection time (no generated paths in files). Personal root default: `~/sommelier` (Windows, macOS), `$XDG_DATA_HOME/sommelier` or `~/.local/share/sommelier` (Linux). | Done (Phase 3). |
| 6 | Home and per-host names | `home()`, `host()` | `ONTOLOGY_HOME` else `~` (USERPROFILE on Windows). Host: ONTOLOGY_HOST > COMPUTERNAME > network name without domain, reduced to `[A-Za-z0-9_-]` (macOS `name.local` -> `name`). | Done. |
| 7 | Line endings | all files | `.gitattributes`: `* text=auto eol=lf`. The engine writes with `newline="\n"` and reads in text mode (CRLF tolerated). | Done. |
| 8 | Text encoding | all file and stdio I/O | Every `open()` names `encoding="utf-8"` (binary where bytes are compared); stdout/stdin are reconfigured to UTF-8, so a non-UTF-8 Windows console code page (e.g. cp949) does not matter. | Done; `selftest` runs without PYTHONUTF8. |
| 9 | Subprocesses | git calls, selftest, export | Argument lists only, no `shell=True`, no shell quoting; git output read as bytes or UTF-8. | Done. |
| 10 | File locking and concurrency | maintenance lock, release swap, corpus cache, usage log | Maintenance: `os.open(O_CREAT\|O_EXCL)` lock file with pid and time, stale after 15 min. Release swap: two `os.replace` renames with retries (a Windows reader holding a file makes a rename fail: retried, else the update waits a day; the previous release is restored on failure). Background maintenance: a detached child (Windows `DETACHED_PROCESS\|CREATE_NEW_PROCESS_GROUP\|CREATE_NO_WINDOW`, POSIX `start_new_session`), so session start returns at once (simulation: under 5 s including Python start). Usage log: one short append per line. | Done (Phase 3). |
| 11 | Symlinks | repo, skill copy | The engine creates none; `os.walk` does not follow directory links; the guard rejects non-regular files (mode 120000) in incoming branches; the skill is installed by file copy (Windows symlinks need developer mode). | Done. |
| 12 | Case-sensitive filesystems | ids, paths | Ids and folder names are lowercase ASCII; `check` ties path to id and type; the guard rejects paths that collide case-insensitively and names Windows cannot hold. One file name starts with `-` (`research/videos/-bv2xKQzZio.md`, a YouTube id): pass it after `--` or as `./-…` in shell commands. | Video note names could get a prefix (`yt-<id>.md`). (Phase 2, maintainer) |
| 13 | git availability | sync, guard, export | Needed for the sync, the guard and `export-common` (it exports only files git tracks and refuses without git). `find`, hooks, `check`, `eval`, `leak-scan` and the plugin work without git; `doctor` reports a missing git. | Done. |
| 14 | Bytecode cache | launcher | Claude Code sets PYTHONDONTWRITEBYTECODE for hooks; the launcher turns it off only around importing onto_lib.py, so `scripts/__pycache__/` is written on every OS (read-only checkouts fall back to compiling each call). | Done. |
| 15 | Temp and state dirs | selftest, export, sync | `tempfile` for tests; state under `~/.claude/ontology-state/`. | Done. |

## Session start (Phase 3)
The bash script (git sync, worktrees, pc-main) is replaced by `sommelier.py hook session-start`: no git, no shell.
It injects CORE and notices and starts the daily maintenance (knowledge download per design-v2 B4, inventory, weekly
quick doctor) as a detached background process, so the hook itself only reads local files.

## CI (.github/workflows/ci.yml)
- `checks` on windows-latest, macos-latest, ubuntu-latest (Python 3.12): `selftest` (check, eval, hook round trip,
  export + leak scan, plugin manifests and hooks, the common-org allowlist), `check`, `index` + generated-files diff,
  `eval`.
- `plugin-sim` on the same three plus ubuntu with Python 3.9: `tests/fresh_user_sim.py` (throwaway HOME, USERPROFILE
  and CLAUDE_CONFIG_DIR; hooks run exactly as hooks.json declares; setup, doctor, onboarding, session start, hint,
  find, read logging, updates incl. a wrong sha256 and a path-traversal tarball, uninstall).
- Locally the simulation also takes `--claude <path>` to run the real `claude plugin validate / marketplace add /
  install / configure / uninstall` in the throwaway config (30+ checks, all passing on Windows 11).
