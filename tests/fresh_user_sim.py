#!/usr/bin/env python3
"""Fresh-user simulation of the sommelier plugin in a throwaway home (Windows, macOS, Linux; CI runs it on all three).

  python tests/fresh_user_sim.py [--claude <path to claude>] [--keep] [-q]

What it does, with HOME / USERPROFILE / CLAUDE_CONFIG_DIR pointed at a temporary folder (the real ~/.claude is
never read or written; its settings.json hash is compared before and after):
  0. packs this checkout's knowledge/ into a local release (knowledge.tar.gz + LATEST), the same as release.yml
  1. "installs" the plugin: with --claude (or `claude` on PATH and SOMMELIER_SIM_CLAUDE=1) it runs the real
     `claude plugin validate`, `marketplace add <this checkout>`, `install sommelier@sommelier --config python=...`
     in the temporary config dir; otherwise it copies plugin/ to where Claude Code would cache it
  2. runs the hooks exactly as hooks.json declares them (exec form: `${user_config.python}` and
     `${CLAUDE_PLUGIN_ROOT}` substituted, CLAUDE_PLUGIN_OPTION_* exported, hook JSON on stdin)
  3. setup --check, session start before setup, setup --dry-run, setup, doctor, onboard, session start, a prompt
     hint, find, a PostToolUse read, update (same release, a newer release, a corrupted and a malicious tarball),
     uninstall (dry run, --yes, --delete-personal)
Exit 1 when a step fails. Output: every step's command output (trimmed) and PASS/FAIL lines.
"""
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLUGIN_SRC = os.path.join(REPO, "plugin")
REAL_SETTINGS = os.path.join(os.path.expanduser("~"), ".claude", "settings.json")
QUIET = "-q" in sys.argv
RESULTS = []


def h(path):
    try:
        return hashlib.sha256(open(path, "rb").read()).hexdigest()
    except OSError:
        return "absent"


def show(title, out, limit=40):
    if QUIET:
        return
    print(f"\n=== {title}")
    lines = out.rstrip().splitlines()
    for ln in lines[:limit]:
        print("  " + ln)
    if len(lines) > limit:
        print(f"  ... ({len(lines) - limit} more lines)")


def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond)))
    print(f"[{'PASS' if cond else 'FAIL'}] {name}" + (f": {detail[-600:]}" if detail and not cond else ""))


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    claude = None
    if "--claude" in sys.argv:
        claude = sys.argv[sys.argv.index("--claude") + 1]
    elif os.environ.get("SOMMELIER_SIM_CLAUDE") == "1":
        claude = shutil.which("claude")
    real_before = h(REAL_SETTINGS)
    tmp = tempfile.mkdtemp(prefix="sommelier-sim-")
    home = os.path.join(tmp, "home")
    os.makedirs(home)
    cfgdir = os.path.join(home, ".claude")
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("CLAUDE_PLUGIN_", "ONTOLOGY_", "SOMMELIER_", "CLAUDE_CODE_"))}
    env.update({"HOME": home, "USERPROFILE": home, "CLAUDE_CONFIG_DIR": cfgdir, "ONTOLOGY_HOST": "simhost",
                "PYTHONUTF8": "0"})
    env.pop("XDG_DATA_HOME", None)
    if os.name == "nt":
        drive, rest = os.path.splitdrive(home)
        env.update({"HOMEDRIVE": drive, "HOMEPATH": rest})
    py = sys.executable.replace("\\", "/")

    def run(args, stdin="", extra=None, timeout=600):
        e = dict(env)
        e.update(extra or {})
        p = subprocess.run(args, input=stdin, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           env=e, timeout=timeout, cwd=tmp)
        return p.returncode, (p.stdout + p.stderr)

    # 0. a local knowledge release from this checkout
    rel1 = os.path.join(tmp, "release-1")
    rc, out = run([py, "-I", os.path.join(PLUGIN_SRC, "scripts", "sommelier.py"), "pack-knowledge", rel1,
                   "--tag", "k-2026-W50"])
    show("pack-knowledge (release 1)", out)
    check("pack-knowledge builds knowledge.tar.gz + LATEST", rc == 0 and os.path.exists(os.path.join(rel1, "LATEST")))

    # 1. install the plugin
    plugin_root = None
    if claude:
        rc, out = run([claude, "plugin", "validate", REPO])
        show("claude plugin validate <repo>", out, 12)
        check("claude plugin validate (marketplace)", rc == 0, out)
        rc, out = run([claude, "plugin", "marketplace", "add", REPO])
        show("claude plugin marketplace add <repo>", out, 8)
        check("marketplace add (temporary CLAUDE_CONFIG_DIR)", rc == 0, out)
        rc, out = run([claude, "plugin", "install", "sommelier@sommelier", "--config", f"python={py}"])
        show("claude plugin install sommelier@sommelier --config python=<this python>", out, 8)
        check("plugin install", rc == 0, out)
        rc, out = run([claude, "plugin", "list", "--json"])
        try:
            js = json.loads(out[out.index("{") if out.lstrip().startswith("{") else out.index("["):])
            items = js if isinstance(js, list) else js.get("plugins") or js.get("installed") or []
            for it in items:
                if str(it.get("id") or it.get("name", "")).startswith("sommelier"):
                    plugin_root = it.get("installPath") or it.get("path") or it.get("root")
        except (ValueError, AttributeError):
            pass
        show("claude plugin list --json", out, 30)
        rc2, out2 = run([claude, "plugin", "configure", "sommelier@sommelier", "--json"])
        show("claude plugin configure sommelier@sommelier --json", out2, 20)
        check("installed into the temporary config dir only", os.path.isdir(os.path.join(cfgdir, "plugins")))
    if not plugin_root or not os.path.isdir(str(plugin_root)):
        plugin_root = os.path.join(cfgdir, "plugins", "cache", "sommelier", "sommelier", "0.1.0")
        if not os.path.isdir(plugin_root):
            shutil.copytree(PLUGIN_SRC, plugin_root, ignore=shutil.ignore_patterns("__pycache__"))
        print(f"(plugin root: copied to the cache layout under the temporary home)")
    data_dir = os.path.join(cfgdir, "plugins", "data", "sommelier-sommelier")
    hooks = json.load(open(os.path.join(plugin_root, "hooks", "hooks.json"), encoding="utf-8"))["hooks"]
    root = os.path.join(home, "sommelier") if not sys.platform.startswith("linux") else \
        os.path.join(home, ".local", "share", "sommelier")
    opts = {"CLAUDE_PLUGIN_OPTION_PYTHON": py, "CLAUDE_PLUGIN_OPTION_ROOT": "", "CLAUDE_PLUGIN_OPTION_HINTS": "true",
            "CLAUDE_PLUGIN_ROOT": plugin_root, "CLAUDE_PLUGIN_DATA": data_dir, "CLAUDE_PROJECT_DIR": tmp,
            "SOMMELIER_UPDATE_SOURCE": rel1}

    def hook(event, payload, extra=None):
        h_ = hooks[event][0]["hooks"][0]
        sub = {"${user_config.python}": py, "${CLAUDE_PLUGIN_ROOT}": plugin_root}
        args = [h_["command"]] + h_["args"]
        args = [sub.get(a, a) if a in sub else a.replace("${CLAUDE_PLUGIN_ROOT}", plugin_root) for a in args]
        e = dict(opts)
        e.update(extra or {})
        return run(args, json.dumps(payload), e, timeout=h_.get("timeout", 60) + 60)

    S = [py, "-I", os.path.join(plugin_root, "scripts", "sommelier.py")]

    def som(*args, extra=None):
        e = dict(opts)
        e.update(extra or {})
        return run(S + list(args), "", e)

    # 2-3. the user's first session, setup and onboarding
    rc, out = som("setup", "--check", "--python", py)
    show("setup --check", out)
    check("setup --check passes", rc == 0, out)
    stub = shutil.which("python3", path=env.get("PATH"))
    if os.name == "nt" and stub and "windowsapps" in stub.lower():
        rc, out = som("setup", "--check", "--python", "python3")
        show("setup --check --python python3 (this PC's python3 is the Microsoft Store stub)", out, 6)
        check("Store stub detected and blocking", rc == 1 and "Microsoft Store" in out, out)
    if claude:
        e = {"PATH": os.path.dirname(claude) + os.pathsep + env.get("PATH", "")}
        rc, out = som("configure", "--python", py, extra=e)
        show("configure --python <this python> (runs claude plugin configure)", out, 6)
        rc2, out2 = run([claude, "plugin", "configure", "sommelier@sommelier", "--json"])
        check("configure saved the python option through claude plugin configure",
              rc == 0 and py in out2.replace("\\\\", "/").replace("\\", "/"), out + out2[-400:])
    rc, out = hook("SessionStart", {"session_id": "sim-0", "source": "startup", "cwd": tmp})
    show("SessionStart hook before setup", out)
    check("before setup: NOTICE points to sommelier:setup", "ONTOLOGY NOTICE" in out and "sommelier:setup" in out, out)
    rc, out = som("setup", "--dry-run")
    show("setup --dry-run", out)
    check("setup --dry-run writes nothing", rc == 0 and not os.path.exists(root), out)
    rc, out = som("setup")
    show("setup", out)
    check("setup: folders, first knowledge release", rc == 0 and os.path.isdir(os.path.join(root, "common", "entries"))
          and os.path.isdir(os.path.join(root, "personal")), out)
    lock = json.load(open(os.path.join(root, "common.lock"), encoding="utf-8")) if os.path.exists(
        os.path.join(root, "common.lock")) else {}
    check("common.lock names release k-2026-W50", lock.get("release") == "k-2026-W50", str(lock))
    rc, out = som("doctor", "--python", py)
    show("doctor", out, 60)
    check("doctor runs (read-only, Korean)", rc == 0 and "sommelier 진단" in out and "공통 지식 k-2026-W50" in out, out)
    rc, out = som("onboard", "--work", "design,coding", "--language", "ko", "--hints", "on", "--install-reminder", "on",
                  "--github", "no", "--rule", "language")
    show("onboard", out)
    check("onboard writes config, weights and the language rule", rc == 0 and os.path.exists(
        os.path.join(root, "personal", "rules", "rule-answer-language.md")), out)

    rc, out = hook("SessionStart", {"session_id": "sim-1", "source": "startup", "cwd": tmp},
                   {"SOMMELIER_FOREGROUND": "1"})
    show("SessionStart hook after setup (CORE + notices; daily maintenance in the foreground)", out, 30)
    check("session start injects CORE with the user's rule and this PC's lookup command",
          "sommelier — CORE" in out and "rule-answer-language" in out and "sommelier.py" in out
          and "--root" in out, out)
    maint = os.path.join(root, "state", "simhost", "maint.json")
    os.remove(maint)
    t0 = time.time()
    rc, out = hook("SessionStart", {"session_id": "sim-2", "source": "startup", "cwd": tmp})
    took = time.time() - t0
    for _ in range(120):
        if os.path.exists(maint) and "update_at" in open(maint, encoding="utf-8").read():
            break
        time.sleep(0.5)
    check(f"session start returns at once ({took:.2f} s) and the detached daily maintenance finishes",
          took < 5 and os.path.exists(maint) and "update_at" in open(maint, encoding="utf-8").read(), out)
    prompt = "three.js 웹게임 만들고 직접 실행해서 화면 확인하면서 고쳐줘"
    rc, out = hook("UserPromptSubmit", {"session_id": "sim-1", "prompt": prompt, "cwd": tmp})
    show("UserPromptSubmit hook", out)
    check("prompt hook prints a hint naming sommelier:recommend", "ONTOLOGY HINT" in out and "sommelier:recommend" in out,
          out)
    rc, out = som("find", "블렌더", "3D", "장면", "blender", extra={"CLAUDE_CODE_SESSION_ID": "sim-1"})
    show("find 블렌더 3D 장면 blender", out)
    m = re.search(r"-> (\S+\.md)", out)
    check("find returns ranked entries with absolute paths", rc == 0 and m and os.path.isfile(m.group(1)), out)
    if m:
        rc, out = hook("PostToolUse", {"session_id": "sim-1", "tool_name": "Read", "cwd": tmp,
                                       "tool_input": {"file_path": m.group(1)}})
        check("PostToolUse hook (Read of an entry) exits 0", rc == 0, out)
    rc, out = hook("UserPromptSubmit", {"session_id": "sim-1", "prompt": prompt, "cwd": tmp},
                   {"CLAUDE_PLUGIN_OPTION_HINTS": "false"})
    check("hints: false silences the prompt hook", out.strip() == "", out)
    log = os.path.join(root, "logs", "simhost.jsonl")
    events = [json.loads(x).get("event") for x in open(log, encoding="utf-8")] if os.path.exists(log) else []
    check("usage log in <root>/logs has session, hint, find, touch", {"session", "hint", "find", "touch"} <= set(events),
          str(events))
    raw = open(log, encoding="utf-8").read() if os.path.exists(log) else ""
    check("usage log holds no prompt text and no temp path", prompt not in raw and tmp.replace("\\", "/") not in raw
          and tmp not in raw)
    check("inventory written by the daily maintenance", os.path.exists(
        os.path.join(root, "logs", "inventory", "simhost.md")))

    # 4. updates: same release, a newer one, a corrupted one, a malicious one
    rc, out = som("update")
    show("update (same release)", out)
    check("update: already current", rc == 0 and "최신 상태" in out, out)
    k2 = os.path.join(tmp, "knowledge-2")
    shutil.copytree(os.path.join(REPO, "knowledge"), k2, ignore=shutil.ignore_patterns("raw"))
    marker = "SIMULATED RELEASE 2"
    with open(os.path.join(k2, "sources.md"), "a", encoding="utf-8", newline="\n") as fh:
        fh.write(f"\n<!-- {marker} -->\n")
    rel2 = os.path.join(tmp, "release-2")
    run([py, "-I", os.path.join(PLUGIN_SRC, "scripts", "sommelier.py"), "pack-knowledge", rel2, "--from", k2,
         "--tag", "k-2026-W51"])
    rc, out = som("update", "--source", rel2)
    show("update --source <local release 2>", out)
    check("update to k-2026-W51: applied, previous kept as common.prev",
          rc == 0 and marker in open(os.path.join(root, "common", "sources.md"), encoding="utf-8").read()
          and os.path.isdir(os.path.join(root, "common.prev")), out)
    bad = os.path.join(tmp, "corrupt.tar.gz")
    with open(bad, "wb") as fh:
        fh.write(open(os.path.join(rel1, "knowledge.tar.gz"), "rb").read())
    rc, out = som("update", "--tarball", bad, "--sha256", "0" * 64, "--tag", "k-2026-W52")
    show("update with a wrong sha256", out)
    check("sha256 mismatch: refused, k-2026-W51 kept", rc == 1 and json.load(open(os.path.join(root, "common.lock"),
          encoding="utf-8")).get("release") == "k-2026-W51", out)
    evil = os.path.join(tmp, "evil.tar.gz")
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w:gz") as tf:
        for name, data in (("knowledge/entries/x.md", b"ok"), ("knowledge/../../escape.md", b"bad")):
            ti = tarfile.TarInfo(name)
            ti.size = len(data)
            tf.addfile(ti, io.BytesIO(data))
        ti = tarfile.TarInfo("knowledge/link.md")
        ti.type, ti.linkname = tarfile.SYMTYPE, "/etc/passwd"
        tf.addfile(ti)
    open(evil, "wb").write(buf.getvalue())
    sha = hashlib.sha256(buf.getvalue()).hexdigest()
    rc, out = som("update", "--tarball", evil, "--sha256", sha, "--tag", "k-evil")
    show("update with a path-traversal tarball", out)
    check("malicious tarball refused, nothing written outside", rc == 1 and not os.path.exists(
        os.path.join(home, "escape.md")) and not os.path.exists(os.path.join(tmp, "escape.md")), out)

    # 5. uninstall
    rc, out = som("uninstall")
    show("uninstall (dry run)", out)
    check("uninstall dry run deletes nothing", rc == 0 and os.path.isdir(os.path.join(root, "common")), out)
    rc, out = som("uninstall", "--yes")
    show("uninstall --yes", out)
    check("uninstall --yes: knowledge and state gone, personal/ and logs/ kept",
          rc == 0 and not os.path.exists(os.path.join(root, "common")) and not os.path.exists(
              os.path.join(root, "state")) and os.path.isdir(os.path.join(root, "personal")) and os.path.isdir(
              os.path.join(root, "logs")), out)
    rc, out = som("uninstall", "--yes", "--purge-logs", "--delete-personal", root)
    show("uninstall --yes --purge-logs --delete-personal <root>", out)
    backups = [f for f in os.listdir(os.path.dirname(root)) if f.startswith("sommelier-backup-")]
    check("full removal: root gone, backup zip written", rc == 0 and not os.path.exists(root) and backups, out)
    if claude:
        rc, out = run([claude, "plugin", "uninstall", "sommelier@sommelier"])
        show("claude plugin uninstall sommelier@sommelier", out, 6)
        check("plugin uninstall", rc == 0, out)
        rc, out = run([claude, "plugin", "marketplace", "remove", "sommelier"])
        check("marketplace remove", rc == 0, out)

    check("the real ~/.claude/settings.json is unchanged", h(REAL_SETTINGS) == real_before)
    if "--keep" not in sys.argv:
        shutil.rmtree(tmp, ignore_errors=True)
    else:
        print(f"(kept {tmp})")
    failed = [n for n, c in RESULTS if not c]
    print(f"\nfresh-user simulation ({sys.platform}, Python {sys.version.split()[0]}): "
          f"{len(RESULTS) - len(failed)}/{len(RESULTS)} passed" + (f"; failed: {', '.join(failed)}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
