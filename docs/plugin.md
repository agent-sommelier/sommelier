# The sommelier plugin: layout, design choices, and the documentation they rest on

## Layout
```
.claude-plugin/marketplace.json     marketplace "sommelier" (owner agent-sommelier), one plugin: source ./plugin
plugin/.claude-plugin/plugin.json   name, version, engines, network hosts, userConfig: python, root, hints
plugin/hooks/hooks.json             SessionStart, UserPromptSubmit, PostToolUse (matcher Read|Grep|Glob|Skill|Bash|PowerShell)
plugin/skills/recommend/            /sommelier:recommend  (lookup, compare, record choices, choice mode)
plugin/skills/setup/                /sommelier:setup      (install flow, doctor, update, uninstall)
plugin/CORE.md                      template injected at session start (rules block + this PC's lookup command)
plugin/scripts/sommelier.py         plugin layer: hooks, setup, onboarding, doctor, update, uninstall, pack-knowledge
plugin/scripts/onto.py              the engine (find, check, eval, ...), unchanged CLI
knowledge/LATEST                    "<tag> <sha256> engine=<version>" of the current knowledge release (release.yml)
tests/fresh_user_sim.py             fresh-user simulation in a throwaway HOME (CI: Windows, macOS, Linux, Python 3.9)
```

Personal folder (`root`; default `~/sommelier` on Windows and macOS, `$XDG_DATA_HOME/sommelier` or
`~/.local/share/sommelier` on Linux; never inside the plugin folder, which Claude Code replaces on update):
`personal/` (the user's choices, rules, decisions, entries, evals, proposals, config.json), `common/` (the current
knowledge release; `common.prev/` the one before), `common.lock`, `logs/` (usage log, inventory), `state/<host>/`,
`.sommelier-install.json` (what setup created, for uninstall), `.gitignore` lines for everything but `personal/`.

## Design choices
- **One interpreter, no shell, every OS.** All three hooks are exec form: `"command": "${user_config.python}"`,
  `"args": ["-I", "${CLAUDE_PLUGIN_ROOT}/scripts/sommelier.py", "hook", "<event>"]`. No bash, no PowerShell, no
  quoting differences. `-I` (isolated mode, Python 3.4+) instead of `-P` (3.11+): the plugin needs Python 3.9+.
- **Interpreter option.** `python` defaults to `python3` (macOS, Linux). On Windows `python3` is usually the
  Microsoft Store stub (an App Execution Alias that prints "Python was not found" and exits 9009; verified on this
  machine), so setup checks every candidate (`python3`, `python`, `py -3`, the running interpreter), rejects the
  stub and recommends an absolute path, which it saves through `claude plugin configure --values-stdin` after the
  user's yes (or the user sets it in /plugin → sommelier → Configure). The README's Windows install line passes
  `--config python=py` (the python.org launcher; `py -I <script>` verified), so the first session already works.
  A Windows user who installs from the /plugin menu without it gets a failing hook (the stub exits non-zero with
  "Python was not found ...": exit 49 under Git Bash here, 9009 in cmd) until setup or Configure sets the value.
  userConfig has no per-OS default, so this is the one OS difference left (decision for the owner: accept it, or
  ship a shell shim, which exec form was chosen to avoid).
- **Skill names.** Plugin skills are namespaced `plugin:skill`, so `sommelier:recommend` and `sommelier:setup` read as
  what they do; `sommelier:sommelier` would be redundant and `sommelier:ontology` jargon. Korean trigger phrases sit
  at the front of `description` (온톨로지, 소믈리에, 온톨로지 설치해줘, sommelier 설치).
- **Knowledge updates without git** (design-v2 B4). At most once a day, in a detached background process started by
  SessionStart: read `knowledge/LATEST` over HTTPS, download the release asset, verify the sha256, extract only
  regular text files under `knowledge/` (no links, no absolute or `..` paths, portable names, UTF-8, size caps), run
  `check` and `eval` with the user's personal layer, then swap folders atomically (two renames, previous kept). A
  release that fails while the current one passes is held and reported once. Personal files are never touched.
- **What the user sees.** Session start injects CORE (rules + lookup command), plus at most a few NOTICE lines:
  setup unfinished, knowledge older than 21 days, an update held or failing, a newer engine (weekly at most), weekly
  doctor findings, pending personal proposals (daily at most).
- **Settings are never edited by the plugin.** Hooks come with the plugin (installing it is the consent). The only
  settings write is `claude plugin configure` for the plugin's own options, after the user's yes. The old manual hooks
  of the owner's setup are reported by doctor (read-only) and removed by the owner (docs/migration.md).
- **Uninstall** removes only what setup created (manifest), backs up anything personal it deletes into a zip beside
  the folder, keeps `personal/` unless asked twice, and prints the plugin uninstall commands for the user to run.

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
- `claude plugin validate .` and `validate ./plugin --strict`: pass. Advisory only: no LICENSE (the plugin directory
  listing requires one; licence not decided yet) and no icon.
- `marketplace add <checkout>`, `install sommelier@sommelier --config python=<path>`, `configure --json` (shows the
  three options), `configure --values-stdin` via `sommelier.py configure`, `uninstall`, `marketplace remove`: all ok.
- `CLAUDE_CONFIG_DIR` redirects the plugin, marketplace and settings files (the install landed under the temporary
  folder).
Not verified here: macOS and Linux runs (CI runs the same simulation there), the hooks inside a live interactive
session of an installed plugin (the simulation runs them exactly as hooks.json declares them).
