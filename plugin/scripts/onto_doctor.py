"""`onto.py doctor`: read-only health check (design-v2 B11). Kept out of onto.py so the hooks, which
import the engine on every call, do not pay for it. onto.py runs this file by explicit path with its own globals
(runpy, so `python -P` still imports nothing from this folder); it is not a standalone script."""
# flake8: noqa  (names such as ROOT, home, usage_summary come from the engine's globals, onto_lib.py)
import json
import os
import re
import sys
import time

# ---------------------------------------------------------------- doctor (read-only)
HOOK_EVENTS = (("SessionStart", "session_start.sh", None),
               ("UserPromptSubmit", "onto.py suggest", None),
               ("PostToolUse", "onto.py touch", ("Read", "Skill", "Bash", "PowerShell")))
DOCTOR_MIN_SESSIONS = 5          # below this many sessions or days of data the consult rate is noise: no warning
DOCTOR_MIN_DAYS = 3
STATE_SESSION_FILES = re.compile(r"(?:hinted|snap|used|notified|announced|preinstall)-.*\.(?:txt|json)$")


def _hook_commands(settings):
    """[(event, matcher, command)] from a settings dict."""
    out = []
    hooks = settings.get("hooks") if isinstance(settings, dict) else None
    for ev, groups in (hooks or {}).items() if isinstance(hooks, dict) else ():
        for g in groups if isinstance(groups, list) else ():
            if not isinstance(g, dict):
                continue
            for hk in g.get("hooks") or ():
                if isinstance(hk, dict) and isinstance(hk.get("command"), str):
                    out.append((ev, str(g.get("matcher") or ""), hk["command"]))
    return out


def _matcher_covers(matcher, tool):
    if matcher in ("", "*"):
        return True
    try:
        return re.fullmatch(f"(?:{matcher})", tool) is not None
    except re.error:
        return tool in matcher.split("|")


def usage_section(say, ok, warn):
    """Consult rate, hint follow-through and misses from this PC's raw usage log (also used by the plugin doctor)."""
    # usage (this PC's raw log): the window starts at the later of USAGE_WINDOW_DAYS ago and the moment `find` began
    # logging its own lookups, and only sessions that started inside it count; subagent/unattended sessions are not
    # users (older engines logged no lookups, so earlier sessions would all read as "never consulted")
    now = time.time()
    tsince = telemetry_since()
    start = max(now - USAGE_WINDOW_DAYS * 86400, tsince or 0)
    if not os.path.exists(usage_path()):
        say(warn, "no usage record (the hooks have not run yet, or the log folder is not writable)",
            "check the hook lines above first")
    else:
        recs = load_usage([usage_path()])
        started = {r.get("sid") for r in recs if r.get("event") == "session" and (r.get("ts") or 0) >= start}
        s = usage_summary([r for r in recs if r.get("sid") in started], start)
        n, days = s["users"], max(0.0, (now - start) / 86400)
        line = (f"last {days:.0f} days (since logging began): {n} user sessions · {s['consulted']} sessions consulted"
                f" ({s['consulted'] / (n or 1):.0%}) · {s['lookups']} lookups ({s['lookups'] / (n or 1):.1f} per session)"
                f" · {s['followed']} of {s['hints']} hints followed by a lookup · not found/weak "
                f"{s['results'].get('miss', 0) + s['results'].get('weak', 0)}")
        if n < DOCTOR_MIN_SESSIONS or days < DOCTOR_MIN_DAYS:
            say("[NOTE]", f"not enough data yet ({days:.0f} days, {n} sessions)")
        elif s["consulted"] == 0:
            say(warn, line, "no lookup was ever logged. Usually a logging-path problem: check the hook matcher (PowerShell "
                            "included) and the CORE.md import (normal if no task needed a lookup)")
        elif s["hints"] >= 5 and s["followed"] == 0:
            say(warn, line, "no lookup followed the hints. They may not have fit: if they get in the way, mark the entry "
                            "rejected or narrow its keywords")
        else:
            say(ok, line)
        if len(s["misses"]) >= 5:
            say("[NOTE]", f"{len(s['misses'])} lookups found nothing or little: the weekly job extends aliases and tags (see onto.py stats)")


def cmd_doctor():
    """Read-only health check. Never changes settings or files; prints fixes for the user to approve."""
    import shutil
    ok, warn, fixes = "[OK]", "[WARN]", []
    issues = 0

    def say(tag, text, fix=None):
        nonlocal issues
        print(f"{tag} {text}")
        if fix:
            issues += 1
            for ln in fix.splitlines():
                print(f"       → {ln}")

    print("Ontology diagnosis (read-only: settings and files are not changed. "
          "→ lines are fixes that can be applied after the user's yes)")
    v = sys.version_info
    if v < (3, 8):
        say(warn, f"Python {v.major}.{v.minor}: too old",
            "install Python 3.11 or newer (python.org or winget install Python.Python.3.12)")
    else:
        say(ok, f"Python {v.major}.{v.minor}.{v.micro}"
            + ("" if v >= (3, 11) else " (below 3.11: the hooks use -I instead of -P)"))
    git = shutil.which("git")
    is_repo = os.path.exists(os.path.join(ROOT, ".git"))
    say(ok if git and is_repo else "[NOTE]",
        ("git found" + ("" if is_repo else " (the repo is not a git checkout: lookups work, without sync)"))
        if git else "git not found (optional: lookups and hints work, only the weekly sync is off)")
    src = {"env": "environment variable ONTOLOGY_ROOT", "config": f"config file {config_path().replace(os.sep, '/')}",
           "script": "script location"}[ROOT_SRC]
    missing = [p for p in ("entries", "INDEX.md", "taxonomy.yaml") if not os.path.exists(os.path.join(ROOT, p))]
    if missing:
        say(warn, f"repo location {ROOT_FWD} ({src}): {', '.join(missing)} missing",
            f"set the right repo path in {config_path().replace(os.sep, '/')} as {{\"root\": \"<path>\"}} or set "
            "ONTOLOGY_ROOT")
    else:
        say(ok, f"repo location {ROOT_FWD} (from: {src})")
    if ROOT_SRC != "script" and os.path.normcase(ROOT) != os.path.normcase(SCRIPT_ROOT):
        say("[NOTE]", f"the running script is in another checkout ({SCRIPT_ROOT.replace(os.sep, '/')}): "
            "that code reads the data of the repo above")

    if not os.path.exists(os.path.join(ENGINE, "scripts", "session_start.sh")):
        # plugin layout (the common repo): the hooks and skills ship with the plugin; the plugin's own doctor checks
        # them, the personal folder and the knowledge release
        say("[NOTE]", "plugin layout: the hooks and skills ship with the sommelier plugin. Full diagnosis: "
            f"python {ENGINE_FWD}/scripts/sommelier.py doctor")
        usage_section(say, ok, warn)
        print(f"Summary: {issues} suggested fix(es)" + (" (each applied only after the user's yes)" if issues else " - no problems"))
        return 0
    # hooks (read-only parse of the user's settings files)
    cmds, read_err = [], []
    for name in ("settings.json", "settings.local.json"):
        p = os.path.join(home(), ".claude", name)
        if not os.path.exists(p):
            continue
        try:
            cmds += [(ev, m, c, name) for ev, m, c in _hook_commands(json.load(open(p, encoding="utf-8")))]
        except Exception as e:
            read_err.append(f"{name}: {type(e).__name__}")
    if read_err:
        say(warn, f"could not read a settings file ({'; '.join(read_err)})",
            "check the JSON syntax (Claude Code's /hooks screen shows it too)")
    on_windows = os.name == "nt"
    settings_p = os.path.join(home(), ".claude", "settings.json").replace("\\", "/")
    for ev, needle, tools in HOOK_EVENTS:
        found = [(m, c, f) for e, m, c, f in cmds if e == ev and needle in c.replace("\\", "/")]
        if not found:
            cmd = {"SessionStart": f"bash {ENGINE_FWD}/scripts/session_start.sh",
                   "UserPromptSubmit": f"python {ENGINE_FWD}/scripts/onto.py suggest",
                   "PostToolUse": f"python {ENGINE_FWD}/scripts/onto.py touch"}[ev]
            extra = ', "matcher": "Read|Grep|Glob|Skill|Bash|PowerShell"' if ev == "PostToolUse" else ""
            say(warn, f"{ev} hook missing ({needle})",
                f"add to the hooks.{ev} array in {settings_p} (keep the existing items): "
                f"{{{extra.lstrip(', ')}{', ' if extra else ''}\"hooks\": [{{\"type\": \"command\", \"command\": \"{cmd}\"}}]}}")
            continue
        m, c, f = found[0]
        where = "" if _rel_in_root(c) is not None else " (points to a script elsewhere)"
        if tools:
            need = [t for t in tools if (t != "PowerShell" or on_windows) and not _matcher_covers(m, t)]
            if need:
                say(warn, f"{ev} hook matcher \"{m}\" lacks {', '.join(need)} ({f}){where}: lookups and reads with those "
                    "tools are not logged",
                    f"change this hook's matcher in {home().replace(os.sep, '/')}/.claude/{f} to "
                    f"\"{'|'.join([x for x in m.split('|') if x] + need)}\" (everything else unchanged)")
                continue
        say(ok if not where else warn, f"{ev} hook present ({f}){where}",
            f"point the hook command's path at {ENGINE_FWD}" if where else None)
    if not any(e == "PreToolUse" and "preinstall-check" in c for e, m, c, f in cmds):
        say("[NOTE]", "the PreToolUse pre-install reminder hook (onto.py preinstall-check) is not installed (optional)")

    # SKILL copy
    src_sk = os.path.join(ENGINE, "skill", "ontology", "SKILL.md")
    dst_sk = os.path.join(home(), ".claude", "skills", "ontology", "SKILL.md")
    try:
        same = open(src_sk, "rb").read() == open(dst_sk, "rb").read()
    except OSError:
        same = None
    if same:
        say(ok, "the ontology skill copy is current")
    else:
        say(warn, "the ontology skill copy is " + ("missing" if same is None else "different from the repo's"),
            f"it is copied automatically at the next session start. To do it now: cp \"{src_sk.replace(os.sep, '/')}\" "
            f"\"{dst_sk.replace(os.sep, '/')}\"")

    usage_section(say, ok, warn)

    # state files
    sd = state_dir()
    now = time.time()
    try:
        names = os.listdir(sd)
    except OSError:
        names = []
    old = [n_ for n_ in names if STATE_SESSION_FILES.match(n_)
           and now - os.path.getmtime(os.path.join(sd, n_)) > 7 * 86400]
    wts = [n_ for n_ in names if n_.startswith("merge-wt")]
    lock = os.path.join(sd, "lock")
    stale_lock = os.path.isdir(lock) and now - os.path.getmtime(lock) > 3600
    last_sync = 0
    try:
        last_sync = float(open(os.path.join(sd, "last_sync"), encoding="utf-8").read().strip() or 0)
    except (OSError, ValueError):
        pass
    problems = []
    if old:
        problems.append(f"{len(old)} session state files older than 7 days")
    if wts:
        problems.append(f"{len(wts)} leftover temporary worktrees")
    if stale_lock:
        problems.append("a sync lock older than 1 hour")
    if git and is_repo and last_sync and now - last_sync > 3 * 86400:
        problems.append(f"last sync {int((now - last_sync) // 86400)} days ago")
    if os.path.exists(os.path.join(sd, "sync_error")):
        problems.append("a sync error was recorded: " + _clip(open(os.path.join(sd, "sync_error"), encoding="utf-8",
                                                          errors="replace").read(), 100))
    if problems:
        say(warn, f"state folder {sd.replace(os.sep, '/')}: " + "; ".join(problems),
            "the session-start sync (every 30 minutes) cleans up old files. If they stay, the sync is not running: "
            "check the SessionStart hook and the git state."
            + (f"\nremove the lock (after a yes): rm -rf \"{lock.replace(os.sep, '/')}\"" if stale_lock else "")
            + (f"\ndelete old session files (after a yes): find \"{sd.replace(os.sep, '/')}\" -maxdepth 1 \\( -name 'hinted-*' "
               "-o -name 'snap-*' -o -name 'used-*' -o -name 'notified-*' -o -name 'announced-*' -o -name "
               "'preinstall-*' \\) -mtime +7 -delete" if old else "")
            + (f"\nclean up temporary worktrees (after a yes): git -C \"{ROOT_FWD}\" worktree prune" if wts else ""))
    else:
        say(ok, "state folder OK")
    mode = choice_mode()
    say(ok, f"choice mode: {'ask every time (ask)' if mode == 'ask' else 'automatic (auto)'} "
            f"({os.path.join(sd, 'prefs.json').replace(os.sep, '/')}; change: onto.py mode ask|auto)")
    print(f"Summary: {issues} suggested fix(es)" + (" (each applied only after the user's yes)" if issues else " - no problems"))
    return 0
