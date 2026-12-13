"""sommelier plugin layer (design-v2 B3, B4, B6, B9-B11): hooks, setup, doctor, knowledge update, uninstall.

Loaded by sommelier.py. The ranking engine itself is onto_lib.py (shared with the flat layout); this file only maps the
plugin's folders onto it and adds what a plugin user needs. Standard library only, Python 3.9+, same code on Windows,
macOS and Linux (no shell, no git, no bash; paths via os.path; every file is UTF-8 with LF).

Personal root (userConfig `root`, else a per-OS default; never inside the plugin folder, which updates replace):
  <root>/common/          the extracted knowledge release (entries/, taxonomy.yaml, evals/, INDEX.md); replaced as a
                          whole by `update`; the previous one is kept as common.prev/ for rollback
  <root>/common.lock      {"release", "sha256", "fetched_at", "source", "engine"}
  <root>/personal/        the user's layer: config.json, choices.yaml, rules/, decisions/, entries/, evals/,
                          taxonomy.yaml, proposals/, gaps.json, notes.json, archive/, prefs.json (never touched by update; uninstall keeps it)
  <root>/logs/            <host>.jsonl usage log, inventory/<host>.md (local, gitignored)
  <root>/state/<host>/    per-PC hook state: session snapshots, corpus cache, maint.json (gitignored)
  <root>/.sommelier-install.json   what setup created (uninstall removes only that)

Commands (all accept `--root <dir>` first; the hooks read the root from CLAUDE_PLUGIN_OPTION_ROOT):
  hook session-start|prompt|tool     the plugin's SessionStart / UserPromptSubmit / PostToolUse hooks (never fail)
  find|mode|adopt|check|eval|stats|coverage ...   the engine's commands on <root>/common + <root>/personal
  needs|gap|learn|research|used|share|notes|tidy  lookup by need; researched notes: saving, use, sharing, clean-up
  setup [--check] [--dry-run] [--offline] [--source S] [--tarball F --sha256 H] [--python P] [--use-existing]
  onboard --work a,b --language en --hints on|off --install-reminder on|off --github yes|no --share on|off
          [--rule language]
  configure [--python P] [--root R] [--dry-run]    save plugin options through `claude plugin configure` (after a yes)
  status                             versions, every setting, what is stored, what needs attention (read-only)
  doctor [--python P]                read-only health check
  update [--source S] [--tarball F --sha256 H [--tag T]] [--force] [--allow-downgrade]   fetch, verify (Ed25519
                                     signature of LATEST, sha256, no downgrade) and swap the knowledge release
  update --plugin                    install a newer plugin version now, through `claude plugin update`
  uninstall [--yes] [--purge-logs] [--delete-personal <root path again>]   dry run unless --yes; backup first
  pack-knowledge <outdir> [--from <knowledge dir>] [--tag T] [--sign-key F | --sign-key-env NAME]
                                     build knowledge.tar.gz + signed LATEST (release.yml, tests)
  release-keygen <secret key file>   new Ed25519 release key (maintainer; keep the file offline)
  sign-latest <LATEST> --sign-key F | --sign-key-env NAME    add the signature line to an unsigned LATEST
  paths | core                       print the resolved paths (JSON) | the CORE text the SessionStart hook injects
Environment: SOMMELIER_ROOT and SOMMELIER_UPDATE_SOURCE are honoured only when the user's own settings file
($CLAUDE_CONFIG_DIR or ~/.claude)/settings.json sets the same value in its `env` block (a project's settings could
otherwise redirect them); SOMMELIER_FOREGROUND=1 (session start runs its daily maintenance in the foreground; tests),
ONTOLOGY_HOST (host name).
"""
import json
import os
import re
import sys
import time

PLUGIN_ID = "sommelier@sommelier"
MARKETPLACE = "sommelier"
COMMON_REPO = "agent-sommelier/sommelier"
DEFAULT_SOURCE = "github:" + COMMON_REPO
PLUGIN_JSON_URL = f"https://raw.githubusercontent.com/{COMMON_REPO}/main/plugin/.claude-plugin/plugin.json"
SKILL_RECOMMEND, SKILL_SETUP, SKILL_STATUS = "sommelier:recommend", "sommelier:setup", "sommelier:status"
SCRIPTS = os.path.dirname(os.path.abspath(__file__))
PLUGIN_DIR = os.path.dirname(SCRIPTS)
ONTO_PY = os.path.join(SCRIPTS, "onto.py")
SELF_PY = os.path.join(SCRIPTS, "sommelier.py")
MIN_PY = (3, 9)
MIN_CLAUDE = (2, 1, 323)            # `engines` in plugin.json (docs: requires Claude Code v2.1.323 or later)
UPDATE_EVERY = 20 * 3600            # knowledge check at most once a day (a little less, so a daily start catches it)
INVENTORY_EVERY = 86400
ENGINE_EVERY = 20 * 3600            # plugin version check, at most once a day
NOTES_EVERY = 20 * 3600             # saved notes: clean-up and sharing, at most once a day
DOCTOR_EVERY = 7 * 86400            # background usage findings at most once a week
STALE_DAYS = 21                     # a release older than this is a NOTICE in every session
LOCK_STALE = 15 * 60
MAX_DOWNLOAD = 30 * 1024 * 1024
MAX_FILE = 2 * 1024 * 1024
MAX_TOTAL = 40 * 1024 * 1024
MAX_FILES = 5000
TEXT_EXT = (".md", ".yaml", ".yml", ".txt", ".json")
TEXT_NAMES = ("LICENSE",)                  # extension-less text files a knowledge release may carry
# names in the root that sommelier writes; a folder or file of the user's with one of these names is never touched
# (security review round 6, M2): setup refuses the root until the user renames it
OWNED_NAMES = ("common", "common.prev", "common.new", "common.lock", "state")
RELEASE_KEYS = "release-keys.txt"          # pinned Ed25519 public keys (plugin folder), one `ed25519 <hex>` per line
_TAG = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,63}")
_SHA = re.compile(r"[0-9a-f]{64}")
_WIN_RESERVED = re.compile(r"(?i)^(?:con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\..*)?$")
GITIGNORE_LINES = ("common/", "common.prev/", "common.new/", "common.lock", "logs/", "state/", "*.tmp")
WORK_DOMAINS = ("planning", "design", "architecture", "coding", "backend-devops", "ai-app", "video-parsing",
                "video-production", "sns", "data", "docs-slides", "automation", "research", "korean", "cost-usage",
                "security", "knowledge", "productivity", "claude-setup")
LANG_NAMES = {"ar": "Arabic", "bg": "Bulgarian", "bn": "Bengali", "ca": "Catalan", "cs": "Czech", "da": "Danish",
              "de": "German", "el": "Greek", "en": "English", "es": "Spanish", "et": "Estonian", "fa": "Persian",
              "fi": "Finnish", "fr": "French", "he": "Hebrew", "hi": "Hindi", "hr": "Croatian", "hu": "Hungarian",
              "id": "Indonesian", "it": "Italian", "ja": "Japanese", "ko": "Korean", "lt": "Lithuanian", "lv": "Latvian",
              "ms": "Malay", "nb": "Norwegian", "nl": "Dutch", "no": "Norwegian", "pl": "Polish", "pt": "Portuguese",
              "ro": "Romanian", "ru": "Russian", "sk": "Slovak", "sl": "Slovenian", "sr": "Serbian", "sv": "Swedish",
              "ta": "Tamil", "th": "Thai", "tl": "Filipino", "tr": "Turkish", "uk": "Ukrainian", "ur": "Urdu",
              "vi": "Vietnamese", "zh": "Chinese"}


def lang_name(code):
    """`de` -> German, `pt-BR` -> Portuguese (pt-BR); an unknown code says that it is one."""
    code = str(code)
    name = LANG_NAMES.get(code.lower().split("-")[0])
    if not name:
        return f"the language with the code {code}"
    return f"{name} ({code})" if "-" in code else name


# ---------------------------------------------------------------- small helpers
def fwd(p):
    return str(p).replace("\\", "/")


def _q(p):
    """A path for a command line shown to the model: forward slashes, quoted when it has spaces or shell chars."""
    s = fwd(p)
    return f'"{s}"' if re.search(r"[\s'\"&();|<>$`]", s) else s


def _read_json(path, default):
    try:
        with open(path, encoding="utf-8-sig") as fh:
            v = json.load(fh)
        return v if isinstance(v, type(default)) else default
    except (OSError, ValueError):
        return default


def _write_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    os.replace(tmp, path)


def _write_text(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


def _vtuple(s):
    return tuple(int(x) for x in re.findall(r"\d+", str(s or ""))[:3]) or (0,)


def _ascii(text, n=80):
    """Outside text (tar member names, LATEST fields, exception text) for stored messages: one line, ASCII only
    (round 6, M4: a tar member name with a newline injected whole NOTICE lines)."""
    t = str(text).encode("ascii", "backslashreplace").decode("ascii")
    t = re.sub(r"[\x00-\x1f\x7f]", "?", t)
    return t if len(t) <= n else t[:n - 3] + "..."


def _inside(path, base):
    try:
        path, base = os.path.normcase(os.path.abspath(path)), os.path.normcase(os.path.abspath(base))
        return os.path.commonpath([path, base]) == base
    except ValueError:                           # other drive
        return False


def user_settings_path():
    """The user's own settings.json: $CLAUDE_CONFIG_DIR (only if absolute and not inside the current project) or
    ~/.claude."""
    cfg = (os.environ.get("CLAUDE_CONFIG_DIR") or "").strip()
    project = [p for p in (os.environ.get("CLAUDE_PROJECT_DIR"), os.getcwd()) if p]
    if cfg and os.path.isabs(cfg) and not any(_inside(cfg, p) for p in project):
        return os.path.join(cfg, "settings.json")
    return os.path.join(os.path.expanduser("~"), ".claude", "settings.json")


IGNORED_ENV = []


def trusted_env(name):
    """An environment override honoured only when the user's own settings.json `env` block sets the same value
    (security review round 6, M5: a repository's .claude/settings.json `env` reaches the hooks too). An ignored value
    is remembered for one notice line (never printed)."""
    v = (os.environ.get(name) or "").strip()
    if not v:
        return ""
    env = _read_json(user_settings_path(), {}).get("env")
    if isinstance(env, dict) and str(env.get(name) or "").strip() == v:
        return v
    if name not in IGNORED_ENV:
        IGNORED_ENV.append(name)
    return ""


def plugin_version():
    return _read_json(os.path.join(PLUGIN_DIR, ".claude-plugin", "plugin.json"), {}).get("version", "0")


def host():
    """Same rule as onto_lib.host(): ONTOLOGY_HOST > COMPUTERNAME > network name without domain."""
    h = os.environ.get("ONTOLOGY_HOST") or os.environ.get("COMPUTERNAME")
    if not h:
        import platform
        h = (platform.node() or "local").split(".")[0]
    return re.sub(r"[^A-Za-z0-9_-]", "-", h)[:64] or "local"


def option(name):
    """A plugin userConfig value as Claude Code exports it to hooks (CLAUDE_PLUGIN_OPTION_<KEY>); an unsubstituted
    `${user_config.x}` placeholder counts as unset."""
    v = (os.environ.get("CLAUDE_PLUGIN_OPTION_" + name.upper()) or "").strip()
    return "" if v.startswith("${") else v


def saved_option(name):
    """The plugin option, else the value saved in the user's own settings file: a command Claude runs in its shell does
    not get CLAUDE_PLUGIN_OPTION_* (only hooks do)."""
    v = option(name)
    if not v:
        conf = _read_json(user_settings_path(), {}).get("pluginConfigs")
        conf = conf.get(PLUGIN_ID) if isinstance(conf, dict) else None
        opts = conf.get("options") if isinstance(conf, dict) else None
        v = opts.get(name) if isinstance(opts, dict) else ""
    return v.strip() if isinstance(v, str) else ""


def python_setting(a):
    """The python the hooks use: --python, else the saved option."""
    return (a.get("--python") or "").strip() or saved_option("python")


def default_root():
    """Per-OS default for the personal root: ~/sommelier on Windows and macOS (a visible folder the user can open and
    back up), $XDG_DATA_HOME/sommelier (default ~/.local/share/sommelier) on Linux."""
    h = os.path.expanduser("~")
    if sys.platform.startswith("linux"):
        return os.path.join(os.environ.get("XDG_DATA_HOME") or os.path.join(h, ".local", "share"), "sommelier")
    return os.path.join(h, "sommelier")


def resolve_root(arg=None):
    """(root, source): --root > plugin option `root` > SOMMELIER_ROOT (only as set in the user's own settings) > the
    per-OS default. Only the explicit --root may be relative (to the current folder); the others must be absolute,
    so nothing resolves against a project the session happens to run in."""
    for src, v in (("--root", arg), ("plugin option", option("root")), ("SOMMELIER_ROOT", trusted_env("SOMMELIER_ROOT"))):
        v = os.path.expanduser((v or "").strip())
        if v and not v.startswith("${") and (src == "--root" or os.path.isabs(v)):
            return os.path.abspath(v), src
    return default_root(), "default"


class Paths:
    def __init__(self, root):
        self.root = root
        self.common = os.path.join(root, "common")
        self.prev = os.path.join(root, "common.prev")
        self.new = os.path.join(root, "common.new")
        self.lock = os.path.join(root, "common.lock")
        self.personal = os.path.join(root, "personal")
        self.logs = os.path.join(root, "logs")
        self.state = os.path.join(root, "state", host())
        self.manifest = os.path.join(root, ".sommelier-install.json")
        self.maint = os.path.join(self.state, "maint.json")
        self.config = os.path.join(self.personal, "config.json")


def engine_env(P, common=None):
    return {"ONTOLOGY_ROOT": common or P.common, "ONTOLOGY_PERSONAL": P.personal, "ONTOLOGY_STATE": P.state,
            "ONTOLOGY_USAGE_DIR": P.logs, "ONTOLOGY_INVENTORY_DIR": os.path.join(P.logs, "inventory"),
            "ONTOLOGY_SKILL_REF": SKILL_RECOMMEND}


_ENGINE = []


def engine(P):
    """onto_lib loaded in this process with the plugin layout (it reads its folders from the environment at import)."""
    if _ENGINE:
        return _ENGINE[0]
    os.environ.update(engine_env(P))
    os.environ.pop("ONTOLOGY_NO_PERSONAL", None)
    import importlib.util
    spec = importlib.util.spec_from_file_location("onto_lib", os.path.join(SCRIPTS, "onto_lib.py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules["onto_lib"] = mod
    dwb, sys.dont_write_bytecode = sys.dont_write_bytecode, False
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = dwb
    _ENGINE.append(mod)
    return mod


def run_child(P, args, common=None, extra=None, timeout=600, stdin=""):
    """The engine (onto.py) as a child process on the plugin layout: (exit code, output)."""
    import subprocess
    env = dict(os.environ)
    env.update(engine_env(P, common))
    env["ONTOLOGY_NO_LOG"] = "1"
    env.pop("ONTOLOGY_NO_PERSONAL", None)
    env.update(extra or {})
    try:
        p = subprocess.run([sys.executable, "-I", ONTO_PY] + [str(a) for a in args], input=stdin,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", env=env,
                           timeout=timeout, cwd=P.root if os.path.isdir(P.root) else None)
        return p.returncode, p.stdout + p.stderr
    except Exception as e:                       # timeout, missing interpreter: report, never raise
        return 99, f"{type(e).__name__}: {e}"


def config(P):
    return _read_json(P.config, {})


class Lock:
    """Cross-platform lock file (O_CREAT|O_EXCL) holding pid and time; a lock older than LOCK_STALE is taken over."""

    def __init__(self, P, name):
        self.path = os.path.join(P.state, name + ".lock")
        self.held = False

    def __enter__(self):
        os.makedirs(os.path.dirname(self.path), exist_ok=True)
        for _ in range(2):
            try:
                fd = os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                with os.fdopen(fd, "w", encoding="utf-8") as fh:
                    fh.write(f"{os.getpid()} {int(time.time())}\n")
                self.held = True
                return self
            except FileExistsError:
                try:
                    if time.time() - os.path.getmtime(self.path) > LOCK_STALE:
                        os.remove(self.path)
                        continue
                except OSError:
                    pass
                return self
        return self

    def __exit__(self, *exc):
        if self.held:
            try:
                os.remove(self.path)
            except OSError:
                pass


# ---------------------------------------------------------------- hooks
def _hook_input():
    try:
        return json.loads(sys.stdin.read() or "{}")
    except Exception:
        return {}


def _with_stdin(data, fn):
    import io
    old = sys.stdin
    sys.stdin = io.StringIO(json.dumps(data))
    try:
        return fn()
    finally:
        sys.stdin = old


def hints_on(P):
    if option("hints").lower() in ("false", "0", "no", "off"):
        return False
    return config(P).get("hints", True) is not False


def recover(P):
    """A crash between the two renames of a swap leaves no common/: put the previous release back."""
    if not os.path.isdir(P.common) and os.path.isdir(P.prev):
        try:
            os.replace(P.prev, P.common)
        except OSError:
            pass


def lookup_command(P):
    return f"{_q(sys.executable)} {_q(SELF_PY)} --root {_q(P.root)}"


# CORE's paragraph about a pick that does not fit, when the user chose `advice auto`
ADVICE_AUTO = """**Automatic switching is ON**: the user chose it at setup, a standing request. Judge from the first message on and whatever the
topic: how hard is the work, how easily is a mistake seen, and how much more of the same is likely (they said so, or the task has many steps;
a second such request in a row counts as 6 more to come, also after a proposal they did not answer).
- Sure that another pick fits, and about 6 or more steps of it lie ahead: change it yourself before going on.
- Not sure, or one quick request that a smaller pick would do as well: do it, then propose the pick in one line (propose only once per kind of work; after a no, leave it).
- It fits, or it is one quick request in the middle of other work: say nothing.
- How: `mcp__ccd_session_mgmt__set_session_effort` (`effort`) and `mcp__ccd_session_mgmt__set_session_model` (`model`: an id; a wrong
  one returns the list), both with `session_id` `self`. Desktop app only; deferred: load them with ToolSearch.
- Effort (low, medium, high) first: it keeps the cache. A model change reads everything again, the start-up text too.
- Down to Haiku (effort medium): ALL the work likely ahead is simple and easy to check; over about 100k tokens in all only for 15 steps or more.
  A simple part of harder work goes to a Haiku subagent instead.
- Down to Sonnet: well-described work of about 40 steps or more, or that reads or writes a lot and has just begun.
- Effort up to high, however short: BEFORE a piece of work that is easy to get wrong, on the same model. The level suited the piece before; that
  says nothing about this one. Not for work that is only long: publishing, running checks, filling in a template, a change whose slip is seen at once.
- Effort back to medium: the hard piece is done and about 6 or more ordinary steps follow.
- Model up, whatever the length: before anything harder than the model now set is for (on Haiku: code, a decision, advice, a review, text others will read)
  switch up FIRST. Going back to a model used within the hour is cheap, so a wrong guess costs little.
- Say each change in one line with its reason.
- Only propose, in one line, and go on (a yes is enough to set it): xhigh, then max or Fable; anything else than the level the user set or named for this work
  (once, when it clearly does not fit what they ask, and do the work meanwhile; a level set during earlier, other work does not bind the next
  piece, words like "stay on it" or "today" do); any change when the tools are missing, refused or declined (then call neither again in this session).
"""


def render_core(P, E=None):
    """CORE.md with the user's always-on rules and the lookup command for this PC (design-v2 A7: about 1 KB)."""
    try:
        t = open(os.path.join(PLUGIN_DIR, "CORE.md"), encoding="utf-8").read()
    except OSError:
        return ""
    rules = []
    rdir = os.path.join(P.personal, "rules")
    if os.path.isdir(rdir):
        parse = (E or engine(P)).parse_frontmatter
        for f in sorted(os.listdir(rdir)):
            if f.endswith(".md"):
                try:
                    fm = parse(open(os.path.join(rdir, f), encoding="utf-8").read()) or {}
                except OSError:
                    continue
                if fm.get("type") == "rule" and fm.get("always") == "yes" and fm.get("status") == "active":
                    rules.append(f"- [{fm.get('id')}] {fm.get('summary', '')}")
    block = "\n".join(rules) or "- (none yet)"
    t = re.sub(r"<!-- BEGIN RULES -->\n.*?\n<!-- END RULES -->", lambda m: block, t, flags=re.S)
    advice = _read_json(os.path.join(P.personal, "prefs.json"), {}).get("advice")
    if advice == "off":
        t = re.sub(r"(?ms)^## Model and effort\n.*?(?=^## |^You are a subagent)", "", t)
    elif advice == "auto":
        t = re.sub(r"(?ms)^It does not fit: propose .*?(?=^Subagents, )", lambda m: ADVICE_AUTO, t)
    cmd = lookup_command(P)
    t = re.sub(r"python \S+?/scripts/onto\.py", lambda m: cmd, t)
    t = re.sub(r"^(# sommelier — CORE) \([^)\n]*\)", r"\1", t, count=1)
    extra = [f"Lookup command above is this PC's (Bash; in PowerShell put `& ` in front when it starts with a quote). "
             f"Hint paths are relative: `entries/…` under {fwd(P.common)}/, `personal/…` (rules/, decisions/, entries/, "
             f"choices.yaml, proposals/) under {fwd(P.root)}/."]
    if config(P).get("install_reminder", True) is not False:
        extra.append("Before installing any skill, plugin, MCP server or package, run the lookup first and tell the "
                     f"user in one line in {user_language(P)} if the knowledge base already covers that need.")
    return t.rstrip() + "\n" + "\n".join(extra) + "\n"


def _proposals_pending(P):
    d = os.path.join(P.personal, "proposals")
    out = []
    if os.path.isdir(d):
        for f in sorted(os.listdir(d)):
            if f.endswith(".md"):
                try:
                    if re.search(r"(?m)^status: pending\s*$", open(os.path.join(d, f), encoding="utf-8").read()):
                        out.append(f[:-3])
                except OSError:
                    pass
    return out


def open_gaps(P):
    """Gaps in personal/gaps.json that were recorded and neither researched nor closed."""
    g = _read_json(os.path.join(P.personal, "gaps.json"), {})
    g = g.get("gaps") if isinstance(g, dict) else None
    return [x for x in (g if isinstance(g, list) else []) if isinstance(x, dict) and x.get("status") == "open"
            and isinstance(x.get("id"), str) and isinstance(x.get("topic"), str)]


NOTICE_MAX = 3                  # one-off lines per session; what is left over comes at the next session
PROPOSALS_EVERY = 7 * 86400


def collect_notices(P, consume):
    """NOTICE lines for this session. Blocking problems repeat every session; one-off news is consumed only by a
    session the user opens (startup/resume), not by compaction or /clear."""
    now = time.time()
    out = []
    clean = engine(P).safe_text                 # every stored value: one line, ASCII/Hangul only (round 6, M4)
    lock = _read_json(P.lock, {})
    st = _read_json(P.maint, {})
    changed = False
    born = float(lock.get("release_ts") or lock.get("fetched_at") or 0)   # the release's own date, not the download's
    age = (now - born) / 86400 if lock else None
    if age is not None and age > STALE_DAYS:
        out.append(f"- The knowledge release {clean(lock.get('release'), 40)} is {int(age)} days old (updates keep "
                   f"failing or the PC is offline). If the user wants, diagnose with the `{SKILL_SETUP}` skill.")
    for name in IGNORED_ENV:
        out.append(f"- The environment variable {name} is set but not in the user settings file's env, so it was "
                   "ignored (project settings cannot change it). Mention it in one line only.")
    up = st.get("update") or {}
    if up.get("status") in ("fail", "hold") and not up.get("shown"):
        out.append(f"- The knowledge update was not applied: {clean(up.get('msg', ''), 160)} (keeping the current "
                   f"release {clean(lock.get('release', 'none'), 40)}). Mention it in one line.")
        if consume:
            up["shown"], changed = True, True
    if up.get("status") == "ok" and not up.get("shown") and len(out) < NOTICE_MAX:
        line = news_line(up.get("release", ""), up.get("news"), clean)
        if line:
            out.append(line)
        if consume:
            up["shown"], changed = True, True
    kept = (st.get("notes") or {}).get("lines") or []
    if kept and len(out) < NOTICE_MAX:
        out.append("- Your saved notes: " + "; ".join(clean(x, 300) for x in kept[:4]) + ". Mention it in one line.")
        if consume:
            st["notes"], changed = {}, True
    try:
        if len(out) < NOTICE_MAX:
            out += share_notices(P, consume)
    except Exception:                           # the other notices and the daily update must not depend on it
        pass
    eng = st.get("engine") or {}
    latest = eng.get("latest")
    done = eng.get("updated") if isinstance(eng.get("updated"), dict) else {}
    if done.get("to") and not done.get("shown") and _vtuple(plugin_version()) >= _vtuple(done["to"]) and len(out) < NOTICE_MAX:
        out.append(f"- The sommelier plugin updated itself from v{clean(done.get('from'), 20)} to v{clean(done['to'], 20)} (it does so "
                   "by itself; \"ask me before plugin updates\" changes that). Mention it in one line.")
        if consume:
            done["shown"], changed = True, True
    waiting = done.get("to") and latest and _vtuple(done["to"]) >= _vtuple(latest)      # on disk, loads by itself
    if latest and not waiting and _vtuple(latest) > _vtuple(plugin_version()) \
            and now - float(eng.get("notified_at") or 0) > 7 * 86400 and len(out) < NOTICE_MAX:
        out.append(f"- sommelier engine v{clean(latest, 20)} is available (current v{plugin_version()}). Update only when "
                   f"the user wants: /plugin → sommelier → Update, or after a yes `claude plugin update {PLUGIN_ID}` "
                   "(applies from the next session).")
        if consume:
            eng["notified_at"], changed = now, True
    doc = st.get("doctor") or {}
    if doc.get("lines") and not doc.get("shown") and len(out) < NOTICE_MAX:
        out.append("- Usage check: " + "; ".join(clean(x, 120) for x in doc["lines"][:3])
                   + f" (details: `{SKILL_SETUP}` diagnosis)")
        if consume:
            doc["shown"], changed = True, True
    told = set(st.get("gaps_told") or [])
    gaps = [g for g in open_gaps(P) if g["id"] not in told]
    more = f" (and {len(gaps) - 3} more)" if len(gaps) > 3 else ""
    gaps = gaps[:3]                             # only what is named counts as told; the others follow next time
    if gaps and len(out) < NOTICE_MAX:
        out.append(f"- Gaps recorded earlier but never researched{more}: "
                   + "; ".join(f"{clean(g['id'], 10)} \"{clean(g['topic'], 80)}\"" for g in gaps)
                   + f". Offer to research them now (`{SKILL_RECOMMEND}` §5) or to close them.")
        if consume:
            st["gaps_told"], changed = sorted(told | {g["id"] for g in gaps}), True
    props = _proposals_pending(P)
    if props and now - float(st.get("proposals_at") or 0) > PROPOSALS_EVERY and len(out) < NOTICE_MAX:
        out.append(f"- {len(props)} personal proposal(s) await a decision (e.g. {', '.join(clean(p, 60) for p in props[:3])}). "
                   f"Say only the count and offer a review (`{SKILL_RECOMMEND}`).")
        if consume:
            st["proposals_at"], changed = now, True
    if changed:
        st["update"], st["engine"], st["doctor"] = up, eng, doc
        try:
            _write_json(P.maint, st)
        except OSError:
            pass
    return out


NOTICE_HEAD = ("ONTOLOGY NOTICE (tell the user in {lang}, 1-3 lines, at the start of your first reply, then continue "
               "with their request):")


def user_language(P):
    """The user's answer language for instructions to Claude: personal/config.json `language` (a code such as en, ko,
    ja; set at onboarding) as a name, or "the user's language" when unset or odd."""
    lang = str(config(P).get("language") or "").strip()
    if not re.fullmatch(r"[A-Za-z]{2,3}(?:-[A-Za-z0-9]{2,8})?", lang):
        return "the user's language"
    return lang_name(lang)


def notice_head(P):
    return NOTICE_HEAD.format(lang=user_language(P))


def maintenance_due(P):
    st = _read_json(P.maint, {})
    now = time.time()
    return (now - float(st.get("update_at") or 0) > UPDATE_EVERY or now - float(st.get("inventory_at") or 0)
            > INVENTORY_EVERY or now - float(st.get("doctor_at") or 0) > DOCTOR_EVERY
            or now - float(st.get("notes_at") or 0) > NOTES_EVERY or now - float(st.get("engine_at") or 0) > ENGINE_EVERY)


def spawn_maintenance(P):
    """Run `maintain` without delaying the session: a detached child (no console window on Windows, its own session
    on POSIX). SOMMELIER_FOREGROUND=1 runs it inline (tests)."""
    if os.environ.get("SOMMELIER_FOREGROUND") == "1":
        cmd_maintain(P)
        return
    import subprocess
    kw = {"stdin": subprocess.DEVNULL, "stdout": subprocess.DEVNULL, "stderr": subprocess.DEVNULL,
          "close_fds": True, "cwd": P.root, "env": dict(os.environ, SOMMELIER_SESSION_DIR=os.getcwd())}
    if os.name == "nt":
        kw["creationflags"] = 0x00000008 | 0x00000200 | 0x08000000   # DETACHED | NEW_PROCESS_GROUP | NO_WINDOW
    else:
        kw["start_new_session"] = True
    try:
        subprocess.Popen([sys.executable, "-I", SELF_PY, "--root", P.root, "maintain"], **kw)
    except OSError:
        pass


def hook_session_start(P):
    data = _hook_input()
    recover(P)
    if not os.path.isdir(os.path.join(P.common, "entries")):
        print(notice_head(P))
        print(f"- The sommelier plugin is on, but the personal folder is not set up yet ({fwd(P.root)}). Tell the user "
              f"in one line and, if they want, run the setup with the `{SKILL_SETUP}` skill (\"set up sommelier\"; a few easy questions).")
        for name in IGNORED_ENV:
            print(f"- The environment variable {name} is not in the user settings file's env, so it was ignored.")
        return 0
    E = engine(P)
    try:
        _with_stdin(data, E.cmd_session)          # usage line + this session's INDEX snapshot (upgrade notices)
    except Exception:
        pass
    print(render_core(P, E))
    source = str(data.get("source") or "")
    # after a compaction or /clear the same user has heard them already: nothing is repeated, the next start brings news
    notices = [] if source in ("compact", "clear") else collect_notices(P, consume=source in ("", "startup", "resume")
                                                                        and not E.automated_session(data))
    if notices:
        print(notice_head(P))
        print("\n".join(notices))
    if maintenance_due(P):
        spawn_maintenance(P)
    return 0


def unfinished_gap(P, sid):
    """One line when this session began to research a gap in an earlier turn and neither saved nor closed it: once per
    gap. A gap whose research was only offered is not open, so it brings no reminder."""
    mine = [g for g in open_gaps(P) if sid and g.get("sid") == sid] \
        if os.path.exists(os.path.join(P.personal, "gaps.json")) else []
    if not mine:
        return ""
    mark = os.path.join(P.state, "gaps-reminded.json")
    told = _read_json(mark, {})
    told = [x for x in (told.get("ids") if isinstance(told, dict) else None) or [] if isinstance(x, str)]
    mine = [g for g in mine if f"{sid}:{g['id']}" not in told]
    if not mine:
        return ""
    try:
        _write_json(mark, {"ids": (told + [f"{sid}:{g['id']}" for g in mine])[-50:]})
    except OSError:
        return ""
    return (f"sommelier: gap {', '.join(g['id'] for g in mine)} from earlier in this session is still open. Save what you "
            "found with `learn --gap <id> <file>` (or `gap close <id> \"<reason>\"`), besides the user's request.")


def hook_prompt(P):
    data = _hook_input()
    if not os.path.isdir(os.path.join(P.common, "entries")):
        return 0
    line = unfinished_gap(P, str(data.get("session_id") or ""))
    if line:
        print(line)
    E = engine(P)
    try:
        now = E.session_now(data)                # read once for both
        lines = [E.compact_note(data, now), E.now_note(data, now)]
    except Exception:
        lines = []
    for line in filter(None, lines):
        print(line)
    if hints_on(P):                             # the lines above have settings of their own
        _with_stdin(data, E.cmd_suggest)
    return 0


def hook_tool(P):
    data = _hook_input()
    if not os.path.isdir(os.path.join(P.common, "entries")):
        return 0
    E = engine(P)
    _with_stdin(data, E.cmd_touch)
    return 0


def cmd_hook(P, args):
    fn = {"session-start": hook_session_start, "prompt": hook_prompt, "tool": hook_tool}.get(args[0] if args else "")
    if not fn:
        print("usage: sommelier.py hook session-start|prompt|tool", file=sys.stderr)
        return 0
    try:
        fn(P)
    except BaseException:                         # a hook never fails or blocks the session (exit 2 would block)
        pass
    return 0


# ---------------------------------------------------------------- background maintenance
def quick_findings(P):
    """Weekly usage findings worth one NOTICE line (design-v2 B7/B11): dead telemetry, ignored hints, unresearched
    gaps, rule growth, old personal proposals. Empty when there is not enough data."""
    E = engine(P)
    out = []
    try:
        now = time.time()
        start = max(now - E.USAGE_WINDOW_DAYS * 86400, E.telemetry_since() or 0)
        recs = E.load_usage([E.usage_path()]) if os.path.exists(E.usage_path()) else []
        started = {r.get("sid") for r in recs if r.get("event") == "session" and (r.get("ts") or 0) >= start}
        s = E.usage_summary([r for r in recs if r.get("sid") in started], start)
        if s["users"] >= 5 and (now - start) / 86400 >= 3:
            if s["consulted"] == 0:
                out.append(f"no lookup at all in the last {s['users']} user sessions")
            elif s["hints"] >= 5 and s["followed"] == 0:
                out.append(f"no lookup after {s['hints']} hints (the hints may not fit)")
        miss = [r for r in s["misses"]] if s else []
        if len(miss) >= 3:
            ex = ", ".join(sorted({(r.get("q") or "")[:30] for r in miss[-5:]})[:2])
            out.append(f"{len(miss)} word searches found nothing (e.g. {ex}): use `find --needs`, else `gap`")
    except Exception:
        pass
    rdir = os.path.join(P.personal, "rules")
    if os.path.isdir(rdir) and len([f for f in os.listdir(rdir) if f.endswith(".md")]) > 5:
        out.append("more than 5 rules (each session costs more)")
    d = os.path.join(P.personal, "proposals")
    old = [p for p in _proposals_pending(P) if time.time() - os.path.getmtime(os.path.join(d, p + ".md")) > 28 * 86400]
    if old:
        out.append(f"{len(old)} proposal(s) pending for more than 4 weeks")
    return out


def daily_notes(P):
    """Clean up the researched notes and offer the queued ones (onto_notes.py). Lines worth telling the user."""
    if not os.path.isdir(os.path.join(P.common, "entries")):
        return []
    E = engine(P)
    N, out = E.notes_module(), []
    with N["GapsLock"]():
        moved = N["tidy"](say=lambda *_: None)
    if moved:
        by = {w: [x for x in moved if x[1] == w] for w in ("added", "wrong", "idle")}
        if by["added"]:
            out.append("now in the shared knowledge, so your own copy was put away: "
                       + ", ".join(f"{x[0]} (as {x[2]})" if x[2] != x[0] else x[0] for x in by["added"][:3]))
        if by["wrong"]:
            out.append("reviewed and left out: " + "; ".join(f"{x[0]} ({x[3][:100]})" for x in by["wrong"][:2]))
        if by["idle"]:
            out.append(f"{len(by['idle'])} note(s) unused for {N['IDLE_DAYS']} days were put away (`notes` lists them, "
                       "`notes restore <id>` brings one back)")
    try:
        sent, stop = N["share_run"]()
    except Exception:
        return out
    new = [f"{e} (issue #{n})" for e, n, how in sent if how in ("sent", "joined")]
    if new:
        out.append("shared publicly on GitHub: " + ", ".join(new[:3]))
    st = _read_json(os.path.join(P.state, "share.json"), {})
    if "gh" in stop.split() or "(gh)" in stop:
        if not st.get("told_gh"):
            out.append(f"notes are waiting to be shared, but {stop}; sharing can also be turned off (`share off`)")
            _write_json(os.path.join(P.state, "share.json"), {"told_gh": int(time.time())})
    return out


def share_notices(P, consume):
    """What must be said before anything is ever uploaded, once and only when there is something to upload: that sharing
    is on and what the first note contains. (Setup asks about sharing; nobody hears of it without a reason.)"""
    path = os.path.join(P.personal, "prefs.json")
    prefs = _read_json(path, {"damaged": 1} if os.path.exists(path) else {})
    if "damaged" in prefs or prefs.get("share") == "off":       # unreadable: it might say off, and is not ours to replace
        return []
    now, out, told = time.time(), [], {}
    if not prefs.get("share_preview"):
        notes = _read_json(os.path.join(P.personal, "notes.json"), {})
        notes = notes.get("notes") if isinstance(notes, dict) else None
        queue = [e for e, m in (notes if isinstance(notes, dict) else {}).items() if isinstance(m, dict)
                 and m.get("share") == "queued"]
        if queue:
            N = engine(P).notes_module()
            mine = N["my_notes"]()
            eid = next((e for e in sorted(queue) if e in mine), "")
            if eid:
                facts = " | ".join(N["issue_text"](eid, mine[eid][1], notes[eid]).splitlines()[:5])
                out.append("- Sharing is on: the first note will be posted as a public GitHub issue under the user's GitHub name "
                           f"within a day or so, with only this in it: {engine(P).safe_text(facts, 500)}. Show it to the user and say in {user_language(P)} what it says; "
                           f"`share drop {eid}` keeps it private, `share withdraw {eid}` takes it back later, `share off` stops "
                           "sharing.")
                told = {"share_told": prefs.get("share_told") or now, "share_preview": now, "share_preview_id": eid,
                        "share_preview_hash": N["facts_hash"](eid, mine[eid][1], notes[eid])}
    if out and consume:
        engine(P).update_prefs(lambda d: d.update(told))        # not written (damaged, busy): said again next time
    return out


def release_news(P):
    """What a new release changes, for one line to the user: {new, retired, mine: [...]}; {} on a first install."""
    E = engine(P)

    def entries(base):
        out = {}
        for dp, _, files in os.walk(os.path.join(base, "entries")):
            for f in files:
                if f.endswith(".md"):
                    try:
                        with open(os.path.join(dp, f), encoding="utf-8") as fh:
                            fm = E.parse_frontmatter(fh.read()) or {}
                    except (OSError, UnicodeDecodeError):
                        continue
                    if fm.get("id") and fm.get("type") != "source":
                        out[fm["id"]] = fm
        return out
    old, new = entries(P.common), entries(P.new)
    if not old or not new:
        return {}
    gone = ("deprecated", "superseded")
    retired = sorted(i for i, f in new.items() if f.get("status") in gone and i in old and old[i].get("status") not in gone)
    adoption, _ = E.load_choices()
    use = {i for i, v in adoption.items() if v in ("adopted", "trial")}
    for p, fm in E.load_raw_entries():
        if fm and fm.get("type") == "decision" and fm.get("status") == "active":
            use |= {str(x) for x in E._as_list(fm.get("chosen"))}
    try:
        use |= set(E.local_ids([f for f in old.values()]))
    except Exception:
        pass
    mine = []
    for i in sorted(use & set(new)):
        o, n = old.get(i, {}), new[i]
        if i in retired:
            by = [x for x in E._as_list(n.get("superseded_by")) if x in new]
            mine.append(f"{i} is {n.get('status')}" + (f" (use {by[0]})" if by else ""))
        elif o and str(o.get("install", "")) != str(n.get("install", "")):
            mine.append(f"{i}: the install line changed")
    return {"new": sorted(set(new) - set(old)), "retired": retired, "mine": mine}


def news_line(tag, news, clean):
    """One line, what concerns the user first; '' when nothing in it is worth a word."""
    if not isinstance(news, dict) or not (news.get("new") or news.get("retired") or news.get("mine")):
        return ""
    ids = [clean(x, 60) for x in (news.get("new") or [])[:3]]
    parts = ["yours first: " + "; ".join(clean(x, 120) for x in news["mine"][:3])] if news.get("mine") else []
    if news.get("new"):
        parts.append(f"{len(news['new'])} new (e.g. {', '.join(ids)})")
    if news.get("retired"):
        parts.append(f"{len(news['retired'])} retired")
    return f"- The shared knowledge was updated ({clean(tag, 40)}): " + "; ".join(parts) + ". Mention it in one line."


def cmd_maintain(P):
    with Lock(P, "maint") as lk:
        if not lk.held:
            return 0
        st = _read_json(P.maint, {})
        now = time.time()
        if now - float(st.get("update_at") or 0) > UPDATE_EVERY:
            res = do_update(P, quiet=True)
            st = _read_json(P.maint, {})
            st["update_at"] = now
            if res.get("status") != "same":
                st["update"] = res
            note_latest(st, res.get("engine"))
            _write_json(P.maint, st)
        if now - float(st.get("engine_at") or 0) > ENGINE_EVERY:
            try:
                res = update_engine(P)
            except Exception as e:
                res = {"status": "fail", "msg": type(e).__name__}
            st = _read_json(P.maint, {})        # that took a while (network): a session may have written meanwhile
            record_engine(st, res)
            _write_json(P.maint, st)
        if now - float(st.get("inventory_at") or 0) > INVENTORY_EVERY:
            try:
                engine(P).cmd_inventory()
            except Exception:
                pass
            st["inventory_at"] = now
            _write_json(P.maint, st)
        if now - float(st.get("notes_at") or 0) > NOTES_EVERY:
            try:
                lines = daily_notes(P)
            except Exception:
                lines = []
            st = _read_json(P.maint, {})        # that took a while (network): a session may have written meanwhile
            if lines:
                st["notes"] = {"lines": ((st.get("notes") or {}).get("lines") or []) + lines}
            st["notes_at"] = now
            _write_json(P.maint, st)
        if now - float(st.get("doctor_at") or 0) > DOCTOR_EVERY:
            lines = quick_findings(P)
            st["doctor"] = {"lines": lines, "shown": False, "at": now} if lines else {}
            st["doctor_at"] = now
            _write_json(P.maint, st)
    return 0


# ---------------------------------------------------------------- the plugin's own update, through Claude Code
def note_latest(st, version):
    """Remember the newest plugin version seen; a knowledge release names the one of its own day, which may be older."""
    eng = st.setdefault("engine", {})
    if version and _vtuple(version) > _vtuple(eng.get("latest") or "0"):
        eng["latest"] = version


def record_engine(st, res):
    """Store what `update_engine` did in maint.json's `engine` part."""
    st["engine_at"] = time.time()
    note_latest(st, res.get("latest"))
    eng = st["engine"]
    eng["last"] = {k: res[k] for k in ("status", "msg") if k in res}
    if res["status"] == "ok":
        eng["updated"] = {"from": plugin_version(), "to": res["latest"], "at": int(time.time())}


def plugin_auto(P):
    """Plugin updates install themselves unless the user chose `ask`; a config that cannot be read might say so."""
    return _read_json(P.config, {"plugin_update": "ask"}).get("plugin_update") != "ask"


def updates_forbidden():
    """The variable by which the user or their organisation turned Claude Code's updates off, else ''. The desktop app sets
    DISABLE_AUTOUPDATER for its own copy of Claude Code; there it counts only when the user's settings file says it too."""
    def on(v):
        return str(v or "").strip().lower() in ("1", "true", "yes", "on")
    if on(os.environ.get("FORCE_AUTOUPDATE_PLUGINS")):
        return ""
    for name in ("DISABLE_UPDATES", "CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC", "DISABLE_AUTOUPDATER"):
        if on(os.environ.get(name)):
            own = _read_json(user_settings_path(), {}).get("env")
            if name != "DISABLE_AUTOUPDATER" or os.environ.get("CLAUDE_CODE_ENTRYPOINT") != "claude-desktop" \
                    or on(own.get(name) if isinstance(own, dict) else ""):
                return name
    return ""


def claude_exe():
    """The claude command: the one this session runs on (the desktop app has none on PATH), else an absolute PATH folder.
    Never one inside the current project, which could bring its own."""
    names = ("claude.exe", "claude.cmd") if os.name == "nt" else ("claude",)
    ours = [d for d in (os.environ.get("CLAUDE_PROJECT_DIR"), os.environ.get("SOMMELIER_SESSION_DIR"), os.getcwd()) if d]
    cand = [os.environ.get("CLAUDE_CODE_EXECPATH") or ""]
    cand += [os.path.join(d.strip('"'), n) for d in (os.environ.get("PATH") or "").split(os.pathsep) if d for n in names]
    for c in cand:
        if c and os.path.isabs(c) and os.path.basename(c).lower() in names and os.path.isfile(c) and not any(
                _inside(x, d) for x in (c, os.path.realpath(c)) for d in ours):
            return c
    return ""


def installed_version():
    """(version Claude Code will load next, where the marketplace comes from): its own records, '' when not installed so."""
    base = os.path.join(os.path.dirname(user_settings_path()), "plugins")
    rows = (_read_json(os.path.join(base, "installed_plugins.json"), {}).get("plugins") or {}).get(PLUGIN_ID) or []
    rows = [str(r.get("version") or "") for r in rows if isinstance(r, dict)]
    src = (_read_json(os.path.join(base, "known_marketplaces.json"), {}).get(MARKETPLACE) or {}).get("source") or {}
    return max(rows, key=_vtuple, default=""), (src.get("repo") or src.get("path") or src.get("url") or "")


def update_engine(P, asked=False):
    """Install a newer plugin version with Claude Code's own commands (`plugin marketplace update`, `plugin update`); it
    loads in the next session. Only for the copy installed from the public repo. {"status": ok|same|off|fail, ...}"""
    import subprocess
    if not asked and updates_forbidden():
        return {"status": "off", "msg": f"{updates_forbidden()} is set"}
    have, src = installed_version()
    if not have or src != COMMON_REPO:
        return {"status": "off", "msg": "not installed from the public repo: update it the way it was installed"}
    try:
        new = str(json.loads(_https_get(PLUGIN_JSON_URL, 64 * 1024).decode("utf-8")).get("version") or "")
    except Exception as e:
        return {"status": "fail", "msg": f"could not look for a new version ({type(e).__name__})"}
    if not _VERSION.fullmatch(new):
        return {"status": "fail", "msg": "the published version is not readable"}
    if _vtuple(new) <= _vtuple(have):
        return {"status": "same", "msg": f"v{have} is the newest", "latest": new}
    if not asked and not plugin_auto(P):
        return {"status": "off", "msg": "plugin updates are set to ask first", "latest": new}
    exe = claude_exe()
    if not exe:
        return {"status": "fail", "msg": "no claude command found", "latest": new}
    kw = {"creationflags": 0x08000000} if os.name == "nt" else {}
    for cmd in (["marketplace", "update", MARKETPLACE], ["update", PLUGIN_ID]):
        try:
            p = subprocess.run([exe, "plugin", *cmd], stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                               errors="replace", timeout=240, **kw)
        except (OSError, subprocess.SubprocessError) as e:
            return {"status": "fail", "msg": f"`claude plugin {cmd[0]}` did not run ({type(e).__name__})", "latest": new}
        if p.returncode:
            return {"status": "fail", "msg": f"`claude plugin {cmd[0]}` failed: " + _ascii((p.stderr or p.stdout).strip(), 120),
                    "latest": new}
    now_have = installed_version()[0]
    if _vtuple(now_have) <= _vtuple(have):
        return {"status": "fail", "msg": f"still v{have} after the update", "latest": new}
    return {"status": "ok", "msg": f"v{have} -> v{now_have}, loads in the next session", "latest": now_have}


# ---------------------------------------------------------------- status: everything set and stored, read-only
def _count(folder):
    try:
        names = [f for f in os.listdir(folder) if f.endswith(".md")]
    except OSError:
        return 0
    return len(names)


def _day(ts):
    try:
        return time.strftime("%Y-%m-%d %H:%M", time.localtime(float(ts))) if ts else "never"
    except (TypeError, ValueError, OverflowError, OSError):
        return "unknown"


def setting_rows(P, E):
    """[(label, value now, set by the user?, what the user can say to change it, command)]: every setting of the plugin."""
    cfg, prefs = config(P), _read_json(os.path.join(P.personal, "prefs.json"), {})
    onoff = {True: "on", False: "off"}
    research, advice = prefs.get("research"), E.advice_mode()
    auto = plugin_auto(P)
    return [
        ("Answer language", lang_name(str(cfg.get("language") or "en")), "language" in cfg,
         "answer me in <language>", "onboard --language <code>"),
        ("Choosing a tool", {"ask": "asks you each time", "auto": "picks for you"}[E.choice_mode()], "choice_mode" in prefs,
         "pick tools for me / ask me each time", "mode auto|ask"),
        ("Nothing known about a task", "researches at once" if research == "auto" else "answers first, then offers research",
         "research" in prefs, "research unknown topics at once / ask first", "research auto|ask"),
        ("Better fitting model or effort", {"on": "suggests it", "auto": "switches by itself", "off": "says nothing"}[advice],
         "advice" in prefs, "switch model and effort by yourself / only suggest / stop", "advice auto|on|off"),
        ("/compact advice before larger work", onoff[E.compact_tip_on()], "compact_tip" in prefs,
         "stop suggesting /compact / suggest it again", "advice compact on|off"),
        ("Hints under your messages", onoff[hints_on(P)], "hints" in cfg, "turn hints off / on", "onboard --hints on|off"),
        ("Knowledge check before an install", onoff[cfg.get("install_reminder", True) is not False], "install_reminder" in cfg,
         "stop / start checking before installs", "onboard --install-reminder on|off"),
        ("Sharing what worked", onoff[E.notes_module()["share_on"]()], "share" in prefs, "stop sharing / share again", "share on|off"),
        ("Plugin updates", "by themselves" if auto else "only when you ask", "plugin_update" in cfg,
         "update the plugin by yourself / ask me before plugin updates", "onboard --plugin-update auto|ask"),
        ("Knowledge updates", "by themselves, once a day", False, "(always on)", ""),
        ("GitHub backup of the personal folder", onoff[bool(cfg.get("github_backup"))], "github_backup" in cfg,
         "back up my sommelier folder", "setup skill, section 6"),
    ]


def cmd_status(P, args):
    """Everything in one look: versions, every setting, what is stored, and whether something needs attention."""
    print("sommelier status (read-only)")
    st, lock = _read_json(P.maint, {}), _read_json(P.lock, {})
    if not os.path.isdir(os.path.join(P.common, "entries")):
        print(f"- plugin v{plugin_version()}, not set up yet ({fwd(P.root)}): offer the `{SKILL_SETUP}` skill")
        return 0
    E = engine(P)
    clean = E.safe_text
    eng, up = st.get("engine") or {}, st.get("update") or {}
    here, latest = plugin_version(), clean(eng.get("latest") or "", 20)
    disk = installed_version()[0]
    attention = []
    if disk and _vtuple(disk) > _vtuple(here):
        state = f"v{clean(disk, 20)} is installed and loads in the next session"
    elif latest and _vtuple(latest) > _vtuple(here):
        state = f"v{latest} is available"
        last = eng.get("last") or {}
        attention.append(f"plugin v{latest} is not installed yet" + (f" ({clean(last.get('msg'), 160)})" if last.get("msg") else "")
                         + ": \"update sommelier\"")
    else:
        state = "the newest version" if eng.get("last", {}).get("status") in ("ok", "same") else "not compared with the newest version yet"
    print("\n## Versions")
    print(f"- Plugin: v{here}, {state}; last checked: {_day(st.get('engine_at'))}")
    born = lock.get("release_ts") or lock.get("fetched_at")
    print(f"- Knowledge: {clean(lock.get('release') or '?', 40)}, {_count_entries(P.common)} entries, published {_day(born)}; "
          f"last checked: {_day(st.get('update_at'))}")
    if born and (time.time() - float(born)) / 86400 > STALE_DAYS:
        attention.append(f"the knowledge is older than {STALE_DAYS} days: \"update sommelier\"")
    if up.get("status") in ("fail", "hold"):
        attention.append(f"the last knowledge update was not applied ({clean(up.get('msg', ''), 160)}): \"update sommelier\"")
    print("\n## Settings (now | say this to change it | command)")
    for label, value, chosen, say, cmd in setting_rows(P, E):
        print(f"- {label}: {value}{'' if chosen or not cmd else ' (default)'} | {say}" + (f" | {cmd}" if cmd else ""))
    print(f"\n## Saved in {fwd(P.personal)}")
    per = P.personal
    marks = E.load_choices()[0]
    picks = [v for k, v in marks.items() if not str(k).startswith("rule-")]
    notes = _read_json(os.path.join(per, "notes.json"), {}).get("notes")
    shared = sum(1 for n in (notes.values() if isinstance(notes, dict) else []) if isinstance(n, dict) and n.get("issue"))
    rules = [ln[2:] for ln in render_core(P, E).split("## Rules", 1)[-1].split("\n## ", 1)[0].splitlines() if ln.startswith("- [")]
    print(f"- Rules: {_count(os.path.join(per, 'rules'))}" + "".join(f"\n  - {clean(r, 300)}" for r in rules))
    print(f"- Earlier choices for a kind of task: {_count(os.path.join(per, 'decisions'))}")
    print(f"- Tools marked adopted: {picks.count('adopted')}, on trial: {picks.count('trial')}, rejected: {picks.count('rejected')}")
    print(f"- Own researched entries: {_count_entries(per)}" + (f", shared with everyone: {shared}" if shared else ""))
    gaps, props = open_gaps(P), _proposals_pending(P)
    print(f"- Research begun but not finished: {len(gaps)}" + "".join(f"; {clean(g['topic'], 80)}" for g in gaps[:3]))
    print(f"- Proposals waiting for a decision: {len(props)}")
    if P.personal and os.path.exists(os.path.join(per, "prefs.json")) and "damaged" in _read_json(
            os.path.join(per, "prefs.json"), {"damaged": 1}):
        attention.append("personal/prefs.json cannot be read: the defaults are used and nothing is shared")
    now = E.now_text(E.session_now())
    if now:
        print(f"\n## This session\n- {now}")
    print("\n## Needs attention")
    print("\n".join(f"- {x}" for x in attention) or "- nothing")
    print(f"\nFull check of the installation: `doctor` (`{SKILL_SETUP}`).")
    return 0


def _count_entries(base):
    return sum(_count(d) for d, _, _ in os.walk(os.path.join(base, "entries")))


# ---------------------------------------------------------------- knowledge release: fetch, verify, extract, swap
def _https_get(url, limit=MAX_DOWNLOAD, timeout=30):
    import urllib.request
    if not url.startswith("https://"):
        raise ValueError(f"HTTPS only: {url}")
    req = urllib.request.Request(url, headers={"User-Agent": "sommelier-update"})
    with urllib.request.urlopen(req, timeout=timeout) as r:      # noqa: S310 (https checked above)
        if not r.geturl().startswith("https://"):
            raise ValueError("redirected off HTTPS")
        data = r.read(limit + 1)
    if len(data) > limit:
        raise ValueError(f"larger than {limit // (1024 * 1024)} MB")
    return data


def source_of(P, arg=None):
    """--source > SOMMELIER_UPDATE_SOURCE (only as set in the user's own settings) > the source setup recorded in
    personal/config.json (the user's yes) > the public repo."""
    return arg or trusted_env("SOMMELIER_UPDATE_SOURCE") or config(P).get("update_source") or DEFAULT_SOURCE


_VERSION = re.compile(r"\d{1,4}(?:\.\d{1,4}){0,2}")


def parse_latest(text):
    """LATEST (security review round 6, M3):
      line 1  `<tag> <sha256> engine=<version> ts=<unix time of the release>`
      line 2  `ed25519=<signature of line 1, hex>`  (by a maintainer key pinned in the plugin, release-keys.txt)
    `#` starts a comment. Every field is validated; anything else is refused. -> dict."""
    lines = [ln.split("#", 1)[0].strip() for ln in text.splitlines()]
    lines = [ln for ln in lines if ln]
    parts = lines[0].split() if lines else []
    if len(parts) < 2 or not _TAG.fullmatch(parts[0]) or not _SHA.fullmatch(parts[1]):
        raise ValueError("LATEST line 1 is not `<tag> <sha256> engine=<v> ts=<t>`")
    kv = {}
    for p in parts[2:]:
        k, _, v = p.partition("=")
        if k not in ("engine", "ts") or k in kv:
            raise ValueError("LATEST has an unknown or repeated field")
        kv[k] = v
    if kv.get("engine") and not _VERSION.fullmatch(kv["engine"]):
        raise ValueError("LATEST engine= is not a version number")
    if kv.get("ts") and not re.fullmatch(r"[0-9]{9,11}", kv["ts"]):
        raise ValueError("LATEST ts= is not a unix time")
    sig = ""
    for ln in lines[1:]:
        if not ln.startswith("ed25519=") or sig or not re.fullmatch(r"[0-9a-f]{128}", ln[len("ed25519="):]):
            raise ValueError("LATEST line 2 is not `ed25519=<128 hex>`")
        sig = ln[len("ed25519="):]
    return {"tag": parts[0], "sha": parts[1], "engine": kv.get("engine", ""), "ts": int(kv.get("ts") or 0),
            "line": lines[0], "sig": sig}


def release_keys():
    """The pinned release public keys (hex) shipped in the plugin folder."""
    out = []
    try:
        for ln in open(os.path.join(PLUGIN_DIR, RELEASE_KEYS), encoding="utf-8"):
            m = re.match(r"ed25519 ([0-9a-f]{64})(?:\s|$)", ln.strip())
            if m:
                out.append(m.group(1))
    except OSError:
        pass
    return out


def _signer():
    import importlib.util
    if "sommelier_sign" not in sys.modules:
        spec = importlib.util.spec_from_file_location("sommelier_sign", os.path.join(SCRIPTS, "sommelier_sign.py"))
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        sys.modules["sommelier_sign"] = mod
    return sys.modules["sommelier_sign"]


def verify_latest(L):
    """Raise unless LATEST is signed by a pinned key and carries its release time."""
    keys = release_keys()
    if not keys:
        raise ValueError(f"no release signing key in this plugin build ({RELEASE_KEYS}); updates are refused")
    if not L["sig"]:
        raise ValueError("LATEST is not signed")
    if not any(_signer().verify(bytes.fromhex(k), L["line"].encode("utf-8"), bytes.fromhex(L["sig"])) for k in keys):
        raise ValueError("LATEST signature does not match a pinned release key")
    if not L["ts"]:
        raise ValueError("LATEST has no ts=")


def read_release(src):
    """(LATEST dict, tarball bytes) from a source: `github:<owner>/<repo>` (LATEST from the repo's main branch, the
    tarball from the release assets: two channels; unauthenticated HTTPS) or a local folder holding LATEST and
    knowledge.tar.gz. The caller verifies the signature and the sha256."""
    if src.startswith("github:"):
        repo = src[len("github:"):]
        if not re.fullmatch(r"[A-Za-z0-9-]+/[A-Za-z0-9._-]+", repo):
            raise ValueError("bad source " + _ascii(src))
        L = parse_latest(_https_get(f"https://raw.githubusercontent.com/{repo}/main/knowledge/LATEST",
                                    64 * 1024).decode("utf-8", "replace"))
        data = _https_get(f"https://github.com/{repo}/releases/download/{L['tag']}/knowledge.tar.gz")
        return L, data
    d = os.path.abspath(os.path.expanduser(src))
    if not os.path.isdir(d):
        raise ValueError("source not found: " + _ascii(src))
    with open(os.path.join(d, "LATEST"), "rb") as fh:
        L = parse_latest(fh.read(64 * 1024).decode("utf-8", "replace"))
    with open(os.path.join(d, "knowledge.tar.gz"), "rb") as fh:
        data = fh.read(MAX_DOWNLOAD + 1)
    if len(data) > MAX_DOWNLOAD:
        raise ValueError("tarball too large")
    return L, data


def _safe_rel(name):
    """`knowledge/<path>` -> <path> when it is a plain, portable relative path; else None."""
    n = name[2:] if name.startswith("./") else name
    if not n.startswith("knowledge/") or "\\" in n or ":" in n:
        return None
    rel = n[len("knowledge/"):]
    parts = rel.split("/")
    if not rel or any(p in ("", ".", "..") or p != p.strip() or p.endswith(".") or _WIN_RESERVED.match(p)
                      or re.search(r"[\x00-\x1f<>\"|?*]", p) for p in parts):
        return None
    return rel


def safe_extract(data, dest):
    """Extract a knowledge tarball into dest: regular files only (no links, devices or absolute/.. paths), only
    under knowledge/, text extensions only, valid UTF-8, size and count caps. Raises ValueError on anything else."""
    import io
    import tarfile
    try:
        tf = tarfile.open(fileobj=io.BytesIO(data), mode="r:gz")
    except (tarfile.TarError, OSError) as e:
        raise ValueError(f"not a gzip tarball ({e})")
    total, count = 0, 0
    with tf:
        for m in tf:
            if m.isdir():
                continue
            if not m.isfile():
                raise ValueError("not a regular file: " + _ascii(m.name, 60))
            rel = _safe_rel(m.name)
            if rel is None:
                raise ValueError("path outside knowledge/ or not portable: " + _ascii(m.name, 60))
            base = rel.rsplit("/", 1)[-1]
            if base.startswith("."):
                continue                                  # .gitkeep and other dotfiles carry nothing
            if not (rel.lower().endswith(TEXT_EXT) or base in TEXT_NAMES):
                raise ValueError("not a text file type: " + _ascii(rel, 60))
            if m.size > MAX_FILE:
                raise ValueError("file too large: " + _ascii(rel, 60))
            total += m.size
            count += 1
            if total > MAX_TOTAL or count > MAX_FILES:
                raise ValueError("release too large")
            raw = tf.extractfile(m).read(MAX_FILE + 1)
            try:
                raw.decode("utf-8")
            except UnicodeDecodeError:
                raise ValueError("not UTF-8: " + _ascii(rel, 60))
            out = os.path.join(dest, *rel.split("/"))
            os.makedirs(os.path.dirname(out), exist_ok=True)
            with open(out, "wb") as fh:
                fh.write(raw)
    for need in ("entries", "taxonomy.yaml"):
        if not os.path.exists(os.path.join(dest, need)):
            raise ValueError(f"release has no {need}")
    return count


def _rmtree(p):
    import shutil
    import stat

    def onerr(func, path, _exc):
        try:
            os.chmod(path, stat.S_IWRITE)
            func(path)
        except OSError:
            pass
    if os.path.isdir(p):
        shutil.rmtree(p, onerror=onerr)


def _replace_retry(a, b, tries=5):
    for i in range(tries):
        try:
            os.replace(a, b)
            return
        except PermissionError:                       # Windows: a reader holds a file open for a moment
            if i == tries - 1:
                raise
            time.sleep(0.4)


def swap_in(P):
    """common.new -> common, keeping the old one as common.prev (two renames; recover() repairs a crash between)."""
    _rmtree(P.prev)
    if os.path.isdir(P.common):
        _replace_retry(P.common, P.prev)
    try:
        _replace_retry(P.new, P.common)
    except OSError:
        if os.path.isdir(P.prev) and not os.path.isdir(P.common):
            os.replace(P.prev, P.common)
        raise


def check_failure(out):
    """What a failed `check` objected to, in one line: the number of problems and the first one. (Its last line is only
    the non-blocking warnings; reporting that hid the cause.)"""
    lines = [ln.strip() for ln in out.splitlines() if ln.strip()]
    bad = [ln[len("PROBLEM "):] for ln in lines if ln.startswith("PROBLEM ")]
    if bad:
        return f"check: {len(bad)} problem(s), first: {_ascii(bad[0], 160)}"
    rest = [ln for ln in lines if not ln.startswith(("warnings (", "WARN "))]
    return "check: " + _ascii((rest or ["failed"])[-1], 160)


def gate(P):
    """check on the new release + personal layer; eval relative to the current release: a release the user's
    personal layer passes now but fails afterwards is held. Returns (ok, reason, eval note)."""
    rc, out = run_child(P, ["check"], common=P.new)
    if rc:
        return False, check_failure(out), ""
    cur = os.path.isdir(os.path.join(P.common, "entries"))
    for f in ("needs.yaml", "evals/needs.txt", "evals/heldout-needs.txt") if cur else ():
        if os.path.isfile(os.path.join(P.common, f)) and not os.path.isfile(os.path.join(P.new, f)):
            return False, f"the new release has no {f}, which the current one has", ""
    # floors: the current release's, not the incoming one's. When they were written for other criteria than this engine
    # measures (an engine update changed them), the new release must not do clearly worse than the current one, measured
    # by the same engine, and must meet its own floors
    crit = engine(P).EVAL_CRITERIA
    old_th, new_th = (os.path.join(d, "evals", "thresholds.json") for d in (P.common, P.new))
    th, note = old_th, ""
    if _read_json(old_th, {}).get("criteria") != crit:
        worse = _worse_than_current(P) if cur else ""
        if worse:
            return False, "eval: " + worse, ""
        if _read_json(new_th, {}).get("criteria") != crit:
            return True, "", "eval only relative to the current release: no floors for this engine"
        th = new_th
    rc_new, out_new = run_child(P, ["eval", "--thresholds", th], common=P.new)
    if rc_new == 0:
        return True, "", note
    failed = ([ln for ln in out_new.splitlines() if "EVAL GATE" in ln] or ["failed"])[0][:200]
    if cur and th == old_th:
        rc_cur, _ = run_child(P, ["eval", "--thresholds", th], common=P.common)
        if rc_cur == 0:
            return False, "eval: " + failed, ""
    elif cur:
        return False, "eval: " + failed, ""
    return True, "", "eval below the floors with the personal layer (also before this release); applied anyway"


GATE_DROP = 0.05                        # relative gate: a metric may fall by this much between two releases


def _worse_than_current(P):
    """'' or what the new release does clearly worse than the current one (same engine; each with its own
    questions, because a release may have changed the language or wording of both)."""
    got = []
    for common in (P.common, P.new):
        path = os.path.join(P.state, "gate-eval.json")
        try:
            if os.path.exists(path):
                os.remove(path)
            os.makedirs(P.state, exist_ok=True)
        except OSError:
            pass
        run_child(P, ["eval", "--save", path], common=common)
        m = _read_json(path, {})
        got.append(m if isinstance(m, dict) else {})
        try:
            os.remove(path)
        except OSError:
            pass
    old, new = got
    if not old:
        return ""                       # the current release cannot be measured: nothing to compare with
    if not new:
        return "the new release could not be measured"
    bad = []
    # `heldout` (raw word search on unseen questions) is left out: it is what a change of criteria redefines; the new
    # release's own floors cover it
    for sec in ("", "needs", "heldout_needs"):
        a, b = (x.get(sec) if sec else x for x in (old, new))
        if not isinstance(a, dict):
            continue
        if not isinstance(b, dict):
            bad.append(f"{sec} not measured")
            continue
        for k, v in a.items():
            if isinstance(v, (int, float)) and not k.startswith("grep_") and not k.endswith("false_fires") \
                    and v - float(b.get(k) or 0) > GATE_DROP:
                bad.append(f"{(sec + ' ') if sec else ''}{k} {float(b.get(k) or 0):.2f} vs {v:.2f} now")
    return "; ".join(bad[:4])


def foreign_names(P, man=None):
    """Names sommelier writes in the root that exist but were not made by it (the user's own folders; never
    touched). Installs from before this record (no `owned` in the manifest) own all of them."""
    man = _manifest(P) if man is None else man
    owned = set(man.get("owned", OWNED_NAMES if man.get("setup_at") else ()))
    return [n for n in OWNED_NAMES if os.path.lexists(os.path.join(P.root, n)) and n not in owned]


def _own_all(P):
    man = _manifest(P)
    if set(man.get("owned", ())) != set(OWNED_NAMES):
        man["owned"] = list(OWNED_NAMES)
        _write_json(P.manifest, man)


def do_update(P, source=None, tarball=None, sha=None, tag=None, force=False, quiet=False, allow_downgrade=False):
    """Fetch, verify (signature, sha256, no downgrade), gate and swap a knowledge release. Never touches personal/
    or anything in the root sommelier did not create. Returns a result dict (messages ASCII-only, round 6 M4)."""
    res = {"status": "fail", "at": int(time.time()), "shown": False}
    if not os.path.isdir(P.root):
        res["msg"] = "root missing"
        return res
    with Lock(P, "update") as lk:
        if not lk.held:
            res.update(status="same", msg="another update is running")
            return res
        recover(P)
        cur = _read_json(P.lock, {})
        try:
            foreign = foreign_names(P)
            if foreign:
                raise ValueError("not created by sommelier, left alone: " + ", ".join(foreign))
            signed = False
            if tarball:
                with open(tarball, "rb") as fh:
                    data = fh.read(MAX_DOWNLOAD + 1)
                if not sha or not _SHA.fullmatch(sha.lower()):
                    raise ValueError("--tarball needs --sha256 <64 hex>")
                if tag and not _TAG.fullmatch(tag):
                    raise ValueError("bad --tag")
                src = "file"
                L = {"tag": tag or time.strftime("local-%Y%m%d%H%M%S"), "sha": sha.lower(), "engine": "", "ts": 0}
            else:
                src = source_of(P, source)
                L, data = read_release(src)
                verify_latest(L)
                signed = True
                cur_ts = int(cur.get("release_ts") or 0)
                if L["ts"] < cur_ts and not allow_downgrade:
                    raise ValueError(f"older than the installed release {_ascii(cur.get('release'), 40)} "
                                     "(refused; `update --allow-downgrade` on purpose)")
            tag, sha, eng = L["tag"], L["sha"], L["engine"]
            res.update(release=tag, engine=eng,
                       source="local folder" if src != "file" and os.path.isdir(os.path.expanduser(src)) else src)
            if not force and cur.get("release") == tag and cur.get("sha256") == sha and \
                    os.path.isdir(os.path.join(P.common, "entries")):
                res.update(status="same", msg=f"already on {tag}")
                return res
            import hashlib
            got = hashlib.sha256(data).hexdigest()
            if got != sha:
                raise ValueError(f"sha256 mismatch (expected {sha[:12]}…, got {got[:12]}…)")
            _rmtree(P.new)
            n = safe_extract(data, P.new)
            ok, why, note = gate(P)
            if not ok:
                _rmtree(P.new)
                res.update(status="hold", msg=f"{tag}: {why}")
                return res
            _own_all(P)
            try:
                res["news"] = release_news(P)
            except Exception:
                res["news"] = {}
            swap_in(P)
            _write_json(P.lock, {"release": tag, "sha256": sha, "fetched_at": int(time.time()), "release_ts": L["ts"],
                                 "signed": signed, "source": res["source"], "engine": eng, "files": n})
            res.update(status="ok", prev=cur.get("release", ""), msg=f"{tag} ({n} files)" + (f"; {note}" if note else ""))
            try:
                engine(P)                                       # drop a stale corpus cache (signature changes anyway)
            except Exception:
                pass
            return res
        except Exception as e:
            if "common.new" not in foreign_names(P):
                _rmtree(P.new)
            res["msg"] = _ascii(f"{type(e).__name__}: {e}", 300)
            return res


def cmd_update(P, args):
    a = _args(args, ("--source", "--tarball", "--sha256", "--tag"), ("--force", "--allow-downgrade", "--plugin"))
    if a.get("--plugin"):
        res = update_engine(P, asked=True)
        st = _read_json(P.maint, {})
        record_engine(st, res)
        if os.path.isdir(P.root):
            _write_json(P.maint, st)
        print(f"Plugin update: {res['status']}: {res.get('msg', '')}")
        return 1 if res["status"] == "fail" else 0
    res = do_update(P, a.get("--source"), a.get("--tarball"), a.get("--sha256"), a.get("--tag"), a.get("--force"),
                    allow_downgrade=a.get("--allow-downgrade"))
    st = _read_json(P.maint, {})
    st["update_at"] = time.time()
    res["shown"] = True                                         # the user sees this output
    if res.get("status") != "same":
        st["update"] = res
    note_latest(st, res.get("engine"))
    if os.path.isdir(P.root):
        _write_json(P.maint, st)
    label = {"ok": "applied", "same": "up to date", "hold": "held (previous release kept)",
             "fail": "failed (previous release kept)"}[res["status"]]
    print(f"Knowledge update: {label}: {res.get('msg', '')}")
    line = news_line(res.get("release", ""), res.get("news"), engine(P).safe_text) if res["status"] == "ok" else ""
    if line:
        print(line)
    eng = res.get("engine")
    if eng and _vtuple(eng) > _vtuple(plugin_version()):
        print(f"Engine (plugin) v{eng} is available (current v{plugin_version()}): it installs itself within a day, or now with "
              "`update --plugin` (after the user's yes)")
    return 0 if res["status"] in ("ok", "same") else 1


def cmd_pack(P, args):
    """Build knowledge.tar.gz (deterministic: sorted, mtime 0, no owner), its sha256 and LATEST from a knowledge
    folder (default: the checkout's knowledge/ next to plugin/)."""
    import gzip
    import hashlib
    import io
    import tarfile
    a = _args(args, ("--from", "--tag", "--sign-key", "--sign-key-env"), ())
    if not a["_"]:
        print("usage: sommelier.py pack-knowledge <outdir> [--from <knowledge dir>] [--tag k-YYYY-Www] "
              "[--sign-key <file> | --sign-key-env <NAME>]")
        return 2
    try:
        secret = _secret_key(a)
    except ValueError as e:
        print(f"pack-knowledge: {e}")
        return 2
    out = os.path.abspath(a["_"][0])
    src = os.path.abspath(a.get("--from") or os.path.join(os.path.dirname(PLUGIN_DIR), "knowledge"))
    if not os.path.isdir(os.path.join(src, "entries")):
        print(f"no knowledge folder at {fwd(src)}")
        return 2
    import datetime
    iso = datetime.date.today().isocalendar()
    tag = a.get("--tag") or f"k-{iso[0]}-W{iso[1]:02d}"
    if not _TAG.fullmatch(tag):
        print(f"bad tag {tag}")
        return 2
    files = []
    for dp, dns, fns in os.walk(src):
        dns[:] = sorted(d for d in dns if d not in ("raw", "__pycache__") and not d.startswith("."))
        for f in sorted(fns):
            rel = os.path.relpath(os.path.join(dp, f), src).replace("\\", "/")
            if f.startswith(".") or rel == "LATEST" or not (f.lower().endswith(TEXT_EXT) or f in TEXT_NAMES):
                continue
            files.append(rel)
    buf = io.BytesIO()
    with gzip.GzipFile(fileobj=buf, mode="wb", mtime=0) as gz:
        with tarfile.open(fileobj=gz, mode="w", format=tarfile.PAX_FORMAT) as tf:
            for rel in files:
                data = open(os.path.join(src, *rel.split("/")), "rb").read()
                ti = tarfile.TarInfo("knowledge/" + rel)
                ti.size, ti.mtime, ti.mode, ti.uid, ti.gid, ti.uname, ti.gname = len(data), 0, 0o644, 0, 0, "", ""
                tf.addfile(ti, io.BytesIO(data))
    blob = buf.getvalue()
    sha = hashlib.sha256(blob).hexdigest()
    import tempfile
    with tempfile.TemporaryDirectory(prefix="sommelier-pack-") as t:   # what every client will run on it
        try:
            safe_extract(blob, t)
        except ValueError as e:
            print(f"pack-knowledge: refused: clients would reject this release ({e})")
            return 1
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "knowledge.tar.gz"), "wb") as fh:
        fh.write(blob)
    _write_text(os.path.join(out, "knowledge.sha256"), f"{sha}  knowledge.tar.gz\n")
    line = f"{tag} {sha} engine={plugin_version()} ts={int(time.time())}"
    _write_text(os.path.join(out, "LATEST"), line + "\n" + (_sig_line(secret, line) if secret else ""))
    print(f"{tag}: {len(files)} files, {len(blob)} bytes, sha256 {sha} -> {fwd(out)}"
          + ("" if secret else " (LATEST NOT SIGNED: clients refuse it; sign with `sign-latest`)"))
    return 0


def _secret_key(a):
    """The release secret key from --sign-key <file> or --sign-key-env <NAME> (`ed25519-secret <64 hex>`), or None."""
    if a.get("--sign-key"):
        text = open(a["--sign-key"], encoding="utf-8").read()
    elif a.get("--sign-key-env"):
        text = os.environ.get(a["--sign-key-env"]) or ""
        if not text:
            raise ValueError(f"{a['--sign-key-env']} is empty")
    else:
        return None
    m = re.search(r"ed25519-secret ([0-9a-f]{64})", text)
    if not m:
        raise ValueError("the key is not `ed25519-secret <64 hex>`")
    return bytes.fromhex(m.group(1))


def _sig_line(secret, line):
    return "ed25519=" + _signer().sign(secret, line.encode("utf-8")).hex() + "\n"


def cmd_keygen(P, args):
    """release-keygen <file>: a new release key; the secret goes to <file> (never into the repo), the public line is
    printed for plugin/release-keys.txt."""
    if len(args) != 1:
        print("usage: sommelier.py release-keygen <secret key file (outside any repo; keep it offline)>")
        return 2
    path = os.path.abspath(args[0])
    if os.path.exists(path):
        print("refusing: the file exists (never overwritten)")
        return 2
    import secrets
    sk = secrets.token_bytes(32)
    fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(f"ed25519-secret {sk.hex()}\n")
    print(f"secret key written: {fwd(path)} (keep it offline; a GitHub environment secret for release.yml is optional)")
    print(f"add this line to plugin/{RELEASE_KEYS}:")
    print(f"ed25519 {_signer().public_key(sk).hex()} release key {time.strftime('%Y-%m-%d')}")
    return 0


def cmd_sign_latest(P, args):
    """sign-latest <LATEST> --sign-key F | --sign-key-env NAME: (re)write the signature line of LATEST."""
    a = _args(args, ("--sign-key", "--sign-key-env"), ())
    if len(a["_"]) != 1:
        print("usage: sommelier.py sign-latest <LATEST file> --sign-key <file> | --sign-key-env <NAME>")
        return 2
    try:
        secret = _secret_key(a)
        L = parse_latest(open(a["_"][0], encoding="utf-8").read())
    except (OSError, ValueError) as e:
        print(f"sign-latest: {e}")
        return 2
    if not secret:
        print("sign-latest: needs --sign-key or --sign-key-env")
        return 2
    _write_text(a["_"][0], L["line"] + "\n" + _sig_line(secret, L["line"]))
    pub = _signer().public_key(secret).hex()
    print("signed" + ("" if pub in release_keys() else f" (note: key {pub[:12]}... is not pinned in this plugin)"))
    return 0


# ---------------------------------------------------------------- prerequisites, setup, onboarding, configure
def probe_python(cmd):
    """Can `cmd` (the `python` option: a name on PATH or an absolute path) run the plugin? Detects the Windows
    Microsoft Store stub (an App Execution Alias that prints a message and exits 9009). -> dict."""
    import shutil
    import subprocess
    cmd = (cmd or "").strip()
    if not cmd or cmd.startswith("${"):
        return {"ok": False, "cmd": cmd, "reason": "not set"}
    exe = cmd if os.path.isabs(cmd) and os.path.exists(cmd) else shutil.which(cmd)
    if not exe:
        return {"ok": False, "cmd": cmd, "reason": "not found (not on PATH)"}
    try:
        p = subprocess.run([exe, "-I", "-c", "import sys;print('%d.%d.%d' % sys.version_info[:3]);print(sys.executable)"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=20)
    except (OSError, subprocess.SubprocessError) as e:
        return {"ok": False, "cmd": cmd, "path": exe, "reason": f"failed to run ({type(e).__name__})"}
    text = p.stdout + p.stderr
    if p.returncode == 9009 or "Microsoft Store" in text or (p.returncode and "windowsapps" in exe.lower()):
        return {"ok": False, "cmd": cmd, "path": exe, "reason": "Microsoft Store shortcut (stub python)", "stub": True}
    low = text.lower()
    if p.returncode and ("xcode-select" in low or "xcrun" in low or "developer tools" in low
                         or "command line tools" in low or fwd(exe) == "/usr/bin/python3" and sys.platform == "darwin"):
        return {"ok": False, "cmd": cmd, "path": exe, "stub": True,
                "reason": "macOS developer-tools shim (/usr/bin/python3, developer tools not installed): `xcode-select --install` or "
                          "install from python.org and save that python3's absolute path"}
    lines = p.stdout.split()
    if p.returncode or not lines:
        return {"ok": False, "cmd": cmd, "path": exe, "reason": f"exit code {p.returncode}"}
    ver = _vtuple(lines[0])
    real = lines[1] if len(lines) > 1 else exe
    if ver < MIN_PY:
        return {"ok": False, "cmd": cmd, "path": real, "version": lines[0],
                "reason": f"Python {lines[0]}: {MIN_PY[0]}.{MIN_PY[1]} or newer needed"}
    return {"ok": True, "cmd": cmd, "path": real, "version": lines[0]}


def recommended_python():
    """The value to store in the `python` option on every OS: the absolute path of the interpreter running now (it
    runs, so it is not a stub; an absolute path does not depend on PATH, which differs for GUI-launched apps on macOS
    and resolves `python3` to the developer-tools shim there, or to the Microsoft Store stub on Windows)."""
    return fwd(sys.executable)


def python_plan(opt):
    """(change?, value, reason) for the `python` option (beginner review M3: a working value is never rewritten;
    macOS: a bare name is replaced, because GUI launches resolve it to /usr/bin/python3)."""
    rec = recommended_python()
    if not opt or opt.startswith("${"):
        return True, rec, "not set"
    pr = probe_python(opt)
    if not pr["ok"]:
        return True, rec, pr["reason"]
    if sys.platform == "darwin" and not os.path.isabs(opt):
        return True, rec, "macOS apps have a different PATH: a bare name may resolve to /usr/bin/python3"
    return False, opt, ""


def _claude_version():
    import shutil
    import subprocess
    exe = shutil.which("claude")
    if not exe:
        return None, None
    try:
        p = subprocess.run([exe, "--version"], capture_output=True, text=True, timeout=30)
        return exe, (re.search(r"\d+\.\d+\.\d+", p.stdout) or [None])[0]
    except (OSError, subprocess.SubprocessError):
        return exe, None


def _writable(path):
    probe = path
    while probe and not os.path.exists(probe):
        nxt = os.path.dirname(probe)
        if nxt == probe:
            break
        probe = nxt
    return bool(probe) and os.access(probe, os.W_OK)


def prereqs(P, a, show=True):
    """[(ok, blocking, text)] for setup --check (design-v2 B9 step 1)."""
    rows = []
    v = sys.version_info
    rows.append((v[:2] >= MIN_PY, True, f"Python {v[0]}.{v[1]}.{v[2]} ({fwd(sys.executable)})"
                 + ("" if v[:2] >= MIN_PY else f": {MIN_PY[0]}.{MIN_PY[1]} or newer needed")))
    opt = python_setting(a)
    if opt and not opt.startswith("${"):
        pr = probe_python(opt)
        rows.append((pr["ok"], True, f"plugin option python = {opt}: " + (f"OK (Python {pr.get('version')})" if pr["ok"]
                                                                       else pr["reason"])))
    rec = recommended_python()
    rows.append((True, False, f"Recommended python value: {rec}"))
    rows.append((_writable(P.root), True, f"personal folder {fwd(P.root)} is writable" if _writable(P.root)
                 else f"cannot write to the personal folder {fwd(P.root)}"))
    src = source_of(P, a.get("--source"))
    if a.get("--offline") or a.get("--tarball") or not src.startswith("github:"):
        rows.append((True, False, "internet check skipped (offline / local release)"))
    else:
        try:
            _https_get("https://github.com", 2 * 1024 * 1024, timeout=10)
            rows.append((True, True, "github.com reachable (needed for knowledge updates)"))
        except Exception as e:
            rows.append((False, True, f"github.com not reachable ({type(e).__name__}): cannot download the knowledge"))
    import shutil
    rows.append((True, False, "git found (optional)" if shutil.which("git") else "git not found (optional: works without it)"))
    exe, cv = _claude_version()
    if exe and cv:
        good = _vtuple(cv) >= MIN_CLAUDE
        rows.append((good, False, f"Claude Code {cv}" + ("" if good else
                    f": {'.'.join(map(str, MIN_CLAUDE))} or newer needed (the plugin will not load)")))
    else:
        rows.append((True, False, "no claude command (desktop app etc.): plugin options are in the /plugin menu"))
    if show:
        for ok, blocking, text in rows:
            print(f"[{'OK' if ok else ('BLOCKED' if blocking else 'WARN')}] {text}")
    return rows


PERSONAL_README = """# sommelier personal folder

This folder holds your own settings. Unlike the common knowledge (common/), updates never change it, and uninstall
does not delete it.

- `config.json`: onboarding answers (kinds of work, language, hints, install reminder, GitHub backup)
- `rules/`: rules (followed in every session; only `always: yes` ones are injected into sessions)
- `decisions/`: decisions (what you picked last time for a given situation)
- `choices.yaml`: adopted / rejected record
- `entries/`: entries you or Claude researched and added (`status: watch` + `origin: auto-research` = not verified)
- `gaps.json`: requests the knowledge base had no answer for, and what became of them
- `prefs.json`: choice mode (ask/auto) and gap research (ask/auto), model advice (on/auto/off), compact advice (on/off)
- `taxonomy.yaml`: extra search words, e.g. in your own language (`words:` per tag, `entries:` per entry)
- `i18n/<lang>/lang.json`: an optional language pack (stop words, word endings; see the repo's docs/SCHEMA.md)
- `evals/`: your own lookup test questions, weights per kind of work
- `proposals/`: proposals made to you (awaiting a decision)

Backup: copy just this `personal/` folder (a synced folder such as OneDrive or a private git repository also works).
"""


def _manifest(P):
    return _read_json(P.manifest, {"created": [], "gitignore_added": [], "version": 1})


def _settings_needed(P, a):
    """The plugin settings a setup with these options leaves to save (shown in the preview and after the run)."""
    nxt = []
    change, val, why = python_plan(python_setting(a))
    if change:
        nxt.append(f"save the python value {val} ({why})")
    now = os.path.abspath(os.path.expanduser(saved_option("root") or default_root()))
    if os.path.normcase(P.root) != os.path.normcase(now):
        nxt.append(f"save the root value {fwd(P.root)} (until then new sessions look in {fwd(now)})")
    if nxt:
        print("Plugin settings needed (after the user's yes run `sommelier.py configure`, or /plugin → sommelier → "
              "Configure; then restart Claude Code): " + "; ".join(nxt))
    else:
        print("Plugin settings: nothing to change (the python setting works, so it stays as is)")


def cmd_setup(P, args):
    a = _args(args, ("--source", "--tarball", "--sha256", "--tag", "--python"),
              ("--check", "--dry-run", "--offline", "--use-existing", "--no-update"))
    print(f"sommelier setup (personal folder: {fwd(P.root)}; plugin v{plugin_version()})")
    rows = prereqs(P, a)
    blocked = [t for ok, b, t in rows if b and not ok]
    if a.get("--check"):
        print("Result: " + ("passed" if not blocked else f"{len(blocked)} blocked (fix the [BLOCKED] items above first)"))
        return 1 if blocked else 0
    if blocked:
        print("Setup stopped: fix the [BLOCKED] items first. Install Python: https://www.python.org/downloads/ "
              "(Windows: tick 'Add python.exe to PATH' in the installer; macOS: the python.org installer or "
              "`xcode-select --install`; Linux: the distribution's python3 package)")
        return 1
    existing = os.path.isdir(P.root) and any(os.scandir(P.root))
    if existing and not (os.path.isdir(P.personal) or os.path.exists(P.manifest) or a.get("--use-existing")):
        print(f"Stopped: {fwd(P.root)} is another folder that is not empty. Pick a new folder, or --use-existing to use this one")
        return 1
    foreign = foreign_names(P)
    if foreign:
        print(f"Stopped: {fwd(P.root)} already holds folders/files with names sommelier uses: {', '.join(foreign)}. "
              "sommelier never deletes or changes them. Rename them (e.g. common → common-mine) or pick another folder.")
        return 1
    plan = []
    for d in (P.root, P.personal, *(os.path.join(P.personal, s) for s in
                                    ("rules", "decisions", "entries", "evals", "proposals")), P.logs, P.state):
        if not os.path.isdir(d):
            plan.append(("dir", d))
    readme = os.path.join(P.personal, "README.md")
    if not os.path.exists(readme):
        plan.append(("file", readme))
    if not os.path.exists(P.config):
        plan.append(("file", P.config))
    gi = os.path.join(P.root, ".gitignore")
    have = open(gi, encoding="utf-8").read().splitlines() if os.path.exists(gi) else []
    add = [ln for ln in GITIGNORE_LINES if ln not in have]
    if add:
        plan.append(("gitignore", gi))
    if a.get("--dry-run"):
        print("To do:")
        for kind, p in plan:
            print(f"  - {'create folder' if kind == 'dir' else 'create file' if kind == 'file' else 'add lines to .gitignore ' + ', '.join(add)}:"
                  f" {fwd(p)}")
        print(f"  - download the common knowledge: {fwd(source_of(P, a.get('--source')) if not a.get('--tarball') else a['--tarball'])}"
              + (" (skipped)" if a.get("--no-update") else ""))
        print("  - ~/.claude settings files are not touched (the hooks come with the plugin)")
        _settings_needed(P, a)
        print("(preview: nothing was changed)")
        return 0
    man = _manifest(P)
    for kind, p in plan:
        if kind == "dir":
            os.makedirs(p, exist_ok=True)
            man["created"].append(fwd(os.path.relpath(p, P.root)) + "/" if p != P.root else "./")
        elif p == readme:
            _write_text(p, PERSONAL_README)
            man["created"].append("personal/README.md")
        elif p == P.config:
            _write_json(p, {"created": time.strftime("%Y-%m-%d"), "language": "en", "hints": True,
                            "install_reminder": True, "github_backup": False, "work": []})
            man["created"].append("personal/config.json")
        else:
            with open(gi, "a", encoding="utf-8", newline="\n") as fh:
                if have and have[-1].strip():
                    fh.write("\n")
                fh.write("# sommelier (local, not synced)\n" + "\n".join(add) + "\n")
            man["gitignore_added"] += add
            if not have:
                man["created"].append(".gitignore")
    man["setup_at"] = time.strftime("%Y-%m-%d %H:%M")
    man["created"] = sorted(set(man["created"]))
    man["owned"] = list(OWNED_NAMES)          # none of them existed as the user's (checked above)
    _write_json(P.manifest, man)
    if a.get("--source"):                     # the user's explicit choice: the daily update uses it too
        cfg = config(P)
        cfg["update_source"] = a["--source"] if a["--source"].startswith("github:") else os.path.abspath(
            os.path.expanduser(a["--source"]))
        _write_json(P.config, cfg)
    if not a.get("--no-update"):
        res = do_update(P, a.get("--source"), a.get("--tarball"), a.get("--sha256"), a.get("--tag"))
        res["shown"] = True
        st = _read_json(P.maint, {})
        st["update_at"], st["update"] = time.time(), res
        _write_json(P.maint, st)
        print(f"Common knowledge: {res['status']}: {res.get('msg', '')}")
        if res["status"] not in ("ok", "same"):
            return 1
    _settings_needed(P, a)
    return 0


# setup's "recommended" answer: Claude does by itself what it can. Installs, settings changes and deletions are asked in any case.
RECOMMENDED = {"--choice": "auto", "--research": "auto", "--advice": "auto", "--share": "on", "--hints": "on",
               "--install-reminder": "on", "--compact-tip": "on", "--plugin-update": "auto"}


def cmd_onboard(P, args):
    a = _args(args, ("--work", "--language", "--hints", "--install-reminder", "--github", "--share", "--rule", "--choice",
                     "--research", "--advice", "--compact-tip", "--plugin-update", "--preset"), ())
    if not os.path.isdir(P.personal):
        print("Run setup first")
        return 1
    cfg = config(P)
    yes = ("on", "yes", "true", "1", "y")
    if a.get("--preset"):
        if a["--preset"] != "recommended":
            print("--preset: recommended")
            return 2
        a = {**RECOMMENDED, **a}                  # an option named next to the preset wins
    for k, ok in (("--research", ("ask", "auto")), ("--advice", ("on", "auto", "off")), ("--compact-tip", ("on", "off")),
                  ("--plugin-update", ("auto", "ask"))):
        if a.get(k) and a[k] not in ok:
            print(f"{k}: {' or '.join(ok)}")
            return 2
    if a.get("--work") is not None:
        work = [w.strip() for w in a["--work"].split(",") if w.strip()]
        bad = [w for w in work if w not in WORK_DOMAINS]
        if bad:
            print(f"Unknown kind of work: {', '.join(bad)} (available: {', '.join(WORK_DOMAINS)})")
            return 2
        cfg["work"] = work
        cov = os.path.join(P.personal, "evals", "coverage.yaml")
        if work and not os.path.exists(cov):
            _write_text(cov, "# Personal coverage weights (onboarding): 3 = main work. Cells: common evals/coverage.yaml\n"
                        + "".join(f"{w}:\n  weight: 3\n" for w in work))
    if a.get("--choice") and a["--choice"] not in ("ask", "auto"):
        print("--choice: ask or auto")
        return 2
    if a.get("--language"):
        if not re.fullmatch(r"[A-Za-z]{2,3}(?:-[A-Za-z0-9]{2,8})?", a["--language"]):
            print("--language: a code such as en, ko or pt-BR")
            return 2
        cfg["language"] = a["--language"]
    if a.get("--choice"):
        done = engine(P).update_prefs(lambda d: d.update(choice_mode=a["--choice"]))
        print(f"Choosing tools: {a['--choice']}" if done else "Choosing tools: not saved, personal/prefs.json cannot be read")
    for k, name in (("research", "Nothing known about a task"), ("advice", "Model and effort")):
        if a.get("--" + k):
            done = engine(P).update_prefs(lambda d: d.update({k: a["--" + k]}))
            said = {"on": "suggest only", "off": "say nothing"}.get(a["--" + k], a["--" + k])
            print(f"{name}: {said}" if done else f"{name}: not saved, personal/prefs.json cannot be read")
    if a.get("--compact-tip"):
        done = engine(P).update_prefs(lambda d: d.update(compact_tip=a["--compact-tip"]))
        print(f"Advice to compact: {a['--compact-tip']}" if done else "Advice to compact: not saved, personal/prefs.json cannot be read")
    if a.get("--hints"):
        cfg["hints"] = a["--hints"].lower() in yes
    if a.get("--install-reminder"):
        cfg["install_reminder"] = a["--install-reminder"].lower() in yes
    if a.get("--plugin-update"):
        cfg["plugin_update"] = a["--plugin-update"]
        print(f"Plugin updates: {'by themselves' if a['--plugin-update'] == 'auto' else 'only when asked'}")
    if a.get("--github"):
        cfg["github_backup"] = a["--github"].lower() in yes
    if a.get("--share"):
        on = "on" if a["--share"].lower() in yes else "off"
        done = engine(P).update_prefs(lambda d: d.update(share=on, share_told=time.time()))
        print(f"Sharing: {on}" if done else "Sharing: not saved, personal/prefs.json cannot be read (nothing is shared)")
    cfg["onboarded"] = time.strftime("%Y-%m-%d")
    _write_json(P.config, cfg)
    print(f"Saved: {fwd(P.config)}")
    own = [f for f in sorted(os.listdir(os.path.join(P.personal, "rules"))) if "language" in f and f.endswith(".md")
           and f != "rule-answer-language.md"] if os.path.isdir(os.path.join(P.personal, "rules")) else []
    if own and not a.get("--rule") and a.get("--language"):
        print(f"Answer language: the user's own rule {own[0][:-3]} stays as it is; change it there if it says something else")
    elif a.get("--rule", "language" if a.get("--language") else "") == "language":
        lang = cfg.get("language", "en")
        name = lang_name(lang)
        p = os.path.join(P.personal, "rules", "rule-answer-language.md")
        _write_text(p, f"""---
id: rule-answer-language
type: rule
title: Answer the user in {name}
summary: Think, work, write notes and brief subagents in English; every reply, question and report shown to the user is in {name}.
keywords: [answer language, reply language, language, {name.lower()}]
tags:
  activity: [meta]
  object: [claude-code]
  technique: [prompting]
status: active
always: yes
applies_when: every session
last_verified: {time.strftime('%Y-%m-%d')}
---
## What
The user chose this during sommelier onboarding ({time.strftime('%Y-%m-%d')}).
""")
        print(f"Rule saved: {fwd(p)}")
    elif a.get("--rule") not in (None, "none"):
        print(f"Unknown rule template: {a['--rule']} (available: language, none)")
        return 2
    rc, out = run_child(P, ["check"])
    print("check: " + (out.strip().splitlines() or [""])[0])
    return rc


def cmd_configure(P, args):
    """Save plugin options with `claude plugin configure <id> --values-stdin` (docs: plugins/cli-reference). Run only
    after the user's yes; prints the manual route when the claude command is not on PATH."""
    import shutil
    import subprocess
    a = _args(args, ("--python", "--root"), ("--dry-run",))
    vals = {k: a[f"--{k}"] for k in ("python", "root") if a.get(f"--{k}")}
    if not vals:
        print("usage: sommelier.py configure [--python P] [--root R] [--dry-run]")
        return 2
    if "python" in vals and not probe_python(vals["python"])["ok"]:
        print(f"Stopped: python={vals['python']} cannot run ({probe_python(vals['python'])['reason']})")
        return 1
    payload = json.dumps(vals, ensure_ascii=False)
    exe = shutil.which("claude")
    if a.get("--dry-run") or not exe:
        print(("No claude command, set it by hand: in /plugin → sommelier → Configure " if not exe else "Command to run: ")
              + (", ".join(f"{k} = {v}" for k, v in vals.items()) if not exe else
                 f"echo '{payload}' | claude plugin configure {PLUGIN_ID} --values-stdin"))
        return 0 if exe or a.get("--dry-run") else 1
    p = subprocess.run([exe, "plugin", "configure", PLUGIN_ID, "--values-stdin"], input=payload, text=True,
                       capture_output=True, encoding="utf-8", errors="replace", timeout=120)
    print((p.stdout + p.stderr).strip())
    if p.returncode == 0:
        print("Applies after restarting Claude Code.")
    return p.returncode


# ---------------------------------------------------------------- doctor (plugin layout)
def cmd_doctor(P, args):
    a = _args(args, ("--python",), ())
    ok, warn, note = "[OK]", "[WARN]", "[NOTE]"
    issues = [0]

    def say(tag, text, fix=None):
        print(f"{tag} {text}")
        if fix:
            issues[0] += 1
            for ln in fix.splitlines():
                print(f"       → {ln}")

    print("sommelier diagnosis (read-only: changes nothing. → lines are fixes to apply after the user's yes)")
    v = sys.version_info
    say(ok if v[:2] >= MIN_PY else warn, f"Python {v[0]}.{v[1]}.{v[2]} ({fwd(sys.executable)})",
        None if v[:2] >= MIN_PY else "install Python 3.9 or newer: https://www.python.org/downloads/")
    opt = python_setting(a)
    if opt and not opt.startswith("${"):
        pr = probe_python(opt)
        change, val, why = python_plan(opt)
        say(ok if not change else warn, f"python setting the hooks use = {opt}: " + (f"Python {pr.get('version')}" if pr["ok"]
                                                                            else pr["reason"]),
            None if not change else f"save the python value {val} ({why}; sommelier.py configure --python ...)")
        if not change and not os.path.isabs(opt):
            say(note, "the python setting is a bare name: it works but depends on PATH (an absolute path is recommended, optional)")
    else:
        say(warn, "the python setting the hooks use is empty: the hooks do not run",
            f"save the python value {recommended_python()} (sommelier.py configure --python ...)")
    src_now = source_of(P)
    if src_now != DEFAULT_SOURCE:
        say(note, f"knowledge source is not the default: {_ascii(src_now, 120)} (chosen with setup --source)")
    for name in IGNORED_ENV:
        say(note, f"environment variable {name} is not in the user settings file's env, so it is ignored (project settings cannot change it)")
    if not release_keys():
        say(warn, f"no release signing key in the plugin ({RELEASE_KEYS}): knowledge updates will be refused",
            "reinstall the plugin from a public release (normal for a development build)")
    root, src = P.root, ROOT_SRC[0]
    say(ok if os.path.isdir(root) else warn, f"personal folder {fwd(root)} (from: {src})",
        None if os.path.isdir(root) else "run setup first")
    lock = _read_json(P.lock, {})
    if not os.path.isdir(os.path.join(P.common, "entries")):
        say(warn, "no common knowledge", "sommelier.py update (needs internet)")
    else:
        age = (time.time() - float(lock.get("fetched_at") or 0)) / 86400
        say(ok if age <= STALE_DAYS else warn, f"common knowledge {lock.get('release', '?')} (downloaded {int(age)} days ago, "
            f"{lock.get('files', '?')} files, source {lock.get('source', '?')})",
            None if age <= STALE_DAYS else "download again with sommelier.py update (if it fails, see the update record below)")
    st = _read_json(P.maint, {})
    up = st.get("update") or {}
    if up.get("status") in ("fail", "hold"):
        say(warn, f"last update {up['status']}: {up.get('msg', '')}", "try again with sommelier.py update")
    hooks = _read_json(os.path.join(PLUGIN_DIR, "hooks", "hooks.json"), {}).get("hooks", {})
    events = {e: g for e, g in hooks.items()}
    missing = [e for e in ("SessionStart", "UserPromptSubmit", "PostToolUse") if e not in events]
    matcher = ""
    for g in events.get("PostToolUse", []):
        matcher = g.get("matcher", "")
    pw = "PowerShell" in matcher.split("|")
    say(ok if not missing and pw else warn, "plugin hooks: " + (", ".join(events) or "none")
        + f" (PostToolUse matcher {matcher or '-'})", None if not missing and pw else "reinstall the plugin")
    say(ok if hints_on(P) else note, "hints " + ("on" if hints_on(P) else "off (option hints or personal/config.json)"))
    if os.path.isdir(os.path.join(P.common, "entries")):
        rc, out = run_child(P, ["check"])
        say(ok if rc == 0 else warn, "check (common + personal): " + (out.strip().splitlines() or ["?"])[0][:140],
            None if rc == 0 else "fix the problems in personal entries (personal/): sommelier.py check -v")
        import subprocess
        t0 = time.time()
        try:
            env = dict(os.environ, ONTOLOGY_NO_LOG="1")
            env["CLAUDE_PLUGIN_OPTION_ROOT"] = P.root
            subprocess.run([sys.executable, "-I", SELF_PY, "hook", "prompt"], capture_output=True, timeout=30, env=env,
                           input=json.dumps({"session_id": "doctor-latency", "prompt": "make me a landing page design"}).encode())
            ms = int((time.time() - t0) * 1000)
            say(ok if ms < 400 else note, f"prompt hook latency {ms} ms (target about 200 ms; the first run can be slower while it builds its cache)")
        except Exception as e:
            say(warn, f"prompt hook failed to run: {type(e).__name__}")
    legacy = []
    for name in ("settings.json", "settings.local.json"):
        sp = os.path.join(os.environ.get("CLAUDE_CONFIG_DIR") or os.path.join(os.path.expanduser("~"), ".claude"), name)
        try:
            txt = open(sp, encoding="utf-8").read()
        except OSError:
            continue
        if re.search(r"onto\.py (?:suggest|touch)|session_start\.sh", txt):
            legacy.append(name)
    if legacy:
        say(note, f"old manual hooks remain in {', '.join(legacy)}: while on together with the plugin, hints appear twice",
            "remove the old hooks as in docs/migration.md (a settings change: after the user's yes)")
    if os.path.isdir(os.path.join(P.root, ".git")):
        import shutil
        say(note, "the personal folder is a git repository" + ("" if shutil.which("git") else " (no git command)"))
    if os.path.isdir(os.path.join(P.common, "entries")):
        import runpy
        E = engine(P)
        try:
            if not os.path.exists(E.usage_path()):
                say(note, "no usage record yet (normal for a new install: it builds up from the next session)")
            else:
                g = runpy.run_path(os.path.join(SCRIPTS, "onto_doctor.py"), init_globals=vars(E))
                g["usage_section"](say, ok, warn)
        except Exception as e:
            say(note, f"usage analysis skipped ({type(e).__name__})")
        say(ok, f"choice mode: {'ask every time (ask)' if E.choice_mode() == 'ask' else 'automatic (auto)'}")
    print(f"Summary: {issues[0]} suggested fix(es)" + (" (each applied only after the user's yes)" if issues[0] else " - no problems"))
    return 0


# ---------------------------------------------------------------- uninstall
def cmd_uninstall(P, args):
    """Remove only what setup and the hooks created: common/, common.prev/, common.lock, state/, the install
    manifest, the .gitignore lines setup added, setup's own README/config if unchanged; logs/ only with --purge-logs;
    personal/ only with --delete-personal <the same root path>. Backup zip first. Dry run without --yes."""
    import zipfile
    a = _args(args, ("--delete-personal",), ("--yes", "--purge-logs"))
    if not os.path.isdir(P.root):
        print(f"No personal folder: {fwd(P.root)} (nothing to remove)")
        return 0
    delete_personal = bool(a.get("--delete-personal"))
    if delete_personal and os.path.normcase(os.path.abspath(os.path.expanduser(a["--delete-personal"]))) \
            != os.path.normcase(P.root):
        print("Stopped: --delete-personal must be followed by the exact personal folder path once more")
        return 2
    man = _manifest(P)
    foreign = foreign_names(P, man)
    # only what sommelier owns (round 6, M2): never a common/ or state/ of the user's; of state/, only this PC's part;
    # the install record stays until the personal folder goes too (a later full removal still knows what setup made)
    owned = [os.path.join(P.root, n) for n in OWNED_NAMES if n != "state" and n not in foreign]
    if "state" not in foreign:
        owned.append(P.state)
    remove = [p for p in owned + ([P.manifest] if delete_personal else []) if os.path.exists(p)]
    if a.get("--purge-logs") and os.path.isdir(P.logs):
        remove.append(P.logs)
    if delete_personal and os.path.isdir(P.personal):
        remove.append(P.personal)
    backup = [p for p in remove if p in (P.logs, P.personal)]
    print("sommelier uninstall (" + ("running" if a.get("--yes") else "preview: nothing is deleted") + ")")
    for p in remove:
        print(f"  - delete: {fwd(p)}")
    if man.get("gitignore_added"):
        print(f"  - remove the lines setup added to .gitignore: {', '.join(man['gitignore_added'])}")
    for n in foreign:
        print(f"  - keep: {fwd(os.path.join(P.root, n))} (not created by sommelier)")
    print(f"  - keep: {fwd(P.personal)}" if not delete_personal else "  - delete the personal folder too (after a backup)")
    if not a.get("--purge-logs") and os.path.isdir(P.logs):
        print(f"  - keep: {fwd(P.logs)} (--purge-logs to delete)")
    print(f"  - the plugin itself last: close every Claude Code window and run `claude plugin uninstall {PLUGIN_ID}` and "
          "`claude plugin marketplace remove sommelier` in a terminal (or the /plugin menu of a new session). This command "
          "does not change ~/.claude settings")
    if not a.get("--yes"):
        return 0
    if backup:
        zp = os.path.join(os.path.dirname(P.root), f"sommelier-backup-{time.strftime('%Y%m%d-%H%M%S')}.zip")
        with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
            for b in backup:
                for dp, _, fns in os.walk(b):
                    for f in fns:
                        full = os.path.join(dp, f)
                        z.write(full, os.path.relpath(full, P.root))
        print(f"Backup: {fwd(zp)}")
    for p in remove:
        if os.path.isdir(p):
            _rmtree(p)
        else:
            try:
                os.remove(p)
            except OSError:
                pass
    try:                                          # state/ itself only when nothing of another PC is left in it
        if "state" not in foreign and os.path.isdir(os.path.join(P.root, "state")) and not os.listdir(
                os.path.join(P.root, "state")):
            os.rmdir(os.path.join(P.root, "state"))
    except OSError:
        pass
    gi = os.path.join(P.root, ".gitignore")
    if man.get("gitignore_added") and os.path.exists(gi):
        keep = [ln for ln in open(gi, encoding="utf-8").read().splitlines()
                if ln not in man["gitignore_added"] and ln != "# sommelier (local, not synced)"]
        if any(ln.strip() for ln in keep):
            _write_text(gi, "\n".join(keep).rstrip() + "\n")
        elif ".gitignore" in man.get("created", []):
            os.remove(gi)
    # setup's own folders, now empty, go too (never a folder with the user's files in it)
    for rel in sorted(man.get("created", []), key=len, reverse=True):
        if rel.endswith("/") and rel != "./":
            d = os.path.join(P.root, rel.rstrip("/"))
            try:
                if os.path.isdir(d) and not os.listdir(d):
                    os.rmdir(d)
            except OSError:
                pass
    try:
        if not os.listdir(P.root) and ("./" in man.get("created", []) or delete_personal):
            os.rmdir(P.root)
            print(f"Also deleted the empty personal folder: {fwd(P.root)}")
    except OSError:
        pass
    print("Done. Left: " + (", ".join(sorted(os.listdir(P.root))) if os.path.isdir(P.root) else "nothing"))
    return 0


# ---------------------------------------------------------------- main
def _args(args, valued, flags):
    out = {"_": []}
    i = 0
    while i < len(args):
        x = args[i]
        if x in valued and i + 1 < len(args):
            out[x] = args[i + 1]
            i += 2
            continue
        if x in flags:
            out[x] = True
        else:
            out["_"].append(x)
        i += 1
    return out


ROOT_SRC = ["default"]
PASS_THROUGH = {"find", "show", "advice", "needs", "gap", "learn", "research", "used", "share", "notes", "tidy", "standard", "mode", "adopt", "check", "eval", "stats", "coverage", "stale", "inventory"}


def main(argv):
    """The command line; output into a closed pipe (`... | head`) ends quietly (same rule as onto.py)."""
    try:
        rc = _main(argv)
        sys.stdout.flush()
        return rc
    except OSError:
        if not stdout_closed():
            raise
        return 1


def stdout_closed():
    """True when the reader of our output has gone (POSIX: EPIPE, Windows: EINVAL), found by writing one newline past
    Python's buffers. Points stdout at the null device then, so the interpreter's own flush at exit does not fail."""
    try:
        os.write(sys.stdout.fileno(), b"\n")
        return False
    except (OSError, ValueError):
        try:
            os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
        except (OSError, ValueError):
            pass
        return True


def _main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    if hasattr(sys.stdin, "reconfigure"):
        sys.stdin.reconfigure(encoding="utf-8")
    root_arg = None
    if len(argv) >= 2 and argv[0] == "--root":
        root_arg, argv = argv[1], argv[2:]
    root, ROOT_SRC[0] = resolve_root(root_arg)
    P = Paths(root)
    cmd, args = (argv[0] if argv else "--help"), argv[1:]
    if cmd == "hook":
        return cmd_hook(P, args)
    if cmd in PASS_THROUGH:
        recover(P)
        if not os.path.isdir(os.path.join(P.common, "entries")):
            print(f"No common knowledge ({fwd(P.common)}): run `sommelier.py setup` (or update) first")
            return 1
        os.environ["SOMMELIER_LOOKUP"] = lookup_command(P)      # printed where a subagent has to run a command itself
        E = engine(P)
        return E.main(["onto.py", cmd] + args) or 0
    fn = {"setup": cmd_setup, "onboard": cmd_onboard, "configure": cmd_configure, "doctor": cmd_doctor,
          "update": cmd_update, "status": cmd_status, "uninstall": cmd_uninstall, "pack-knowledge": cmd_pack,
          "release-keygen": cmd_keygen, "sign-latest": cmd_sign_latest,
          "maintain": lambda P_, a_: cmd_maintain(P_)}.get(cmd)
    if fn:
        return fn(P, args)
    if cmd == "paths":
        print(json.dumps({"root": fwd(P.root), "root_source": ROOT_SRC[0], "common": fwd(P.common),
                          "personal": fwd(P.personal), "logs": fwd(P.logs), "state": fwd(P.state),
                          "plugin": fwd(PLUGIN_DIR), "python": fwd(sys.executable), "version": plugin_version()},
                         ensure_ascii=False, indent=1))
        return 0
    if cmd == "core":
        print(render_core(P))
        return 0
    if cmd == "verify-selftest":                 # the Ed25519 code against the RFC 8032 vectors
        res = _signer().selftest()
        for name, good in res:
            print(f"[{'PASS' if good else 'FAIL'}] {name}")
        return 0 if all(g for _, g in res) else 1
    print(__doc__)
    return 0
