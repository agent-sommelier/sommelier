# sommelier

A shared, weekly-refreshed knowledge base of ways to work with Claude: skills, plugins, MCP servers, built-in
features, models, external tools and working strategies. It comes with a small engine that ranks entries for the task
at hand, so a Claude Code session can pick a skill, tool or approach without reading the whole collection.

Status: preview (0.x). The plugin and signed knowledge releases are public and install as described below; a test installs
the published release on every change.

## Who it is for

- Claude Code users who want a current, checked answer to "which skill, plugin, MCP or approach should I use for this?"
- People who want that answer to respect their own earlier choices, kept on their own machine.

## Three layers

| Layer | Where | Who changes it |
|---|---|---|
| Engine | `plugin/`: the Claude Code plugin `sommelier` (stdlib-only Python in `plugin/scripts/`, hooks, the skills `sommelier:recommend`, `sommelier:setup` and `sommelier:status`, the `CORE.md` template) | Maintainer only, as versioned releases. They install themselves (or ask first, your setting). |
| Shared knowledge | `knowledge/` (entries, tag taxonomy, retrieval evals, research notes, generated `INDEX.md`) | The weekly research job and the maintainer. Data only: no code runs from here. |
| Personal | A folder on your machine (`~/sommelier`; Linux `~/.local/share/sommelier`), never in this repo or the plugin folder: your adoptions, rules, decisions, personal entries and evals, usage logs | Only you. |

Other folders: `docs/` (entry schema, the weekly procedure, the OS matrix, the plugin design and the docs it rests
on, the migration from the manual setup), `tests/` (fresh-user simulation), `.github/workflows/` (CI, releases).

## Install

Needs Claude Code 2.1.323+ and Python 3.9+ (standard library only).

### The easy way: let Claude do it

Paste this into Claude Code (terminal or desktop app). It finds your Python, installs the plugin and sets it up in the same conversation:

```text
Install the Claude Code plugin "sommelier" (https://github.com/agent-sommelier/sommelier) for me and set it up. Ask me before anything not named here.
1. Find Python 3.9 or newer on this computer and note its full path (sys.executable; the Microsoft Store placeholder does not count). If there is none, offer to install it and wait for my answer.
2. Run: claude plugin marketplace add agent-sommelier/sommelier
   Then: claude plugin install sommelier@sommelier --config python="<that full path>"
   ("2 userConfig options not yet set" is normal: they have defaults.) If "claude" is not found, use the program named in the environment variable CLAUDE_CODE_EXECPATH instead.
3. Get the plugin's installPath from: claude plugin list --json
   Read skills/setup/SKILL.md in that folder and do its first-run setup with me.
```

### By hand

The plugin's one required setting is the full path of your Python, so it works however Claude Code is started (an app's PATH
differs from a terminal's). In a terminal:

```
claude plugin marketplace add agent-sommelier/sommelier
# macOS / Linux
claude plugin install sommelier@sommelier --config python="$(command -v python3)"
# Windows (PowerShell; python.org install)
claude plugin install sommelier@sommelier --config python="$(py -c 'import sys;print(sys.executable)')"
# Windows without the py launcher: replace `py` with `python`
```

or inside Claude Code (also the desktop app): `/plugin` → Marketplaces → add `agent-sommelier/sommelier` → install
`sommelier`; the install dialog asks for the Python path (print it with the `-c` one-liners above). Without that
value every hook reports "Plugin option python isn't set" (harmless; nothing is blocked) and the plugin stays off
until it is saved. Then restart Claude Code and say "set up sommelier": the `sommelier:setup` skill checks Python,
shows what it would do, asks one question (recommended settings, where Claude does as much as possible by itself, or custom settings,
where you decide every option), then downloads the knowledge and runs a health check. Nothing is written before your yes. Installing the plugin is consent to its three hooks
(session start, prompt hints, read logging). Knowledge and plugin updates arrive by themselves at most
once a day; a new plugin version loads in the next session. Say "ask me before plugin updates" to decide each time, or turn off
Claude Code's own updates (`DISABLE_UPDATES=1`), which the plugin respects.

| Skill | What it does | Say |
|---|---|---|
| `sommelier:recommend` | finds and compares what fits a task, remembers your choice, researches what is unknown | "which tool should I use for a landing page?" |
| `sommelier:setup` | installs, changes settings, diagnoses, updates, backs up, removes | "set up sommelier", "turn sharing off" |
| `sommelier:status` | shows versions, every setting and what is saved; changes nothing | "show my sommelier settings" |

Remove: say "remove sommelier" (removes what setup created, backs up first, keeps your personal folder), then close
Claude Code and run `claude plugin uninstall sommelier@sommelier` and `claude plugin marketplace remove sommelier`.

### Without GitHub

Git and a GitHub account are optional. Download the zip of this repo (Code → Download ZIP, no account needed), unzip
it, then `claude plugin marketplace add <unzipped folder>` and install as above. Knowledge updates are plain HTTPS
downloads of public release files. Back up your personal folder with any folder sync if you want it on several
machines (or let setup make it a private GitHub repo, if you have an account).

### Manual lookup (no plugin)

```
python plugin/scripts/onto.py needs                                  # what people want to get done (python3 on macOS / Linux)
python plugin/scripts/onto.py find --needs design-ui,marketing-copy landing page
```

The engine finds `knowledge/` next to `plugin/`; set `ONTOLOGY_ROOT` to point it elsewhere and `ONTOLOGY_NO_LOG=1` to
turn off the small local lookup log.

## Weekly research

First `intake.yml` collects, without a model, the notes users shared, the sources that changed and the repositories that
moved or are gone. Then a scheduled cloud task researches by one written standard
(`plugin/skills/recommend/reference/research-standard.md`) and pushes only a `weekly/<date>` branch. The GitHub workflow
`merge-weekly.yml` checks that branch with main's own validator (allowlisted `knowledge/` paths only, size caps,
injection tripwires, check, index, eval, leak scan) and fast-forwards main only if everything passes; a held branch is
reported in an issue. What became of each shared note is in `knowledge/reviews.txt`. Engine code never changes through that path, and every knowledge release still needs the
maintainer's approval. Procedure and routine prompt: `docs/MAINTENANCE.md`.

## Privacy

This repo holds no personal data: no names, e-mail addresses, host names, local paths, session ids, usage logs,
inventories or personal decisions. It was created as a fresh export with no history, and the export fails if its leak
scan finds any such trace. Your choices, rules, decisions and logs stay on your machine unless you sync them somewhere.

Sharing is on by default and easy to turn off. When Claude researched something for you and it was really used, a short
form (name, one-line description, uses, one or two source addresses, result, and a code made from the source address) is
posted as a public GitHub issue under your GitHub name, or a thumbs-up is added to the issue that exists. Before that your
PC opens those source pages once, without any login, to see that they are public. Never included: your request, your files, your project. You are told before
the first one and see its text; at most 3 a week; it needs the `gh` tool signed in, without it nothing is posted. In
return, what holds up is checked and shared with everyone, so the same work is not researched again and again (about
10,000 to 30,000 tokens each time). Say "stop sharing" (or `share off`); you get the shared knowledge either way.

## Development

```
python -P plugin/scripts/onto.py selftest   # network-free: check, eval, hook round trip, export + leak scan
python -P plugin/scripts/onto.py check      # entries, links, taxonomy
python -P plugin/scripts/onto.py index      # rebuild knowledge/INDEX.md (unchanged entries leave it as is)
python -P plugin/scripts/onto.py eval       # retrieval quality gate (main and held-out sets)
python tests/notes_test.py                  # saved notes, sharing, clean-up (no network, nothing is posted)
python tests/fresh_user_sim.py              # plugin: setup, hooks, find, update, uninstall in a throwaway HOME
claude plugin validate .                    # marketplace + plugin manifests
```

Use `python3` instead of `python` on macOS and Linux. CI runs the same commands on Windows, macOS and Linux (`-P` needs
Python 3.11+ for these maintainer commands; the plugin itself runs with `-I` on 3.9+).

## License

The knowledge (`knowledge/`: entries, taxonomy, evals, research notes) and the documentation in `docs/` are licensed
under [CC BY 4.0](knowledge/LICENSE); the engine (`plugin/`, `tests/`, `.github/workflows/`) under the
[MIT License](LICENSE). Copyright 2026 agent-sommelier contributors.

Entries name third-party products, people's projects and links as facts with attribution (their source URL); those
names and the linked works belong to their owners and are not covered by this licence. Notes derived from videos
(`knowledge/research/videos/`) are the project's own summaries with a link to the video, not transcripts.

## Troubleshooting

- A hook error such as `Plugin option "python" isn't set` at session start or on every message means the Python path
  was not given at install. Nothing is blocked. Say "set up sommelier": Claude finds the path and saves it (after
  your yes); the error goes away after a restart. You can also enter it yourself: `/plugin` → sommelier → Configure.
- Finding the full Python path: Windows (PowerShell or Command Prompt) `py -c "import sys;print(sys.executable)"`
  (e.g. `C:\Users\<name>\AppData\Local\Programs\Python\Python312\python.exe`; without `py`, use `python -c ...`);
  macOS / Linux `python3 -c "import sys;print(sys.executable)"` (e.g. `/usr/local/bin/python3`). On Windows, tick
  "Add python.exe to PATH" in the python.org installer. If macOS offers to install developer tools, install Python
  from python.org instead and check again.

### For Claude: install procedure (the user said "set up sommelier" / "install the ontology")

- Plugin not installed yet (no `/sommelier:setup` skill): find the absolute Python path with the commands above, show
  the install command from "Install" with that path, then run it after the user's yes or let the user run it. Never
  pass a bare `python3`/`python` (Windows may resolve the Microsoft Store stub, a macOS app the developer-tools
  shim). No `claude` command (desktop app): give the `/plugin` steps instead. Say that a restart is needed afterwards.
- Plugin installed: follow the `sommelier:setup` skill (look → recommended or custom → setup, onboarding and
  doctor in one run). Never edit the `~/.claude` settings files directly.
