"""`onto.py export-common <dest>`, `onto.py leak-scan <dir>`, `onto.py selftest`: the common-layer release and its
privacy gate, plus a network-free self test for CI on Windows, macOS and Linux. Run by onto.py through runpy with the
engine's globals (ROOT, host, load_entries ...), like onto_doctor.py, so the hooks never load this file."""
# flake8: noqa  (ROOT, ROOT_FWD, PERSONAL, host, load_raw_entries ... come from the engine's globals, onto_lib.py)
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

# ---------------------------------------------------------------- export-common
# The common layer (design-v2 B2): knowledge entries, taxonomy, base evals, engine, skill, docs, video notes.
# Never: personal/ (choices, rules, decisions, personal entries/evals, inventory, usage, lookup log, prefs),
# inventory/, feedback/, proposals/ and reports/ (mixed personal and common; triaged in Phase 2), and the personal
# repo's README.md/CLAUDE.md (the common repo has its own).
# The export is always in the split layout of the common repo (design-v2 B3):
#   knowledge/  data only: entries/, taxonomy.yaml, sources.md, evals/ (base queries, held-out, thresholds, coverage),
#               research/ (briefs, video queue and notes), INDEX.md (generated)
#   plugin/     the engine: scripts/, skill/, CORE.md (Phase 3 adds .claude-plugin/ and hooks/ here)
#   docs/       SCHEMA.md, MAINTENANCE.md, os-matrix.md
# The source may be flat (the personal repo: everything under ROOT) or split (the common repo itself: ROOT is
# knowledge/, ENGINE is plugin/, their parent holds docs/ and the dotfiles).
EXPORT_KNOWLEDGE = ("entries", "taxonomy.yaml", "needs.yaml", "reviews.txt", "sources.md", "evals/queries.txt", "evals/heldout.txt",
                    "evals/needs.txt", "evals/heldout-needs.txt",
                    "evals/thresholds.json", "evals/coverage.yaml", "research/eval_brief.md",
                    "research/integrate_brief.md", "research/video_brief.md", "research/video-queue.md",
                    "research/videos")
EXPORT_ENGINE = ("scripts", "skills", "skill", "CORE.md", ".claude-plugin", "hooks")   # skill/: flat (old) layout
EXPORT_DOCS = (("SCHEMA.md", "SCHEMA.md"), ("MAINTENANCE.md", "MAINTENANCE.md"), ("evals/os-matrix.md", "os-matrix.md"),
               ("docs/plugin.md", "plugin.md"), ("docs/migration.md", "migration.md"))
EXPORT_TOP = (".gitattributes", ".gitignore", ".claude-plugin")
EXPORT_SKIP = re.compile(r"(?:^|/)(?:__pycache__|\.pytest_cache|\.git)(?:/|$)|\.pyc$|\.tmp$|(?:^|/)\.DS_Store$")
ROOT_PLACEHOLDER = "<ontology-root>"


def _export_plan(dest):
    """[(source path, dest path)] for every exported file or folder, flat or split source."""
    flat = os.path.normcase(os.path.abspath(ENGINE)) == os.path.normcase(os.path.abspath(ROOT))
    top = ROOT if flat else os.path.dirname(ENGINE)
    plan = [(Path(ROOT, r), Path(dest, "knowledge", r)) for r in EXPORT_KNOWLEDGE]
    plan += [(Path(ENGINE, r), Path(dest, "plugin", r)) for r in EXPORT_ENGINE]
    plan += [(Path(top, src if flat else os.path.join("docs", name)), Path(dest, "docs", name))
             for src, name in EXPORT_DOCS]
    plan += [(Path(top, r), Path(dest, r)) for r in EXPORT_TOP]
    return plan


# Only files git tracks are exported (security review round 6, M1: the working tree also holds untracked notes, and a
# UTF-16 file written by PowerShell 5.1 was copied without being scanned). Only these file types are exported; the
# leak scan refuses any other type and any file that is not UTF-8.
EXPORT_EXT = (".md", ".yaml", ".yml", ".txt", ".json", ".py", ".sh", ".html")
EXPORT_NAMES = (".gitkeep", ".gitignore", ".gitattributes", "LATEST", "LICENSE")


def _export_type_ok(name):
    return name in EXPORT_NAMES or name.lower().endswith(EXPORT_EXT)


def _tracked(top):
    """{normcase absolute path} of every file git tracks under top, or None (no git, or not a checkout)."""
    if not shutil.which("git"):
        return None
    try:
        r = subprocess.run(["git", "-C", str(top), "ls-files", "-z"], capture_output=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    if r.returncode:
        return None
    return {os.path.normcase(os.path.abspath(os.path.join(str(top), p)))
            for p in r.stdout.decode("utf-8", "surrogateescape").split("\0") if p}


def _copy_common(dest):
    flat = os.path.normcase(os.path.abspath(ENGINE)) == os.path.normcase(os.path.abspath(ROOT))
    tracked = _tracked(ROOT if flat else os.path.dirname(ENGINE))
    if tracked is None:
        raise SystemExit("export-common: refusing: needs git and a checkout (only tracked files are exported)")
    n = 0
    for s, t0 in _export_plan(dest):
        if not s.exists():
            continue
        files = [s] if s.is_file() else sorted(p for p in s.rglob("*") if p.is_file())
        for f in files:
            r = f.relative_to(s).as_posix() if f != s else ""
            if EXPORT_SKIP.search(f.as_posix()) or os.path.normcase(os.path.abspath(str(f))) not in tracked:
                continue
            t = Path(t0, r) if r else t0
            t.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(f, t)                 # bytes as committed (LF), no metadata
            n += 1
    return n


def _run(args, env_extra=None, cwd=None, stdin=""):
    """Run the engine as a child process (argument list, no shell) with a throwaway home unless one is given."""
    env = dict(os.environ)
    env.update(env_extra or {})
    p = subprocess.run([sys.executable, "-P"] + [str(a) for a in args], input=stdin, capture_output=True,
                       text=True, encoding="utf-8", errors="replace", env=env, cwd=cwd)
    return p.returncode, p.stdout + p.stderr


def main_export_common(args):
    if len(args) != 1:
        print("usage: onto.py export-common <dest>   (dest must not exist or be empty)")
        return 2
    dest = Path(args[0]).resolve()
    if dest.exists() and any(dest.iterdir()):
        print(f"refusing: {dest} is not empty (export never overwrites or deletes)")
        return 2
    for r in {Path(ROOT).resolve(), Path(ENGINE).resolve()}:
        if r in (dest, *dest.parents) or (os.path.normcase(str(ENGINE)) != os.path.normcase(str(ROOT))
                                          and r.parent in (dest, *dest.parents)):
            print("refusing: dest is inside the repo")
            return 2
    dest.mkdir(parents=True, exist_ok=True)
    n = _copy_common(dest)
    with tempfile.TemporaryDirectory(prefix="onto-export-home-") as h:
        rc, out = _run([dest / "plugin" / "scripts" / "onto.py", "index", "--paths"],
                       {"ONTOLOGY_ROOT": str(dest / "knowledge"), "ONTOLOGY_HOME": h, "ONTOLOGY_NO_LOG": "1",
                        "ONTOLOGY_NO_PERSONAL": "1"})
    if rc:
        print(out)
        print("export-common: index failed in the export")
        return 1
    fwd = str(dest).replace("\\", "/")
    for rel in ("plugin/CORE.md", "knowledge/INDEX.md", "plugin/skill/ontology/SKILL.md",
                "plugin/skills/recommend/SKILL.md"):
        p = dest / rel
        if p.exists():
            t = p.read_text(encoding="utf-8")
            p.write_bytes(t.replace(fwd, ROOT_PLACEHOLDER).encode("utf-8"))
    hits = leak_scan(dest)
    print(f"export-common: {n} files -> {fwd} (split layout: knowledge/, plugin/, docs/; INDEX/CORE regenerated "
          f"without the personal layer; repo path shown as {ROOT_PLACEHOLDER}, `onto.py index --paths` in a checkout "
          f"fills it in)")
    return _report(hits)


def main_leak_scan(args):
    if len(args) != 1:
        print("usage: onto.py leak-scan <dir>")
        return 2
    return _report(leak_scan(Path(args[0]).resolve()))


def _report(hits):
    for h in hits[:200]:
        print(h)
    if hits:
        print(f"leak scan: FAIL, {len(hits)} hit(s){' (first 200 shown)' if len(hits) > 200 else ''}")
        return 1
    print("leak scan: pass (owner names, emails, local paths, session ids, personal ids and text)")
    return 0


# ---------------------------------------------------------------- leak scan
# Identifiers are derived on the machine that exports (never written into the engine, which is itself exported):
# host name and its distinctive parts, OS user name, git user.name/email, the origin remote's owner, the repo path,
# every personal id and personal summary/title, plus personal/leak-terms.txt (one extra term per line).
GENERIC_HOST_PARTS = {"desktop", "laptop", "notebook", "computer", "local", "home", "work", "win", "windows", "mac",
                      "macbook", "imac", "mini", "pro", "air", "linux", "ubuntu", "server", "host", "workstation"}
_EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}")
_EMAIL_OK = re.compile(r"(?i)^(?:noreply@anthropic\.com|git@github\.com|[\w.+-]+@(?:example|users\.noreply\.github)"
                       r"\.(?:com|org|net))$")
_UUID = re.compile(r"(?i)\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")
_LOCAL_PATH = re.compile(r"(?i)\b[A-Z]:[\\/]+(?:Users|Documents and Settings)[\\/]+[^\\/\s`'\"<>%$]"
                         r"|(?:^|[\s`'\"(])/(?:mnt/)?[a-z]/(?:Users|Github)\b"
                         r"|/home/[a-z_][a-z0-9_.-]*/|(?<![\w~])/Users/[A-Za-z][\w.-]*/"
                         r"|\b[A-Z]:[\\/]+Github\b"
                         r"|(?<![\w/])[A-Z]:[\\/]+[A-Za-z][\w.-]+[\\/]+[A-Za-z][\w.-]+")   # any 2-level drive path


def _git(args):
    if not shutil.which("git"):
        return ""
    try:
        return subprocess.run(["git", "-C", ROOT] + args, capture_output=True, text=True, encoding="utf-8",
                              errors="replace", timeout=10).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return ""


def common_identities():
    """The COMMON repo's own public identity (its GitHub owner/org), read from the plugin and marketplace manifests
    of the tree being scanned: `owner.name` in .claude-plugin/marketplace.json, `author.name` and the github.com
    owner in plugin/.claude-plugin/plugin.json. These names are meant to appear in the public files (install lines,
    manifests, the commit author), so they are not leak terms. A personal tree (the flat personal repo) has no such
    manifests, so its owner stays a leak term; and a name that equals this PC's user or host name is never allowed."""
    top = os.path.dirname(ENGINE) if os.path.normcase(os.path.abspath(ENGINE)) != os.path.normcase(
        os.path.abspath(ROOT)) else ROOT
    names = set()
    for p, keys in ((Path(top, ".claude-plugin", "marketplace.json"), ("owner",)),
                    (Path(ENGINE, ".claude-plugin", "plugin.json"), ("author",))):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for k in keys:
            if isinstance(d.get(k), dict) and d[k].get("name"):
                names.add(str(d[k]["name"]))
        for k in ("homepage", "repository"):
            m = re.search(r"github\.com/([A-Za-z0-9-]+)", str(d.get(k) or ""))
            if m:
                names.add(m.group(1))
    personal = {str(v).lower() for v in (os.environ.get("USERNAME"), os.environ.get("USER"), Path.home().name, host())
                if v}
    return {n.lower() for n in names if len(n) >= 3 and n.lower() not in personal}


def _allowed_identity(label, t, allowed):
    t = t.strip().lower()
    if label in ("repo owner", "git user.name"):
        return t in allowed
    if label == "git user.email":
        m = re.fullmatch(r"(?:\d+\+)?([a-z0-9-]+)@users\.noreply\.github\.com", t)
        return bool(m) and m.group(1) in allowed
    return False


def leak_patterns(git=None, allowed=None):
    pats = []
    git = git or _git
    allowed = common_identities() if allowed is None else allowed

    def term(label, t, word=True):
        t = str(t or "").strip()
        if len(t) < 3 or _allowed_identity(label, t, allowed):
            return
        rx = re.escape(t)
        pats.append((label, re.compile(r"(?<![A-Za-z0-9])" + rx + r"(?![A-Za-z0-9])" if word else rx, re.I)))

    h = host()
    term("host name", h)
    for part in re.split(r"[-_.]", h):
        if len(part) >= 4 and part.lower() not in GENERIC_HOST_PARTS:
            term("host name", part)
    for v in {os.environ.get("USERNAME"), os.environ.get("USER"), Path.home().name}:
        if v and v.lower() not in GENERIC_HOST_PARTS | {"root", "runner", "user"}:
            term("user name", v)
    term("git user.name", git(["config", "user.name"]))
    term("git user.email", git(["config", "user.email"]), word=False)
    m = re.search(r"github\.com[:/]+([^/\s]+)/", git(["remote", "get-url", "origin"]))
    if m:
        term("repo owner", m.group(1))
    for r in {ROOT, ENGINE}:
        root = str(Path(r).resolve())
        for form in {root, root.replace("\\", "/"), r.replace("\\", "/")}:
            term("repo path", form, word=False)
    extra = Path(PERSONAL, "leak-terms.txt")
    if extra.exists():
        for ln in _decode_any(extra.read_bytes())[0].lstrip("\ufeff").splitlines():
            words = re.split(r"[\s_-]+", ln.strip())
            if len(ln.strip()) >= 3 and not ln.startswith("#"):      # also wrapped over a line or written as an id
                pats.append(("listed term", re.compile(r"(?<![A-Za-z0-9])" + r"[\s_-]+".join(map(re.escape, words))
                                                       + r"(?![A-Za-z0-9])", re.I)))
    for p, fm in load_raw_entries():
        if fm and p.startswith("personal/"):
            term("personal id", fm.get("id"))
            for k in ("summary", "title"):
                if len(str(fm.get(k) or "")) >= 20:
                    term(f"personal {k}", fm.get(k), word=False)
    return pats


def _decode_any(raw):
    """(text, encoding) for any bytes: UTF-8 (with or without BOM), UTF-16 (BOM, or NUL-interleaved without one),
    else Latin-1 (never fails), so every byte of every file is scanned."""
    if raw.startswith(b"\xef\xbb\xbf"):
        try:
            return raw[3:].decode("utf-8"), "utf-8-sig"
        except UnicodeDecodeError:
            pass
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        try:
            return raw.decode("utf-16"), "utf-16"
        except UnicodeDecodeError:
            pass
    try:
        return raw.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        pass
    if len(raw) >= 4 and raw.count(b"\0") * 3 >= len(raw):
        for enc in ("utf-16-le", "utf-16-be"):
            try:
                return raw.decode(enc), enc
            except UnicodeDecodeError:
                pass
    return raw.decode("latin-1"), "latin-1"


def leak_scan(base, pats=None):
    """Every file under base: owner identifiers, emails, local user paths, session ids (UUIDs), personal ids and
    personal text, in any encoding (fails closed: a file that is not plain UTF-8, or of a type outside EXPORT_EXT, is
    itself a hit). Returns 'LEAK <kind>: <path>:<line>: <match>' lines."""
    pats = leak_patterns() if pats is None else pats
    hits = []
    for f in sorted(Path(base).rglob("*")):
        if not f.is_file() or EXPORT_SKIP.search(f.as_posix()):
            continue
        rel = f.relative_to(base).as_posix()
        try:
            raw = f.read_bytes()
        except OSError as e:
            hits.append(f"LEAK unreadable file: {rel} ({type(e).__name__})")
            continue
        if not _export_type_ok(f.name):
            hits.append(f"LEAK file type not allowed in the common layer: {rel}")
        text, enc = _decode_any(raw)
        if enc != "utf-8":
            hits.append(f"LEAK not plain UTF-8 ({enc}; cannot be published, clients refuse it): {rel}")
        text = text.replace("\0", "")
        for i, line in enumerate(text.splitlines(), 1):
            found = [(lbl, m.group(0)) for lbl, rx in pats for m in [rx.search(line)] if m]
            found += [("email", m.group(0)) for m in _EMAIL.finditer(line) if not _EMAIL_OK.match(m.group(0))]
            found += [("local path", m.group(0).strip()) for m in _LOCAL_PATH.finditer(line)]
            found += [("session id", m.group(0)) for m in _UUID.finditer(line)]
            for lbl, s in found:
                hits.append(f"LEAK {lbl}: {rel}:{i}: {s[:60]}")
    return hits


# ---------------------------------------------------------------- selftest
def main_selftest(args):
    """Network-free checks for CI on all three OSes: check, eval gate, the hook round trip in a throwaway home,
    export-common with its leak scan, the leak scan catching planted leaks, doctor's young-install case."""
    verbose = "-v" in args
    launcher = Path(__file__).resolve().parent / "onto.py"         # runpy sets __file__ to this file
    results = []

    def ok(name, cond, detail=""):
        results.append((name, bool(cond)))
        print(f"[{'PASS' if cond else 'FAIL'}] {name}" + (f": {detail}" if detail and (verbose or not cond) else ""))

    with tempfile.TemporaryDirectory(prefix="onto-selftest-") as tmp:
        tmp = Path(tmp)
        home = tmp / "home"
        home.mkdir()
        env = {"ONTOLOGY_HOME": str(home), "ONTOLOGY_ROOT": ROOT, "ONTOLOGY_NO_LOG": ""}
        env_nolog = dict(env, ONTOLOGY_NO_LOG="1")
        logname = f"{host()}.jsonl"                 # the child processes resolve the same host name
        rc, out = _run([launcher, "check"], env_nolog)
        ok("check", rc == 0, out[-400:])
        rc, out = _run([launcher, "eval"], env_nolog)
        ok("eval gate (main + held-out)", rc == 0, out[-600:])

        # i18n hook (SCHEMA "Languages"): a personal language pack plus per-entry keywords in another script let a
        # short request in that language hint its entry. Hangul is written as escapes: the repo itself stays English.
        pl = tmp / "personal-i18n"
        (pl / "i18n" / "ko").mkdir(parents=True)
        (pl / "i18n" / "ko" / "lang.json").write_text(json.dumps({"suffixes": ["\ud574\uc918"]}), encoding="utf-8")
        (pl / "taxonomy.yaml").write_text("entries:\n  strat-meeting-notes-action-items: {keywords: "
                                          "[\ud68c\uc758\ub85d, \uc815\ub9ac]}\n", encoding="utf-8")
        short = "\ud68c\uc758\ub85d \uc815\ub9ac\ud574\uc918"      # a 7-syllable request: "tidy up the meeting notes"
        i18n_env = dict(env_nolog, ONTOLOGY_PERSONAL=str(pl), ONTOLOGY_NO_PERSONAL="")
        rc, out = _run([launcher, "suggest"], i18n_env, stdin=json.dumps({"session_id": "selftest-i18n",
                                                                          "prompt": short}))
        ok("i18n: personal pack + keywords give a short Hangul request its hint", rc == 0
           and "strat-meeting-notes-action-items" in out, out[-400:])
        rc, out = _run([launcher, "suggest"], dict(env_nolog, ONTOLOGY_NO_PERSONAL="1"),
                       stdin=json.dumps({"session_id": "selftest-i18n-2", "prompt": short}))
        ok("i18n: without the personal layer the common layer has no Hangul words", rc == 0
           and "strat-meeting-notes-action-items" not in out, out[-400:])

        # hook round trip: SessionStart logging, prompt hint with the build-request approach line, find self-logging,
        # PostToolUse touch on an entry read; all under the throwaway home
        sid = "selftest-0001"
        rc, out = _run([launcher, "session"], env, stdin=json.dumps({"session_id": sid, "source": "startup",
                                                                      "cwd": str(tmp)}))
        ok("hook: session", rc == 0, out)
        prompt = "build a three.js web game, run it yourself and fix it while checking the screen"
        rc, out = _run([launcher, "suggest"], env, stdin=json.dumps({"session_id": sid, "prompt": prompt,
                                                                      "cwd": str(tmp)}))
        ok("hook: suggest prints a hint and the approach line", rc == 0 and "ONTOLOGY HINT" in out
           and "strat-task-start-playbook" in out, out[-500:])
        rc, out = _run([launcher, "find", "blender", "3D", "scene"], dict(env, CLAUDE_CODE_SESSION_ID=sid))
        ok("find", rc == 0 and " -> " in out, out[-300:])
        entry = Path(ROOT, "entries", "strategy", "strat-task-start-playbook.md")
        rc, out = _run([launcher, "touch"], env, stdin=json.dumps({"session_id": sid, "tool_name": "Read",
                                                                    "tool_input": {"file_path": str(entry)},
                                                                    "cwd": str(tmp)}))
        ok("hook: touch", rc == 0, out)
        log = home / ".claude" / "ontology-usage" / logname
        events = []
        if log.exists():
            events = [json.loads(x).get("event") for x in log.read_text(encoding="utf-8").splitlines() if x]
        ok("usage log has session, hint, find, touch", {"session", "hint", "find", "touch"} <= set(events),
           str(events))
        ok("telemetry_since written by the first find",
           (home / ".claude" / "ontology-state" / "telemetry_since").exists())
        raw = log.read_text(encoding="utf-8") if log.exists() else ""
        ok("usage log holds no prompt text and no local path", prompt not in raw and str(tmp) not in raw
           and str(tmp).replace("\\", "/") not in raw)

        # doctor: a young install (1 day, 2 sessions) gets the not-enough-data note, no warning, no fix
        yh = tmp / "young"
        (yh / ".claude" / "ontology-usage").mkdir(parents=True)
        now = int(time.time())
        recs = [{"ts": now - 3600 * k, "sid": f"s{k}", "event": "session", "cwd": "other"} for k in (1, 2)]
        (yh / ".claude" / "ontology-usage" / logname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs), encoding="utf-8", newline="\n")
        rc, out = _run([launcher, "doctor"], dict(env_nolog, ONTOLOGY_HOME=str(yh)))
        young = [ln for ln in out.splitlines() if "session" in ln and ("not enough" in ln or "lookup" in ln)]
        ok("doctor: young install -> [NOTE] not enough data", rc == 0 and any(
            ln.startswith("[NOTE] not enough data yet") for ln in young)
           and not any(ln.startswith("[WARN]") and "lookup" in ln for ln in out.splitlines()), "\n".join(young))
        # ... and an old log from before self-logging began does not count against the window
        oh = tmp / "older"
        (oh / ".claude" / "ontology-state").mkdir(parents=True)
        (oh / ".claude" / "ontology-usage").mkdir(parents=True)
        (oh / ".claude" / "ontology-state" / "telemetry_since").write_text(f"{now - 3600}\n", encoding="utf-8")
        recs = [{"ts": now - 86400 * k, "sid": f"o{k}", "event": "session", "cwd": "other"} for k in range(2, 12)]
        (oh / ".claude" / "ontology-usage" / logname).write_text(
            "".join(json.dumps(r) + "\n" for r in recs), encoding="utf-8", newline="\n")
        rc, out = _run([launcher, "doctor"], dict(env_nolog, ONTOLOGY_HOME=str(oh)))
        ok("doctor: sessions before telemetry_since are not counted", "not enough data yet (0 days, 0 sessions)" in out,
           "\n".join(ln for ln in out.splitlines() if "session" in ln))

        # export-common: copies the common layer, regenerates INDEX/CORE without personal data, leak scan passes
        dest = tmp / "export"
        rc, out = _run([launcher, "export-common", dest], env_nolog)
        ok("export-common + leak scan", rc == 0 and "leak scan: pass" in out, out[-800:])
        tracked = _tracked(Path(ENGINE).parent if os.path.normcase(ENGINE) != os.path.normcase(ROOT) else ROOT)
        ok("export holds only tracked files", tracked is not None and dest.exists() and all(
            _export_type_ok(p.name) for p in dest.rglob("*") if p.is_file() and not EXPORT_SKIP.search(p.as_posix())),
           str(tracked is not None))
        ok("export has no personal layer", not any(dest.rglob("personal")) and dest.joinpath(
            "knowledge", "INDEX.md").exists() and "rule-" not in dest.joinpath("plugin", "CORE.md").read_text(
            encoding="utf-8") if dest.exists() else False)
        if dest.exists():
            env_exp = dict(env_nolog, ONTOLOGY_ROOT=str(dest / "knowledge"), ONTOLOGY_NO_PERSONAL="1")
            rc, out = _run([dest / "plugin" / "scripts" / "onto.py", "check"], env_exp)
            ok("export: check passes on its own", rc == 0, out[-400:])
            before = dest.joinpath("knowledge", "INDEX.md").read_bytes()
            rc, out = _run([dest / "plugin" / "scripts" / "onto.py", "index"], env_exp)
            ok("export: plain index leaves INDEX.md unchanged", rc == 0 and dest.joinpath(
                "knowledge", "INDEX.md").read_bytes() == before, out[-300:])
        # the scan must catch planted leaks
        planted = tmp / "planted"
        planted.mkdir()
        at, sep, users = "@", "-", "Users"                     # built at run time so this file passes its own scan
        (planted / "a.md").write_text(f"mail someone{at}corp-mail.io\nsession " + sep.join(
            ("123e4567", "e89b", "12d3", "a456", "426614174000")) + f"\npath C:/{users}/someone/x and /{'home'}/someone/x\n",
            encoding="utf-8")
        hits = leak_scan(planted, [])
        ok("leak scan catches email, session id, local paths", {h.split(":")[0] for h in hits} >=
           {"LEAK email", "LEAK session id", "LEAK local path"} and len(hits) >= 4, "\n".join(hits))
        # ... in every encoding, and refuses what it cannot publish (round 6, M1)
        enc = tmp / "encodings"
        enc.mkdir()
        (enc / "u16.md").write_bytes(f"mail someone{at}corp-mail.io\n".encode("utf-16"))
        (enc / "u16nobom.md").write_bytes(f"path C:/{users}/someone/x\n".encode("utf-16-le"))
        (enc / "latin.md").write_bytes(b"note \xff someone" + at.encode() + b"corp-mail.io\n")
        (enc / "image.png").write_bytes(b"\x89PNG\r\n\x1a\n")
        hits = leak_scan(enc, [])
        ok("leak scan reads UTF-16 and Latin-1 files and refuses non-UTF-8 and non-text files", all(
            any(h.endswith(f) or f"{f}:" in h for h in hits) for f in ("u16.md", "u16nobom.md", "latin.md", "image.png"))
           and sum("LEAK email" in h for h in hits) == 2 and any("LEAK local path" in h for h in hits), "\n".join(hits))

        # the common repo's own owner/org is allowed (manifests, install lines, commit author); a personal owner is not
        ident = tmp / "ident"
        ident.mkdir()
        (ident / "a.md").write_text("claude plugin marketplace add agent-sommelier/sommelier\n"
                                    "author agent-sommelier@users.noreply.github.com\nsee github.com/someone-personal/x\n",
                                    encoding="utf-8")
        fake = {"config user.name": "someone-personal", "config user.email": "someone-personal@users.noreply.github.com",
                "remote get-url": "https://github.com/someone-personal/notes.git"}
        pats = leak_patterns(git=lambda a: fake.get(" ".join(a[:2]), ""), allowed={"agent-sommelier"})
        hits = leak_scan(ident, pats)
        ok("leak scan: common org allowed, personal owner still a leak", any("someone-personal" in h for h in hits)
           and not any("agent-sommelier" in h for h in hits), "\n".join(hits))
        pats = leak_patterns(git=lambda a: {"config user.name": "agent-sommelier",
                                            "remote get-url": "https://github.com/agent-sommelier/sommelier.git"}
                             .get(" ".join(a[:2]), ""), allowed={"agent-sommelier"})
        ok("leak scan: common repo identity yields no owner term", not any(
            lbl in ("repo owner", "git user.name") for lbl, _ in pats), str([lbl for lbl, _ in pats][:8]))
        top = Path(ENGINE).parent
        if (top / ".claude-plugin" / "marketplace.json").exists():
            ok("common identities read from the manifests", "agent-sommelier" in common_identities(),
               str(common_identities()))

    # plugin layout (design-v2 B3): manifests, exec-form hooks with the PowerShell matcher, namespaced skills
    pl = Path(ENGINE)
    if (pl / ".claude-plugin" / "plugin.json").exists():
        try:
            man = json.loads((pl / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
            hooks = json.loads((pl / "hooks" / "hooks.json").read_text(encoding="utf-8"))["hooks"]
        except (OSError, ValueError, KeyError) as e:
            man, hooks = {}, {}
            ok("plugin manifests parse", False, str(e))
        ok("plugin.json: name, version, userConfig python/root/hints", man.get("name") == "sommelier" and
           man.get("version") and {"python", "root", "hints"} <= set(man.get("userConfig") or {}))
        cmds = [h for ev in hooks.values() for g in ev for h in g.get("hooks", [])]
        ok("hooks: 3 events, exec form (args), PostToolUse matcher has PowerShell",
           set(hooks) == {"SessionStart", "UserPromptSubmit", "PostToolUse"} and cmds and all(
               isinstance(h.get("args"), list) and h.get("command") == "${user_config.python}" for h in cmds)
           and "PowerShell" in hooks["PostToolUse"][0].get("matcher", "").split("|"))
        py_opt = (man.get("userConfig") or {}).get("python", {})
        ok("hooks fail open: `-I -c <guard>` before the script; python option required, no default (round 6, C1/M8)",
           cmds and all(h["args"][:2] == ["-I", "-c"] and "os.path.isfile(p)" in h["args"][2] for h in cmds)
           and py_opt.get("required") is True and "default" not in py_opt)
        names = set()
        for f in (pl / "skills").glob("*/SKILL.md"):
            m = re.search(r"(?m)^name: (\S+)", f.read_text(encoding="utf-8"))
            names.add(m.group(1) if m else "?")
        ok("skills: recommend, setup, status", names == {"recommend", "setup", "status"}, str(names))
        top = pl.parent
        if (top / "knowledge").is_dir() and (top / ".git").exists():
            hits = [h for h in leak_scan(top) if not re.match(r"LEAK [^:]+: knowledge/research/raw/", h)]
            ok("leak scan of this checkout (what a push would publish)", not hits, "\n".join(hits[:20]))
    failed = [n for n, c in results if not c]
    print(f"selftest: {len(results) - len(failed)}/{len(results)} passed" + (f"; failed: {', '.join(failed)}"
                                                                              if failed else ""))
    return 1 if failed else 0
