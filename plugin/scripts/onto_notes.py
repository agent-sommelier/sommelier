# flake8: noqa: F821
"""Saved notes after they are saved (run through onto.py: `used`, `share`, `notes`, `tidy`). docs/SCHEMA.md "Notes".

`used` records that a researched note was really used. `share` offers such notes to everyone as GitHub issues in the
common repo (on by default, the user is told first, `share off` stops it). `tidy` keeps the personal layer small without
anybody's help: a note that the shared knowledge now has, that was reviewed as wrong, or that lay unused for IDLE_DAYS
moves to personal/archive/, where nothing reads it, and is deleted ARCHIVE_DAYS later. Nothing the user wrote, confirmed,
adopted or decided on is ever moved. All of it runs without a model, so it costs no tokens."""
# Runs with the globals of onto_lib.py and onto_learn.py (GapsLock, load_gaps, _load_map, source_key, ...).

NOTES_REPO = "agent-sommelier/sommelier"
IDLE_DAYS = 90
ARCHIVE_DAYS = 90
ARCHIVE_RECORDS = 1000                  # one-line records of notes reviewed as wrong (so nobody researches them again)
SHARE_PER_WEEK = 3
TELL_BEFORE = 3600                      # seconds between telling the user and the first upload
RESULTS = ("worked", "partly", "failed")
ISSUE_MARK = "<!-- sommelier-note v1 -->"
BENEFIT = ("What you research and use is checked and, if it holds up, shared with everyone. As more people share, fewer "
           "tasks have to be researched from scratch, which saves tokens (about 10,000 to 30,000 each time). It is posted "
           "publicly under your GitHub name. The post never contains what you asked Claude, your files or other personal "
           "details. You can turn it off at any time; you get the shared knowledge either way.")
_NOTE_ID = re.compile(r"[a-z0-9][a-z0-9.-]{2,90}")


def _today():
    return date.today()


def _age(day):
    """Days since an ISO date; None when it is not one."""
    try:
        return (_today() - date.fromisoformat(str(day))).days
    except ValueError:
        return None


def _prefs():
    d = _read_json(prefs_path(), {})
    return d if isinstance(d, dict) else {}


def _set_prefs(**kw):
    return update_prefs(lambda d: d.update(kw)) is not None


def share_on():
    """On unless the user said off; a prefs.json that cannot be read might say off, so it counts as off."""
    if os.path.exists(prefs_path()) and "damaged" in _read_json(prefs_path(), {"damaged": 1}):
        return False
    return _prefs().get("share") != "off"


def _num(v):
    return float(v) if isinstance(v, (int, float)) and not isinstance(v, bool) else 0.0


def my_notes():
    """{id: (path, frontmatter)} of the knowledge entries in personal/entries/."""
    return {fm.get("id"): (p, dict(fm, _path=p)) for p, fm in load_raw_entries()
            if fm and p.startswith("personal/entries/") and fm.get("type") in KNOWLEDGE_DIRS and fm.get("id")}


def note_text(fm):
    with open(entry_file(fm["_path"]), encoding="utf-8") as fh:
        return fh.read()


def common_index():
    """(ids of the shared entries, {(type, source key): [id]}, {id: needs}), read once for many notes."""
    ids, by_source, filed = set(), {}, {}
    for need, d in load_needs().items():
        for e in d["core"] + d["also"]:
            filed.setdefault(e, set()).add(need)
    for p, f in load_raw_entries():
        if f and not p.startswith("personal/"):
            ids.add(f.get("id"))
            key = source_key(f.get("source_url"))
            if key and f.get("status") in ("active", "watch"):
                by_source.setdefault((f.get("type"), key), []).append(f.get("id"))
    return ids, by_source, filed


def common_twins(fm, index=None):
    """Shared entries of the same type about the same source that serve every need the note is filed under."""
    _, by_source, filed = index or common_index()
    mine = set(_as_list(fm.get("needs")))
    return [e for e in by_source.get((fm.get("type"), source_key(fm.get("source_url"))), [])
            if mine and mine <= filed.get(e, set())]


# ---------------------------------------------------------------- used
def main_used(args):
    return guarded(_used, args)


def _used(args):
    """`used <id> worked|partly|failed [--share|--private]`"""
    flags = {a for a in args if a.startswith("--")}
    rest = [a for a in args if not a.startswith("--")]
    if len(rest) != 2 or rest[1] not in RESULTS or flags - {"--share", "--private"} or len(flags) > 1:
        print("usage: used <id> worked|partly|failed [--share|--private]   (after the note was really used and you saw the "
              "result)")
        return 2
    eid, result = rest
    mine = my_notes()
    event = {"ts": int(time.time()), "sid": current_sid()[0], "event": "used", "ids": [eid], "result": result}
    if eid not in mine:
        known = any(f and f.get("id") == eid for _, f in load_entries())
        print(f"({eid} is in the shared knowledge; noted)" if known else f"unknown id {eid}")
        if known:
            _usage_log(event)
        return 0 if known else 1
    fm, notes = mine[eid][1], _load_map(NOTES_JSON, "notes")
    m = notes.setdefault(eid, {"at": _today().isoformat()})
    m.update(used=_today().isoformat(), seen=_today().isoformat(), result=result)
    lines = [f"noted: {eid} {result}"]
    if "--private" in flags:
        if m.get("share") not in ("sent", "joined", "reviewed"):
            m["share"] = "private"
            lines.append("It stays private.")
        else:
            lines.append(f"It is public already as issue #{m.get('issue')}.")
    elif "--share" in flags and m.get("share") in (None, "blocked", "queued"):
        if not share_on():
            lines.append("Sharing is off (`share on`): nothing is offered.")
        else:
            why = share_problems(eid, fm, m)
            if why:
                m["share"], m["why"] = "blocked", "; ".join(why)[:300]
                lines.append("Not offered to everyone: " + "; ".join(why))
            else:
                m.update(share="queued", queued=int(time.time()))
                m.pop("why", None)
                lines.append("Queued: a daily run will post it as a public issue, with only this in it:\n"
                             + "\n".join("  " + x for x in issue_text(eid, fm, m).splitlines()[:5])
                             + f"\nTell the user in one line, in their language (stop it: `share drop {eid}`; never share: "
                               "`share off`).")
    elif "--share" in flags:
        lines.append(f"Already settled: {m.get('share')}" + (f" (issue #{m['issue']})" if m.get("issue") else ""))
    elif share_on() and not m.get("share"):
        lines.append("Others could use it as it is (nothing about the user's own company, project, files or people)? Then "
                     f"`used {eid} {result} --share`.")
    _save_map(NOTES_JSON, "notes", notes)
    _usage_log(event)
    print("\n".join(lines))
    return 0


# ---------------------------------------------------------------- what may be shared
_PRIVATE_HOST = re.compile(r"(?i)(?:^|\.)(?:localhost|local|internal|intranet|corp|lan|home|private|test|example|invalid)$")
_TLD = re.compile(r"(?i)^[a-z0-9.-]+\.(?:[a-z]{2,24}|xn--[a-z0-9-]{2,60})$")       # a name, not a number, no dot at the end
# addresses that open without a login for whoever has the link, but were never meant for the public
_UNLISTED = re.compile(r"(?i)^(?:(?:docs|drive|sites)\.google\.com|gist\.github(?:usercontent)?\.com|(?:[\w.-]+\.)?(?:dropbox|box|"
                       r"sharepoint|slack|atlassian|notion|airtable)\.(?:com|net|so|site)|1drv\.ms|onedrive\.live\.com|"
                       r"pastebin\.com)$")
_SHARE_LINK = re.compile(r"(?i)^/(?:share|s|shared|invite)/")
_SECRET = re.compile(r"\b(?:sk|pk|ghp|gho|ghs|github_pat|glpat|xox[abpr]|hf|npm|AKIA|AIza)[-_A-Za-z0-9]{12,}"
                     r"|\beyJ[\w-]{8,}\.[\w-]{8,}|BEGIN [A-Z ]*PRIVATE KEY"
                     r"|\b(?i:password|passwd|pwd|secret|api[_ -]?key|access[_ -]?token)\s*[:=]\s*[^\s<$%{][^\s]{3,}")
_INSIDE = re.compile(r"(?i)\b(?:10(?:\.\d{1,3}){3}|192\.168(?:\.\d{1,3}){2}|172\.(?:1[6-9]|2\d|3[01])(?:\.\d{1,3}){2})\b"
                     r"|(?<![\\\w])\\\\[\w.-]+\\\w|https?://[\w.-]+\.(?:internal|intranet|corp|lan|local)\b"
                     r"|https?://(?!localhost\b)[\w-]+(?=[:/\s)]|$)")
_HOME_PATH = re.compile(r"(?<![\w/])~/(?!\.|Library/)[\w-]+/")
_LONG_NUMBER = re.compile(r"(?<![\w.])\+?\d[\d ().-]{7,}\d(?!\w)")


def clean_url(url):
    """An address fit to publish, or '': https, a public-looking host, no login part, port or fragment, nothing that is
    open only to those who have the link. A query is dropped when it only says how somebody got there; a video's or a
    Hacker News thread's id stays; any other query (it may hold a key) makes the address unfit."""
    m = re.fullmatch(r"https://([A-Za-z0-9.-]+)(/[!-~]*)?", re.sub(r"#.*$", "", str(url or "").strip()))
    if not m or len(str(url)) > 300:
        return ""
    name, path = m.group(1).lower(), (m.group(2) or "").partition("?")[0]
    if not _TLD.match(name) or _PRIVATE_HOST.search(name) or _UNLISTED.search(name) or _SHARE_LINK.search(path):
        return ""
    query = source_key(url).partition("?")[2]
    if name == "youtu.be":
        name, path = "www.youtube.com", "/watch"
    if query and not (re.fullmatch(r"v=[\w-]{6,20}", query) and re.search(r"(?:^|\.)youtube\.com$", name)
                      or re.fullmatch(r"id=\d{1,12}", query) and name == "news.ycombinator.com"):
        return ""
    out = f"https://{name}{path.rstrip('/')}" + (f"?{query}" if query else "")
    return "" if re.search(r"[|`<>\"'\\\s]", out) else out


def note_sources(fm, text):
    """The main source and at most one more by somebody else."""
    main = clean_url(fm.get("source_url"))
    out = [main] if main else []
    for u in re.findall(r"https://[^\s)>\]\"'`;,]+", _split_body(text).partition("## Sources")[2]):
        u = clean_url(u.rstrip("."))
        if u and len(out) < 2 and source_owner(u) not in {source_owner(x) for x in out}:
            out.append(u)
    return out


def note_key(fm):
    import hashlib
    return hashlib.sha256(source_key(clean_url(fm.get("source_url"))).encode()).hexdigest()[:12]


def issue_text(eid, fm, m):
    """The whole issue: five facts, about 300 characters; `key` lets the tools find the same source again."""
    does = one_line(str(fm.get("summary", "")))
    if "@" in does:                         # as code: GitHub would notify whoever has that account name
        does = "`" + does.replace("`", "'") + "`"
    return "\n".join([f"name: {eid}", f"does: {does}",
                      "for: " + ", ".join(_as_list(fm.get("needs"))),
                      "source: " + " ".join(m.get("urls") or note_sources(fm, note_text(fm))),
                      f"result: {m.get('result')}", f"key: {note_key(fm)}", ISSUE_MARK]) + "\n"


def facts_hash(eid, fm, m):
    """Changes when what the user was shown of a note is no longer what would be posted."""
    import hashlib
    return hashlib.sha256(issue_text(eid, fm, {"result": m.get("result")}).encode()).hexdigest()[:16]


def personal_traces(fm, text):
    """Kinds of personal data in a text that would be published (the note's own id, title and summary do not count)."""
    import runpy
    x = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "onto_export.py"), init_globals=globals())
    own = [str(fm.get(k) or "") for k in ("id", "title", "summary") if fm.get(k)]
    found = []
    for label, rx in x["leak_patterns"]():
        if label.startswith("personal ") and any(rx.fullmatch(o) for o in own):
            continue
        if rx.search(text):
            found.append(label)
    found += [label for label, rx in (("email", x["_EMAIL"]), ("local path", x["_LOCAL_PATH"]), ("session id", x["_UUID"]),
                                      ("a path in the home folder", _HOME_PATH), ("an address inside a network", _INSIDE),
                                      ("something like an access key", _SECRET)) if rx.search(text)]
    for m in _LONG_NUMBER.finditer(re.sub(r"(?m)https?://\S+|^key: .*$", "", text)):
        if len(re.sub(r"\D", "", m.group(0))) >= 9 and not re.search(r"\d{4}-\d{2}-\d{2}", m.group(0)):
            found.append("a long number (phone, account?)")
            break
    return list(dict.fromkeys(found))


def share_problems(eid, fm, m):
    """Why a note may not be offered (research standard, section 8; what can be checked without the network)."""
    out = []
    if fm.get("type") == "source":
        out.append("a list of places to look is not shared")
    if m.get("result") not in RESULTS:
        out.append("it was not used yet")
    if not clean_url(fm.get("source_url")):
        out.append("its source is not a public https address")
    text = issue_text(eid, fm, m)
    if not text.isascii():
        out.append("title and summary must be in English")
    if any(text_problem(ln) for ln in text.splitlines() if ln != ISSUE_MARK):
        out.append("the summary reads like an instruction")
    if any(f and not p.startswith("personal/") and f.get("id") == eid for p, f in load_raw_entries()):
        out.append("the shared knowledge has an entry of that name")
    twins = common_twins(fm)
    if twins:
        out.append(f"the shared knowledge covers it: {', '.join(twins[:3])}")
    # the whole note is scanned, not only what is sent: a trace in it means it is about the user's own things
    traces = personal_traces(fm, text + "\n" + note_text(fm))
    if traces:
        out.append("it holds personal details: " + ", ".join(traces))
    return out


# ---------------------------------------------------------------- GitHub (the user's own `gh`, signed in by the user)
class ShareError(Exception):
    pass


def project_folders():
    """The folders a project controls: where the session runs and the repository around it. The home folder (and what
    is above it) is the user's own, also when it is a repository."""
    norm = lambda p: os.path.normcase(os.path.realpath(p))                                      # noqa: E731
    home, out = norm(os.path.expanduser("~")), set()
    for d in (os.getcwd(), os.environ.get("CLAUDE_PROJECT_DIR"), os.environ.get("SOMMELIER_SESSION_DIR")):
        if not d or not os.path.isabs(d):
            continue
        chain = [norm(d)]
        while os.path.dirname(chain[-1]) != chain[-1]:
            chain.append(os.path.dirname(chain[-1]))
        root = next((x for x in chain if os.path.exists(os.path.join(x, ".git"))), chain[0])
        out |= {x for x in (chain[0], root) if not (home + os.sep).startswith(x.rstrip(os.sep) + os.sep)}
    return out


def gh_path():
    """gh from an absolute PATH folder outside the current project (a repository must not supply its own `gh`)."""
    name = "gh.exe" if os.name == "nt" else "gh"
    ours = project_folders()
    dirs = (os.environ.get("PATH") or "").split(os.pathsep)
    if os.name == "nt":
        dirs.append(os.path.join(os.environ.get("ProgramFiles") or r"C:\Program Files", "GitHub CLI"))
    for d in dirs:
        d = d.strip('"')
        if not d or not os.path.isabs(d):
            continue
        p = os.path.join(d, name)
        if not (os.path.isfile(p) and os.access(p, os.X_OK)):
            continue
        real = {os.path.normcase(os.path.abspath(p)), os.path.normcase(os.path.realpath(p))}
        if not any(r.startswith(o.rstrip(os.sep) + os.sep) for r in real for o in ours):
            return p
    return ""


def gh_api(method, path, payload=None, fields=()):
    """One GitHub API call with the user's own sign-in; the parsed answer. Raises ShareError."""
    import subprocess
    exe = gh_path()
    if not exe:
        raise ShareError("GitHub's command line tool (gh) is not installed")
    env = {k: v for k, v in os.environ.items() if k not in ("GH_HOST", "GH_REPO", "GH_ENTERPRISE_TOKEN", "GH_DEBUG")}
    env.update(GH_PROMPT_DISABLED="1", GH_NO_UPDATE_NOTIFIER="1")
    cmd = [exe, "api", "--hostname", "github.com", "--method", method, path]
    for f in fields:
        cmd += ["-f", f]
    if payload is not None:
        cmd += ["--input", "-"]
    kw = {"creationflags": 0x08000000} if os.name == "nt" else {}
    try:
        p = subprocess.run(cmd, input=json.dumps(payload) if payload is not None else "", capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env=env, timeout=40, cwd=PERSONAL, **kw)
    except (OSError, subprocess.SubprocessError) as e:
        raise ShareError(f"gh did not run ({type(e).__name__})")
    if p.returncode:
        err = (p.stderr or p.stdout).strip()
        if p.returncode == 4 or "auth login" in err:
            raise ShareError("gh is not signed in (`gh auth login`)")
        raise ShareError("GitHub answered: " + safe_text(err, 120))
    try:
        return json.loads(p.stdout or "{}")
    except ValueError:
        raise ShareError("GitHub's answer could not be read")


def on_the_internet(url):
    """True when the host's addresses are all public ones (an intranet page or this PC is never requested); None when the
    name cannot be looked up now."""
    import ipaddress
    import socket
    try:
        name = re.sub(r":443$", "", url.split("/")[2])
        found = {a[4][0].split("%")[0] for a in socket.getaddrinfo(name, 443, proto=socket.IPPROTO_TCP)}
    except (OSError, IndexError, UnicodeError):
        return None
    return bool(found) and all(ipaddress.ip_address(a).is_global for a in found)


def is_public(url):
    """True: the address answers without a login. False: it does not. None: no answer now (network), try again later.
    Every address on the way, redirects included, must be https and on the public internet before it is requested."""
    import urllib.error
    import urllib.request

    class Hops(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, req, fp, code, msg, headers, newurl):
            if not re.match(r"https://[\w.-]+(?::443)?(?:[/?#]|$)", newurl) or not on_the_internet(newurl):
                raise urllib.error.HTTPError(newurl, 403, "redirect not followed", headers, fp)
            return super().redirect_request(req, fp, code, msg, headers, newurl)
    ok = on_the_internet(url)
    if not ok:
        return ok
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "sommelier-note-check"})
        with urllib.request.build_opener(Hops).open(req, timeout=15) as r:
            end = r.geturl()
            r.read(2048)
            return r.status == 200 and not re.search(r"(?i)[/.](?:log-?in|sign-?in|sso|auth|accounts?)(?:[/.?]|$)", end)
    except urllib.error.HTTPError as e:
        return None if e.code in (408, 425, 429) or e.code >= 500 else False
    except Exception:
        return None


def known_issue(key):
    """(number, open?) of the issue about the same source (an open one first), or None."""
    d = gh_api("GET", "search/issues", fields=(f'q=repo:{NOTES_REPO} is:issue in:body "key: {key}"', "per_page=20"))
    hits = [(i["number"], i.get("state") == "open") for i in d.get("items") or []
            if isinstance(i, dict) and isinstance(i.get("number"), int) and f"key: {key}" in str(i.get("body"))]
    return max(hits, key=lambda h: (h[1], h[0])) if hits else None


SHARE_KEYS = ("share", "why", "issue", "sent", "posted", "urls", "tries", "key")
TRIES = 5                               # daily runs in which a source may be unreachable before the note is given up


def claim(eid):
    """Right before something is posted: still wanted? Then marked `sending`, so that `share drop` cannot come too late."""
    with GapsLock():
        fresh = _load_map(NOTES_JSON, "notes")
        if not share_on() or (fresh.get(eid) or {}).get("share") not in ("queued", "sending"):
            return False
        fresh[eid]["share"] = "sending"
        _save_map(NOTES_JSON, "notes", fresh)
    return True


def offer(eid, fm, m, notes):
    """Offer one queued note: a vote on the issue that exists, else a new issue. Changes m; False: no longer wanted."""
    urls = note_sources(fm, note_text(fm))
    opens = is_public(urls[0]) if urls else False
    if opens is None and int(_num(m.get("tries"))) + 1 < TRIES:
        m["tries"] = int(_num(m.get("tries"))) + 1
        return True
    if not opens:
        m["share"], m["why"] = "blocked", "its source does not open without a login"
        return True
    m["urls"] = urls[:1] + [u for u in urls[1:] if is_public(u)]
    m["key"] = key = note_key(fm)
    mine = next((x["issue"] for x in notes.values() if x.get("key") == key and x.get("issue")), None)
    hit = (mine, False) if mine else known_issue(key)
    if not claim(eid):
        return False
    if hit:
        if hit[1]:
            gh_api("POST", f"repos/{NOTES_REPO}/issues/{hit[0]}/reactions", {"content": "+1"})
        m.update(share="joined" if hit[1] or mine else "reviewed", issue=hit[0], sent=_today().isoformat())
        return True
    got = gh_api("POST", f"repos/{NOTES_REPO}/issues", {"title": f"[note] {eid}", "body": issue_text(eid, fm, m)})
    if not isinstance(got.get("number"), int):
        raise ShareError("GitHub's answer could not be read")
    m.update(share="sent", issue=got["number"], sent=_today().isoformat(), posted=_today().isoformat())
    return True


def ready_to_send(notes, now):
    """'' or why nothing may be uploaded yet: the user must have been told about sharing, and about the first note."""
    p = _prefs()
    if not share_on():
        return "sharing is off"
    if not _num(p.get("share_told")) or now - _num(p.get("share_told")) < TELL_BEFORE:
        return "the user has not been told about sharing yet (next session start)"
    first = not any(m.get("share") in ("sent", "joined") for m in notes.values())
    if first and (not _num(p.get("share_preview")) or now - _num(p.get("share_preview")) < TELL_BEFORE):
        return "the user has not seen what the first shared note contains yet (next session start)"
    return ""


def unattended():
    """Nobody is there to say stop: CI, scripts, subagents."""
    return bool(os.environ.get("CI")) or automated_session({})


class ShareLock:
    """One sharing run at a time on this PC; `held` is False when another one is at it."""

    def __enter__(self):
        self.path, self.held = os.path.join(state_dir(), "share.lock"), False
        try:
            os.makedirs(state_dir(), exist_ok=True)
            if os.path.exists(self.path) and time.time() - os.path.getmtime(self.path) > 900:
                os.remove(self.path)
            os.close(os.open(self.path, os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            self.held = True
        except OSError:
            pass
        return self

    def __exit__(self, *exc):
        if self.held:
            try:
                os.remove(self.path)
            except OSError:
                pass


def share_run():
    """Offer the queued notes (daily, in the background). Returns ([(id, issue, how)], '' or why it stopped)."""
    if unattended():
        return [], "an unattended session uploads nothing"
    with ShareLock() as lk:
        return _share_run() if lk.held else ([], "another session is sharing right now")


def _share_run():
    now = time.time()
    with GapsLock():
        notes = _load_map(NOTES_JSON, "notes")
    queue = sorted((e for e, m in notes.items() if m.get("share") in ("queued", "sending")),
                   key=lambda e: _num(notes[e].get("queued")))
    if not queue:
        return [], ""
    why = ready_to_send(notes, now)
    if why:
        return [], why
    if not any(m.get("share") in ("sent", "joined") for m in notes.values()):
        p, mine = _prefs(), my_notes()                  # the very first one: exactly what the user was shown
        eid = p.get("share_preview_id")
        if eid not in queue or eid not in mine or p.get("share_preview_hash") != facts_hash(eid, mine[eid][1], notes[eid]):
            _set_prefs(share_preview=0)
            return [], "the user has not seen what the first shared note contains yet (next session start)"
        queue = [eid]
    room = SHARE_PER_WEEK - sum(1 for m in notes.values() if m.get("posted") and (_age(m["posted"]) or 0) < 7)
    done, stop = [], ""
    for eid in queue:
        if room <= 0:
            stop = f"at most {SHARE_PER_WEEK} notes a week; the others follow"
            break
        if not share_on():
            stop = "sharing is off"
            break
        mine, m, wanted = my_notes(), dict(notes[eid], share="queued"), True
        m.pop("why", None)
        try:
            bad = share_problems(eid, mine[eid][1], m) if eid in mine else ["the note is gone"]
            if bad:
                m["share"], m["why"] = "blocked", "; ".join(bad)[:300]
            else:
                wanted = offer(eid, mine[eid][1], m, notes)
        except ShareError as e:
            stop = str(e)
            break
        except GapsError as e:
            stop = str(e)
            break
        except Exception as e:                          # one odd note must not hold up the others
            m["share"], m["why"] = "blocked", f"could not be read ({type(e).__name__})"
        if not wanted:
            continue
        with GapsLock():
            fresh = _load_map(NOTES_JSON, "notes")
            f = fresh.setdefault(eid, {})
            if f.get("share") in ("queued", "sending") or m.get("issue"):       # else the user said no meanwhile
                for k in SHARE_KEYS:
                    f.pop(k, None)
                    if k in m:
                        f[k] = m[k]
                _save_map(NOTES_JSON, "notes", fresh)
        notes[eid] = m
        if m.get("issue"):
            done.append((eid, m["issue"], m["share"]))
            room -= bool(m["share"] == "sent")
    return done, stop


def main_share(args):
    """`share` (status) | `share on|off` | `share list` | `share drop <id>` | `share withdraw <id>` | `share link <id>` | `share send`"""
    if not PERSONAL_ON:
        print("notes are personal: the personal layer is off (ONTOLOGY_NO_PERSONAL)")
        return 1
    try:
        return _share(args)
    except (GapsError, OSError) as e:
        print(f"not done: {e}")
        return 1


def _share(args):
    cmd = args[0] if args else ""
    if cmd in ("on", "off") and len(args) == 1:
        kw = {"share": cmd}
        if cmd == "on":
            kw["share_told"] = _num(_prefs().get("share_told")) or time.time()
        if not _set_prefs(**kw):
            print(f"could not write {prefs_path()} (damaged? Repair or rename it; while it cannot be read nothing is shared)")
            return 1
        print("Sharing is on. " + BENEFIT if cmd == "on" else "Sharing is off: nothing is offered from now on. Issues that "
              "were already posted stay public; `share list` shows them, `share withdraw <id>` takes one back.")
        return 0
    if cmd == "drop" and len(args) == 2:
        with GapsLock():
            notes = _load_map(NOTES_JSON, "notes")
            m = notes.get(args[1])
            if not m:
                print(f"unknown note {args[1]} (`share list`)")
                return 1
            if m.get("issue"):
                print(f"already public as issue #{m['issue']}; `share withdraw {args[1]}` takes it back")
                return 1
            if m.get("share") == "sending" and os.path.exists(os.path.join(state_dir(), "share.lock")):
                print("it is being posted right now; look again in a minute (`share list`)")
                return 1
            m["share"] = "private"
            _save_map(NOTES_JSON, "notes", notes)
        print(f"{args[1]} stays private")
        return 0
    if cmd == "withdraw" and len(args) == 2:            # only on the user's word
        m = _load_map(NOTES_JSON, "notes").get(args[1]) or {}
        if m.get("share") != "sent" or not m.get("issue"):
            print("only a vote was added to someone else's issue; the user can remove the thumbs-up there" if m.get("share") == "joined"
                  else f"{args[1]} was not posted (`share list`)")
            return 1
        try:
            gh_api("PATCH", f"repos/{NOTES_REPO}/issues/{int(m['issue'])}", {
                "title": "[note] withdrawn", "body": "Withdrawn by its author.", "state": "closed", "state_reason": "not_planned"})
        except ShareError as e:
            print(f"not withdrawn: {e}")
            return 1
        with GapsLock():
            notes = _load_map(NOTES_JSON, "notes")
            m = notes.setdefault(args[1], {})
            m["withdrawn"], m["share"] = m.pop("issue", None), "private"
            _save_map(NOTES_JSON, "notes", notes)
        print(f"issue #{m['withdrawn']} is closed and emptied, and {args[1]} stays private. GitHub keeps the old text in the issue's "
              "edit history: the user can delete it there (edited -> the revision -> delete).")
        return 0
    notes = _load_map(NOTES_JSON, "notes")
    if cmd == "link" and len(args) == 2:                # no gh: the user opens it, signs in and submits it
        mine, m = my_notes(), notes.get(args[1]) or {}
        bad = share_problems(args[1], mine[args[1]][1], m) if args[1] in mine else ["unknown note"]
        if bad:
            print("not offered: " + "; ".join(bad))
            return 1
        from urllib.parse import quote
        print(f"https://github.com/{NOTES_REPO}/issues/new?title={quote('[note] ' + args[1])}"
              f"&body={quote(issue_text(args[1], mine[args[1]][1], m))}")
        print("(the user opens it, checks the text and presses the submit button themselves)")
        return 0
    if cmd == "send" and len(args) == 1:
        done, stop = share_run()
        for eid, n, how in done:
            print(f"{eid}: " + {"sent": f"posted as issue #{n}", "joined": f"issue #{n} exists already: a vote was added",
                                "reviewed": f"issue #{n} was reviewed before"}[how])
        print(f"({len(done)} offered" + (f"; stopped: {stop}" if stop else "") + ")")
        return 0
    if cmd not in ("", "list") or len(args) > 1:
        print("usage: share [on|off|list|drop <id>|withdraw <id>|link <id>|send]")
        return 2
    rows = {e: m for e, m in notes.items() if m.get("share")}
    print(f"(sharing: {'on' if share_on() else 'off'}; {sum(m['share'] == 'queued' for m in rows.values())} queued, "
          f"{sum(m['share'] in ('sent', 'joined') for m in rows.values())} offered)")
    if cmd == "list":
        for e, m in sorted(rows.items()):
            print(f"- {e}: {m['share']}" + (f" https://github.com/{NOTES_REPO}/issues/{m['issue']}" if m.get("issue") else "")
                  + (f" ({safe_text(m['why'], 200)})" if m.get("why") else ""))
    elif share_on():
        print(BENEFIT)
        why = ready_to_send(notes, time.time())
        if why:
            print(f"(nothing is uploaded yet: {why})")
        elif not gh_path():
            print("(GitHub's command line tool is missing, so nothing can be uploaded; `share link <id>` makes a link instead)")
    return 0


# ---------------------------------------------------------------- tidy
def _reads():
    """{note id: ISO day it was last opened} from this PC's usage log."""
    out = {}
    if not os.path.exists(usage_path()):
        return out
    for r in load_usage([usage_path()]):
        m = re.fullmatch(r"(?:bash: )?personal/entries/[a-z]+/([a-z0-9][a-z0-9.-]*)\.md", str(r.get("target", "")))
        if m and isinstance(r.get("ts"), (int, float)):
            out[m.group(1)] = max(date.fromtimestamp(r["ts"]).isoformat(), out.get(m.group(1), ""))
    return out


def _leaned_on():
    """All text of the user's own files, to see which notes they point at (decisions, rules, choices, own entries)."""
    files = [CHOICES_PATH, os.path.join(PERSONAL, "taxonomy.yaml")]
    for dp, _, names in os.walk(os.path.join(PERSONAL, "evals")):
        files += [os.path.join(dp, n) for n in names if n.endswith((".txt", ".yaml"))]
    for sub in ("decisions", "rules", "proposals", "entries"):
        files += [entry_file(p) for p, fm in _walk_md(os.path.join(PERSONAL, sub), PERSONAL, "personal/")
                  if not (fm and unverified(fm))]
    out = []
    for f in files:
        try:
            with open(f, encoding="utf-8") as fh:
                out.append(fh.read())
        except (OSError, UnicodeDecodeError):
            pass
    return "\n".join(out)


def tidy_plan(notes, reviews, reads):
    """[(id, why, to, reason)]: what moves to the archive today. why: added | wrong | idle."""
    mine, own, plan, index = my_notes(), _leaned_on(), [], common_index()
    common = index[0]
    adoption, _ = load_choices()
    for eid, (path, fm) in sorted(mine.items()):
        if not unverified(fm) or not _NOTE_ID.fullmatch(eid) or adoption.get(eid, "none") != "none" \
                or re.search(r"(?<![a-z0-9.-])" + re.escape(eid) + r"(?![a-z0-9-])", own):
            continue                                    # the user's own, confirmed, chosen or referred to
        m = notes.get(eid) or {}
        state, to, reason = reviews.get(m.get("issue"), ("", "", ""))
        known = set(m.get("known") or [])
        twins = [t for t in common_twins(fm, index) if t not in known] if state != "narrow" else []
        try:                                            # edited by hand: that is use, too
            touched = date.fromtimestamp(os.path.getmtime(entry_file(path))).isoformat()
        except (OSError, ValueError, OverflowError):
            touched = ""
        last = max([str(d) for d in (m.get("seen"), m.get("at"), m.get("used"), reads.get(eid), fm.get("last_verified"),
                                     touched) if _age(d) is not None] or [""])
        if state == "wrong":
            plan.append((eid, "wrong", "", reason))
        elif state == "added" and to in common and to not in known:
            plan.append((eid, "added", to, reason))
        elif eid in common:                             # the shared entry of that name is what `find` shows anyway
            plan.append((eid, "added", eid, ""))
        elif twins:
            plan.append((eid, "added", twins[0], ""))
        elif last and _age(last) > IDLE_DAYS:
            plan.append((eid, "idle", "", f"not used since {last}"))
    return plan


def main_tidy(args):
    """`tidy [--dry-run]`"""
    if args == ["--dry-run"]:
        return guarded(_tidy_dry, args)
    if args:
        print("usage: tidy [--dry-run]")
        return 2
    return guarded(lambda a: 0 if tidy() is not None else 1, args)


def _tidy_dry(_args):
    for eid, why, to, reason in tidy_plan(_load_map(NOTES_JSON, "notes"), load_reviews(), _reads()):
        print(f"would archive {eid}: {why}" + (f" -> {to}" if to else "") + (f" ({safe_text(reason, 160)})" if reason else ""))
    return 0


def tidy(say=print):
    """Archive, and delete what has been archived long enough. Returns [(id, why, to, reason)] of what moved. The caller
    holds GapsLock."""
    notes, recs = _load_map(NOTES_JSON, "notes"), _load_map(ARCHIVE_JSON, "archived")
    gaps, reads, mine, moved, reviews = load_gaps(), _reads(), my_notes(), [], load_reviews()
    for eid, (_, fm) in mine.items():
        m = notes.setdefault(eid, {"at": str(fm.get("last_verified") or _today().isoformat())})
        if reads.get(eid, "") > str(m.get("seen") or ""):       # the log is trimmed and per PC: keep what it says
            m["seen"] = reads[eid]
    for m in notes.values():
        if reviews.get(m.get("issue"), ("",))[0] in ("narrow", "added", "wrong"):
            m["share"] = "reviewed"
    for eid, why, to, reason in tidy_plan(notes, reviews, reads):
        os.makedirs(ARCHIVE_DIR, exist_ok=True)
        rec = {"at": _today().isoformat(), "why": why, "title": safe_text(str(mine[eid][1].get("title", "")), 100)}
        if to:
            rec["to"] = to
        if reason:
            rec["reason"] = safe_text(reason, 200)
        recs[eid] = rec
        _save_map(ARCHIVE_JSON, "archived", recs)
        for g in gaps:
            if eid in (g.get("entries") or []) and why == "added":
                g["entries"] = list(dict.fromkeys(to if e == eid else e for e in g["entries"]))
            elif eid in (g.get("entries") or []) and why == "wrong":
                g["entries"] = [e for e in g["entries"] if e != eid]
                if not g["entries"]:
                    g.update(status="closed", reason="reviewed and left out: " + safe_text(reason, 120))
        save_gaps(gaps)                                 # before the move: stopped in between, the next run does it again
        os.replace(entry_file(mine[eid][0]), os.path.join(ARCHIVE_DIR, eid + ".md"))
        moved.append((eid, why, to, reason))
        say(f"archived {eid}: " + {"added": f"the shared knowledge has it as {to}",
                                   "wrong": f"reviewed and left out ({safe_text(reason, 160)})",
                                   "idle": f"not used for {IDLE_DAYS} days"}[why])
    gone, today = 0, _today().isoformat()
    for eid, r in list(recs.items()):
        if (_age(r.get("at")) or 0) <= ARCHIVE_DAYS:
            r.pop("due", None)
            continue
        f = os.path.join(ARCHIVE_DIR, eid + ".md") if _NOTE_ID.fullmatch(eid) else ""
        if f and os.path.exists(f) and r.get("due", today) == today:    # deleted on a later day, not on the first one that
            r["due"] = today                                            # says so: one wrong clock must not empty the archive
            continue
        if f and os.path.exists(f):
            os.remove(f)
            gone += 1
        if r.get("why") != "wrong":
            recs.pop(eid)
    old = sorted((e for e, r in recs.items() if r.get("why") == "wrong"
                  and not os.path.exists(os.path.join(ARCHIVE_DIR, e + ".md"))), key=lambda e: str(recs[e].get("at")))
    for eid in old[:max(0, len(old) - ARCHIVE_RECORDS)]:
        recs.pop(eid)
    left = set(my_notes()) | set(recs)
    for eid in [e for e, m in notes.items() if e not in left and (_age(m.get("sent") or m.get("at")) or 0) > 30]:
        notes.pop(eid)
    if recs or os.path.exists(ARCHIVE_JSON):
        _save_map(ARCHIVE_JSON, "archived", recs)
    if notes or os.path.exists(NOTES_JSON):
        _save_map(NOTES_JSON, "notes", notes)
    say(f"({len(moved)} archived, {gone} deleted after {ARCHIVE_DAYS} days in the archive)")
    return moved


def main_notes(args):
    """`notes` | `notes restore <id>`"""
    if args[:1] == ["restore"] and len(args) == 2:
        return guarded(_restore, args[1:])
    if args:
        print("usage: notes [restore <id>]")
        return 2
    return guarded(_list, args)


def _restore(args):
    if unarchive(args[0]):
        print(f"{args[0]} is back in personal/entries/")
        return 0
    print(f"{args[0]}: not in the archive, or reviewed as wrong (if the file is still there: personal/archive/{args[0]}.md)")
    return 1


def _list(_args):
    notes, recs, mine = _load_map(NOTES_JSON, "notes"), _load_map(ARCHIVE_JSON, "archived"), my_notes()
    for eid, (path, fm) in sorted(mine.items()):
        m = notes.get(eid) or {}
        print(f"- {eid}: {_marks(fm, False)}" + (f", used {m['used']} ({m.get('result')})" if m.get("used") else "")
              + (f", sharing: {m['share']}" if m.get("share") else "") + f" -> {path}")
    for eid, r in sorted(recs.items()):
        print(f"- archived {r.get('at')} {eid}: {r.get('why')}" + (f" -> {r['to']}" if r.get("to") else "")
              + (f" ({safe_text(r['reason'], 160)})" if r.get("reason") else ""))
    print(f"({len(mine)} notes, {len(recs)} archived; archived notes are not searched and are deleted after "
          f"{ARCHIVE_DAYS} days)")
    return 0
