# OS matrix: every OS-dependent point (Windows, macOS, Linux)

Goal: the ontology behaves the same on all three. Status as of 2026-12-11 (Phase 1). "Tested" = run on Windows 11
(Git Bash + Python 3.12); macOS and Linux are reasoned from the code, not yet run. The CI gate for all three is
`python scripts/onto.py selftest` (network-free; see the end).

| # | Point | Where | Status | Proposed fix (phase) |
|---|---|---|---|---|
| 1 | Interpreter name | settings hooks call `python`; session_start.sh uses `${ONTOLOGY_PYTHON:-python}` | Windows OK. macOS 12.3+ and many Linux distros ship only `python3`, so the hooks would fail silently. On Windows, `python` can resolve to the Microsoft Store stub (an App Execution Alias that prints a message and exits 9009). | Setup writes the hook commands with the absolute interpreter it was run with (`sys.executable`), never a bare name; `doctor` flags a bare `python` that resolves to a WindowsApps alias or is missing, and a Python older than 3.11. (Phase 3) |
| 2 | `-P` flag | hooks run `python -P` | Needs Python 3.11+. session_start.sh falls back to `-I`; the settings hooks do not. | Same as 1: setup checks the version; `doctor` already reports it. (Phase 3) |
| 3 | Hook shell | SessionStart = `bash .../session_start.sh` | Needs bash: Git Bash on Windows, present on macOS/Linux. The UserPromptSubmit/PostToolUse hooks are plain `python` commands and need no particular shell. | Python session start (see "Session start: why bash stays for now"). (Phase 3) |
| 4 | PostToolUse matcher | `Read\|Grep\|Glob\|Skill\|Bash` | On Windows the PowerShell tool is not matched, so ontology reads made through PowerShell are not logged and upgrade notices do not fire for them. `doctor` reports it. | Add `PowerShell` to the matcher (a settings change: the user's yes). (now, on approval) |
| 5 | Path forms | engine, hooks, CORE/SKILL | Engine: `os.path`/`pathlib`, accepts `X:/p`, `X:\p`, `/x/p`, `/mnt/x/p`, `/cygdrive/x/p` when matching tool paths; prints forward slashes; no drive letter or folder name is assumed (root = env ONTOLOGY_ROOT > state config.json > the script's checkout). CORE.md and SKILL.md get the path from `onto.py index --paths` (setup; plain `index` leaves it). session_start.sh converts with `cygpath` and falls back to the raw path where cygpath is absent (macOS/Linux). The settings hook commands themselves hold a fixed path. | Setup writes the hook commands for the platform; nothing else to do. (Phase 3) |
| 6 | Home and per-host names | `home()`, `host()` | `ONTOLOGY_HOME` else `~` (USERPROFILE on Windows). Host: ONTOLOGY_HOST > COMPUTERNAME > network name without domain, reduced to `[A-Za-z0-9_-]` (macOS `name.local` -> `name`). | Done. |
| 7 | Line endings | all files | `.gitattributes`: `* text=auto eol=lf`. The engine writes with `newline="\n"` and reads in text mode (CRLF tolerated). | Done. |
| 8 | Text encoding | all file and stdio I/O | Every `open()` names `encoding="utf-8"` (binary where bytes are compared); stdout/stdin are reconfigured to UTF-8, so a Korean Windows console code page (cp949) does not matter. | Done; `selftest` runs without PYTHONUTF8. |
| 9 | Subprocesses | git calls, selftest, export | Argument lists only, no `shell=True`, no shell quoting; git output read as bytes or UTF-8. | Done. |
| 10 | File locking and concurrency | sync lock, corpus cache, usage log | Sync lock = `mkdir` + pid, liveness via `kill -0` (Git Bash pids on Windows; it works because the lock is taken by the same bash). Corpus cache: per-process temp file + `os.replace` (a Windows reader holding the file makes the replace fail; the cache is then simply rebuilt next call). Usage log: one short line per `write` in append mode (atomic on POSIX; on Windows interleaving is possible in theory, never seen). | Python session start takes an `os.open(O_CREAT\|O_EXCL)` lock file with pid and timestamp. (Phase 3) |
| 11 | Symlinks | repo, skill copy | The engine creates none; `os.walk` does not follow directory links; the guard rejects non-regular files (mode 120000) in incoming branches; the skill is installed by file copy (Windows symlinks need developer mode). | Done. |
| 12 | Case-sensitive filesystems | ids, paths | Ids and folder names are lowercase ASCII; `check` ties path to id and type; the guard rejects paths that collide case-insensitively and names Windows cannot hold. One file name starts with `-` (`research/videos/-bv2xKQzZio.md`, a YouTube id): pass it after `--` or as `./-…` in shell commands. | Video note names could get a prefix (`yt-<id>.md`). (Phase 2, maintainer) |
| 13 | git availability | sync, guard, leak scan | Needed for the sync and the guard. `find`, hooks, `check`, `eval`, `export-common` and `selftest` work without git (the leak scan then skips the git user/remote terms); `doctor` reports a missing git. | Done. |
| 14 | Bytecode cache | launcher | Claude Code sets PYTHONDONTWRITEBYTECODE for hooks; the launcher turns it off only around importing onto_lib.py, so `scripts/__pycache__/` is written on every OS (read-only checkouts fall back to compiling each call). | Done. |
| 15 | Temp and state dirs | selftest, export, sync | `tempfile` for tests; state under `~/.claude/ontology-state/`. | Done. |

## Session start: why bash stays for now
A Python session start is preferred and is the Phase 3 target. It was not done in Phase 1 because:
1. The SessionStart command lives in the user's settings.json (`bash <repo>/scripts/session_start.sh`), which this
   phase may not edit; a Python script still needs that settings change (or a bash wrapper, which keeps bash).
2. The script is ~470 lines of git plumbing (temporary worktrees, guarded merges, held-branch review files, pc-main,
   push leases, the pid lock). The guard harness (7 scenarios) drives it directly; a port would have to re-pass all of
   it, and design-v2 Phase 2/5 replaces this sync with a release download, so a faithful port now is throwaway work.
3. Bash-only pieces to replace: `cygpath` conversions, `kill -0` liveness, `find -mmin` ages, `mkdir` lock,
   `timeout`. All have stdlib equivalents (`pathlib`, a pid+timestamp lock file, `os.stat().st_mtime`,
   `subprocess.run(timeout=)`).
Plan: Phase 3 adds `onto.py session-start` (notices, inventory, usage export, release check; no git sync), and setup
writes `"<python> -P <root>/scripts/onto.py session-start"` as the hook on every OS.

## CI (proposed for the common repo, Phase 2/3)
```yaml
strategy:
  matrix:
    os: [windows-latest, macos-latest, ubuntu-latest]
    python: ["3.11", "3.13"]
steps:
  - uses: actions/checkout@v4
  - uses: actions/setup-python@v5
    with: {python-version: "${{ matrix.python }}"}
  - run: python scripts/onto.py selftest
```
`selftest` covers: `check`; the `eval` gate on the main and held-out sets; the hook round trip (session, suggest with
the build-request approach line, find self-logging and `telemetry_since`, touch) in a temporary home, with no prompt
text or local path in the log; `doctor`'s young-install and pre-telemetry cases; `export-common` plus the leak scan,
and `check` on the export; the leak scan catching planted leaks.
