# The sommelier plugin: layout, design choices, and the documentation they rest on

## Layout
```
.claude-plugin/marketplace.json     marketplace "sommelier" (owner agent-sommelier), one plugin: source ./plugin
plugin/.claude-plugin/plugin.json   name, version, engines, network hosts, userConfig: python, root, hints
plugin/hooks/hooks.json             SessionStart, UserPromptSubmit, PostToolUse (matcher Read|Grep|Glob|Skill|Bash|PowerShell)
plugin/skills/recommend/            /sommelier:recommend  (lookup, compare, record choices, choice mode)
plugin/skills/setup/                /sommelier:setup      (install flow, settings, doctor, update, uninstall)
plugin/skills/status/               /sommelier:status     (read-only: versions, every setting, what is stored, what needs attention)
plugin/CORE.md                      template injected at session start (rules block + this PC's lookup command)
plugin/scripts/sommelier.py         plugin layer: hooks, setup, onboarding, doctor, update, uninstall, pack-knowledge
plugin/scripts/onto.py              the engine (needs, find, show, gap, learn, advice, used, share, check, eval, ...); code in onto_*.py
plugin/scripts/sommelier_sign.py    Ed25519 (RFC 8032) verify/sign in the standard library
plugin/release-keys.txt             pinned public keys that must have signed LATEST
knowledge/LATEST                    "<tag> <sha256> engine=<version> ts=<time>" + "ed25519=<signature>" (release.yml)
tests/notes_test.py                 saved notes, sharing, clean-up, research standard (GitHub replaced by a stand-in)
tests/fresh_user_sim.py             fresh-user simulation in a throwaway HOME (CI: Windows, macOS, Linux, Python 3.9)
```

Personal folder (`root`; default `~/sommelier` on Windows and macOS, `$XDG_DATA_HOME/sommelier` or
`~/.local/share/sommelier` on Linux; never inside the plugin folder, which Claude Code replaces on update):
`personal/` (the user's choices, rules, decisions, entries, gaps, notes, archive, evals, proposals, config.json), `common/` (the current
knowledge release; `common.prev/` the one before), `common.lock`, `logs/` (usage log, inventory), `state/<host>/`,
`.sommelier-install.json` (what setup created, for uninstall), `.gitignore` lines for everything but `personal/`.

## Design choices
- **One interpreter, no shell, every OS.** All three hooks are exec form: `"command": "${user_config.python}"`,
  `"args": ["-I", "-c", "<guard>", "${CLAUDE_PLUGIN_ROOT}/scripts/sommelier.py", "hook", "<event>"]`. No bash, no
  PowerShell, no quoting differences. `-I` (isolated mode, Python 3.4+) instead of `-P` (3.11+): the plugin needs
  Python 3.9+; it also keeps the current folder off `sys.path`, so the guard's own imports cannot be planted.
- **Hooks fail open** (round 6, M8). For UserPromptSubmit, exit code 2 blocks the prompt, and Python exits 2 when the
  script file is missing (an uninstall from inside a session, an update that removed the old cache folder). The guard
  (`os.path.isfile(p) and exec(...)`) exits 0 when the script is gone, and `sommelier.py` exits 0 in hook mode on any
  error, even a missing module. Verified with the real CLI: scripts renamed away, `claude -p` shows no hook error.
  An interpreter too old for `-I` (Python 2, 3.3) would still exit 2: setup stores only a probed 3.9+ path.
- **Interpreter option** (round 6, C1). `python` is `required: true` with no `default`. Verified with Claude Code
  2.1.345: a userConfig `default` is NOT substituted into `${user_config.python}` (the hooks failed with "Plugin
  option python isn't set" on every OS), and a required option without a default is what makes the in-app
  `/plugin install` dialog ask for it; `claude plugin install` without `--config` reports "1 required" and the hooks
  then fail open (status 1: Claude Code shows a hook error, nothing is blocked) until the value is saved. The README
  install lines pass the absolute interpreter path (`--config python="$(command -v python3)"`, or on Windows
  `$(py -c "import sys;print(sys.executable)")`), which works for GUI-launched apps too (their PATH differs; on
  macOS a bare `python3` there is the developer-tools shim, on Windows the Microsoft Store stub). Setup stores the
  absolute path of the interpreter it runs under on every OS when the option is unset or broken (or a bare name on
  macOS), saved through `claude plugin configure --values-stdin` after the user's yes; a working value is left alone.
  The probe recognises the Windows Store stub (exit 9009, "Microsoft Store") and the macOS shim ("xcode-select",
  "developer tools", `/usr/bin/python3` failing). CI asserts the manifest contract and, with the real CLI
  (`plugin-sim-claude`), the no-`--config` path.
- **Skill names.** Plugin skills are namespaced `plugin:skill`, so `sommelier:recommend` and `sommelier:setup` read as
  what they do; `sommelier:sommelier` would be redundant and `sommelier:ontology` jargon. English trigger phrases
  sit at the front of `description` ("sommelier", "ontology", "set up sommelier", "install the ontology"); phrases in
  other languages come later as a per-language extension, not in the shared skills.
- **Knowledge updates without git** (design-v2 B4; round 6, M3). At most once a day, in a detached background
  process started by SessionStart: read `knowledge/LATEST` over HTTPS from the repo, verify its Ed25519 signature
  against `plugin/release-keys.txt`, refuse a release older (`ts=`) than the installed one (`update
  --allow-downgrade` overrides), download the release asset (a second channel), verify the sha256, extract only
  regular text files under `knowledge/` (no links, no absolute or `..` paths, portable names, UTF-8, size caps), run
  `check` and `eval` with the user's personal layer (eval floors from the installed release), then swap folders (two
  renames, previous kept). A release that fails while the current one passes is held and reported once; messages
  carry no release-supplied text except ASCII-escaped excerpts, and every NOTICE value is reduced to one line of
  ASCII/Hangul (round 6, M4). Staleness counts from the release's own `ts=`, so a frozen mirror shows after 21 days.
  Personal files are never touched. Residual risk: whoever holds the signing key can ship any knowledge (data only:
  entry text is printed as quoted, escaped data; no code runs from a release).
- **Only its own folders** (round 6, M2). Setup refuses a root that already holds `common`, `common.prev`,
  `common.new`, `common.lock` or `state` it did not create; update and uninstall touch only names recorded as
  sommelier's in `.sommelier-install.json` (`owned`), and uninstall removes only this PC's `state/<host>/`.
- **Environment overrides** (round 6, M5). `SOMMELIER_ROOT` and `SOMMELIER_UPDATE_SOURCE` count only when the user's
  own `settings.json` (`$CLAUDE_CONFIG_DIR`, if absolute and outside the project, else `~/.claude`) sets the same value
  in `env`; a project's `.claude/settings.json` cannot redirect the root or the knowledge source. An ignored value is
  named in one NOTICE line and in doctor. Roots from options or env must be absolute. `setup --source S` records S in
  `personal/config.json` (the user's yes), which the daily update then uses.
- **What the user sees.** Session start injects CORE (rules + lookup command), plus at most a few NOTICE lines:
  setup unfinished, knowledge older than 21 days, an update held or failing, a plugin update installed (once) or waiting (weekly at most), weekly
  doctor findings, pending personal proposals (weekly at most), research begun but never finished (once each); at most three
  one-off lines per session, the rest waits for the next one. When a
  session leaves its own gap open, its next prompt gets one reminder line.
- **The answer is for the person, not a list of hits** (CORE, 0.10.3). A blind comparison of 0.10.2 (2026-12: 8 tool-choice requests, 2 runs, 2 judges)
  preferred the answers without the plugin 22 to 6 with 4 ties: answers were built from the entries found, so what the person had or knew dropped out.
  Since then Claude first settles its own advice, uses the lookup to correct and add, offers routes by aim, and says what is evidence and what is not.
- **Install by one pasted request** (README). Claude finds Python, runs the two install commands and follows the setup skill as a file, so no restart is
  needed before setup. `python` keeps no default value: `python` is often missing on macOS and may be the Microsoft Store placeholder
  on Windows, where a bare name is also looked up in the current folder unless Claude Code sets `NoDefaultCurrentDirectoryInExePath`
  (2.1.345 does).
- **Gaps are filled for the user.** Nothing fits a request: the session answers with what it knows, then, when the missing part
  could change the choice, offers the research with its cost in one line; after a yes it saves the result as an `unverified` entry in `personal/` (`research auto` does it
  at once). In a long conversation one subagent does the research. Installs are always asked, with publisher, access and
  main risk named first.
- **Model and effort advice.** The prompt hook and `find` read the end of this session's own transcript (model, effort and
  token counts of the last answer, nothing else; nothing is stored but those three per session) and print one line when
  they changed. Claude proposes a better fitting pick in one line (`advice on`, the default without a setup answer), sets it itself
  (`advice auto`, part of the recommended setup) or says nothing (`advice off`); for subagents it picks both. Automatic switching
  uses the desktop app's own session tools, so elsewhere it falls back to a proposal, and the app may ask for each change.
  Measured 2026-12: an effort change kept the whole cache (4 tokens written again), a model change wrote all 137k tokens
  again, so the model only changes early in a conversation. xhigh, max and Fable are never set by itself. Haiku is, for work that is simple
  from start to end: the cheapest model is also the one that must notice when the work gets harder, so CORE tells it to switch up
  first. Paper test 2026-12: Haiku 5.5 at low and at medium effort judged 14 cases each, all 28 as intended. The effort also goes up by
  itself (to high) before a piece of work that is easy to get wrong. A day of real work had shown no change at all: the rule for going up named
  only the model, and in a long list of work nothing called for a new look at the next item. So with `advice auto` the prompt hook adds one short
  line (about 30 tokens) to each message of the user, also when nothing changed. Work without any message of the user in between still depends on
  Claude keeping to the rule.
- **The plugin updates itself** (`onboard --plugin-update auto|ask`, default auto). Claude Code updates third-party marketplaces only
  when the user turned that on, and the desktop app starts Claude Code with `DISABLE_AUTOUPDATER=1`, which switches it off altogether.
  So the daily background job reads the version on `main` and, when it is newer, runs `claude plugin marketplace update` and
  `claude plugin update` (the claude binary this session runs on, or an absolute PATH folder outside the project). Only a copy installed
  from the public repo is updated; `DISABLE_UPDATES`, `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` and the user's own `DISABLE_AUTOUPDATER` are
  respected. The trust is the same as with Claude Code's own auto-update: whoever can push to `main` ships code to users, so a push
  that raises `version` is a release. Plugin code is not signed, unlike the knowledge.
- **Status shows, setup changes.** `sommelier.py status` prints everything in one call, with the command per setting, so the skill needs no
  further reads; a new setting belongs in `setting_rows`, the setup table and the custom form.
- **Advice to compact before larger work** (`advice compact on|off`, on by default). The prompt hook looks at the size and the time
  of the last answer, which costs no tokens. Counted without the start-up text (instructions, tools, skills: 20k to 150k tokens, different on
  every PC and not shortened by a compaction; read from the session's first answer), from 115k tokens after a break of over an hour (the prompt
  cache has expired), or from 165k otherwise (again after 50k more), it adds one line; Claude then gives the user a `/compact …` command to copy, only when
  the message is typed by the user and starts larger work. Nobody but the user can send `/compact`. Measured 2026-12 on one PC:
  Claude Code compacts idle conversations by itself about 55 minutes after the last answer, but after 23 of 44 long breaks it had not (the PC
  was off, for one); compacting then would have saved about 5% of a Pro 5-hour window each (median, calculated). A hook that holds the prompt back would
  save about 1% more, but it cannot tell a typed prompt from a scheduled one and could stop unattended work, so it never does.
  What follows `/compact` matters a little: of 24 facts the next request needed, the summary kept 20 without and 22.5 with it (two
  conversations, one run each); a text Claude wrote for the case did no better than the fixed one.
  The tested text also asked for rules, open points, decisions and paths; Claude Code's own instructions cover those and no gain showed,
  so only the next request is left. The short text was not measured by itself.
- **Notes that were really used are shared, and clean themselves up** (SCHEMA "Notes"). Sharing is on by default because the
  knowledge base lives from it, so it is asked at setup, and one notice shows the first note
  before anything is posted. It runs `gh` with the user's own sign-in (an absolute PATH folder outside the project; text
  goes through stdin, never a command line), and requests the note's source address once to see that it is public.
  Issues are tips: the weekly job opens the source itself and applies the research standard, so votes or text in an issue
  cannot put anything into the knowledge. Residual risk: the leak scan knows names, paths, addresses and listed terms, not
  meaning; that a note is free of project matters is the session's judgement, and the user sees the notice.
- **News in one line.** After an update the next session says what changed, starting with what the user adopted, chose or
  has installed.
- **Settings are never edited by the plugin.** Hooks come with the plugin (installing it is the consent). The only
  settings write is `claude plugin configure` for the plugin's own options, after the user's yes. The old manual hooks
  of the owner's setup are reported by doctor (read-only) and removed by the owner (docs/migration.md).
- **Uninstall** removes only what setup created (manifest), backs up anything personal it deletes into a zip beside
  the folder, keeps `personal/` unless asked twice, and prints the plugin uninstall commands for the user to run
  afterwards, in a terminal with Claude Code closed.

## Verified documentation facts (read 2026-12-11)
Hooks — https://code.claude.com/docs/en/hooks
- Exec form runs when `args` is present: `command` is resolved on PATH and spawned with no shell (on Windows it must
  be a real executable). Shell form uses sh on macOS/Linux and Git Bash on Windows (PowerShell when Git Bash is
  missing); a per-hook `shell` field exists.
- `${CLAUDE_PLUGIN_ROOT}` is substituted in `command` and `args`; plugin hooks substitute `${user_config.KEY}` in exec
  form only (shell form fails with an error). Hooks get `CLAUDE_PLUGIN_ROOT`, `CLAUDE_PLUGIN_DATA`,
  `CLAUDE_PROJECT_DIR`, `CLAUDE_PLUGIN_OPTION_<KEY>` in the environment.
- Plain stdout of SessionStart and UserPromptSubmit is added as context. SessionStart matcher values: startup,
  resume, clear, compact, fork. A matcher of letters and `|` is an exact list (`Bash|PowerShell` is the docs' own
  example). Default timeout 600 s; `async` exists.
Plugins reference — https://code.claude.com/docs/en/plugins-reference
- `name` is the only required manifest field; `claude-` prefixed names are rejected. A plugin-root CLAUDE.md is not
  loaded (so CORE is injected by the hook). A `bin/` folder makes Cowork/claude.ai refuse the plugin (none here).
- userConfig: type string|number|boolean|directory|file, `title` and `description` required, `default`, `required`,
  `sensitive`; non-sensitive values are stored under `pluginConfigs` in settings.json; each is a /config row.
- `engines` needs Claude Code 2.1.323+ (older versions reject the manifest with "Unrecognized key"): the plugin
  declares `>=2.1.323`.
- `CLAUDE_PLUGIN_DATA` = `~/.claude/plugins/data/<id>/`, deleted on uninstall unless `--keep-data`: the plugin keeps
  nothing there that the user would miss.
- On Windows, substituted paths use forward slashes, except native backslashes in exec-form and PowerShell hooks.
Skills — https://code.claude.com/docs/en/skills
- Plugin skills are `/plugin:skill`; frontmatter `name` replaces the directory name. description + when_to_use are
  cut at 1,536 characters. Substitutions: `${CLAUDE_SKILL_DIR}`, `${CLAUDE_PLUGIN_ROOT}`, `${CLAUDE_PLUGIN_DATA}`,
  `${user_config.KEY}`, `$ARGUMENTS`.
Plugin CLI — https://code.claude.com/docs/en/plugins/cli-reference
- `claude plugin install <p> [-s scope] [--config key=value]`, `uninstall [--keep-data]`, `configure <id>
  [--values-stdin] [--json]` (2.1.285+), `validate <path> [--strict]`, `marketplace add|remove|update`.
Marketplace — https://code.claude.com/docs/en/plugins/marketplace-reference
- Required: `name`, `owner.name`, `plugins[]` with `name` and `source`; relative sources start with `./`; when both
  set `version`, plugin.json wins.

Checked locally with Claude Code 2.1.345 (Windows 11), all with a temporary `CLAUDE_CONFIG_DIR`, HOME and
USERPROFILE (the real `~/.claude` files were hashed before and after: unchanged):
- `claude plugin validate .` and `validate ./plugin --strict`: pass (licence: MIT for the engine, CC BY 4.0 for the
  knowledge; see LICENSE).
- `marketplace add <checkout>`, `install sommelier@sommelier --config python=<path>`, `configure --json` (shows the
  three options), `configure --values-stdin` via `sommelier.py configure`, `uninstall`, `marketplace remove`: all ok.
- `install` without `--config`: "3 userConfig options not yet set (1 required)"; `claude -p` then logs "Hook failed to
  run ... Plugin option python isn't set ... status code 1" for SessionStart and UserPromptSubmit (non-blocking).
- `CLAUDE_CONFIG_DIR` redirects the plugin, marketplace and settings files (the install landed under the temporary
  folder).
Not verified here: macOS and Linux runs (CI runs the same simulation there), the hooks inside a live interactive
session of an installed plugin (the simulation runs them exactly as hooks.json declares them).
