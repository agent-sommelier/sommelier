"""`onto.py doctor`: read-only health check, Korean output (design-v2 B11). Kept out of onto.py so the hooks, which
import the engine on every call, do not pay for it. onto.py runs this file by explicit path with its own globals
(runpy, so `python -P` still imports nothing from this folder); it is not a standalone script."""
# flake8: noqa  (names such as ROOT, home, usage_summary come from the engine's globals, onto_lib.py)
import json
import os
import re
import sys
import time

# ---------------------------------------------------------------- doctor (read-only, Korean output)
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
        say(warn, "사용 기록 없음 (훅이 아직 실행되지 않았거나 기록 폴더에 쓸 수 없음)",
            "위의 훅 항목을 먼저 확인")
    else:
        recs = load_usage([usage_path()])
        started = {r.get("sid") for r in recs if r.get("event") == "session" and (r.get("ts") or 0) >= start}
        s = usage_summary([r for r in recs if r.get("sid") in started], start)
        n, days = s["users"], max(0.0, (now - start) / 86400)
        line = (f"최근 {days:.0f}일 (기록 시작 이후): 사용자 세션 {n}개 · 조회한 세션 {s['consulted']}개"
                f" ({s['consulted'] / (n or 1):.0%}) · 조회 {s['lookups']}회 (세션당 {s['lookups'] / (n or 1):.1f})"
                f" · 힌트 {s['hints']}회 중 후속 조회 {s['followed']}회 · 못 찾음/약함 "
                f"{s['results'].get('miss', 0) + s['results'].get('weak', 0)}회")
        if n < DOCTOR_MIN_SESSIONS or days < DOCTOR_MIN_DAYS:
            say("[참고]", f"아직 데이터가 부족합니다 ({days:.0f}일, 세션 {n}개)")
        elif s["consulted"] == 0:
            say(warn, line, "조회 기록이 한 번도 남지 않았습니다. 대개 기록 경로 문제입니다: 훅 matcher(PowerShell 포함)와 "
                            "CORE.md 가져오기를 확인하세요 (조회가 필요 없는 작업만 했다면 정상입니다)")
        elif s["hints"] >= 5 and s["followed"] == 0:
            say(warn, line, "힌트 뒤에 이어진 조회가 없습니다. 힌트가 맞지 않았을 수 있으니, 방해되면 해당 항목을 rejected로 "
                            "두거나 키워드를 좁히세요")
        else:
            say(ok, line)
        if len(s["misses"]) >= 5:
            say("[참고]", f"못 찾은/약한 조회 {len(s['misses'])}건: 주간 작업이 별칭·태그를 보강합니다 (onto.py stats 로 확인)")


def cmd_doctor():
    """Read-only health check in Korean. Never changes settings or files; prints fixes for the user to approve."""
    import shutil
    ok, warn, fixes = "[정상]", "[주의]", []
    issues = 0

    def say(tag, text, fix=None):
        nonlocal issues
        print(f"{tag} {text}")
        if fix:
            issues += 1
            for ln in fix.splitlines():
                print(f"       → {ln}")

    print("온톨로지 진단 (읽기 전용: 설정과 파일을 바꾸지 않습니다. "
          "→ 줄은 사용자가 승인하면 적용할 수 있는 수정안입니다)")
    v = sys.version_info
    if v < (3, 8):
        say(warn, f"Python {v.major}.{v.minor}: 너무 오래됨",
            "Python 3.11 이상 설치 (python.org 또는 winget install Python.Python.3.12)")
    else:
        say(ok, f"Python {v.major}.{v.minor}.{v.micro}"
            + ("" if v >= (3, 11) else " (3.11 미만: 훅의 -P 옵션 대신 -I 사용)"))
    git = shutil.which("git")
    is_repo = os.path.exists(os.path.join(ROOT, ".git"))
    say(ok if git and is_repo else "[참고]",
        ("git 있음" + ("" if is_repo else " (저장소는 git 체크아웃이 아님: 동기화 없이 조회만 동작)"))
        if git else "git 없음 (선택 사항: 조회·힌트는 동작, 주간 동기화만 꺼짐)")
    src = {"env": "환경변수 ONTOLOGY_ROOT", "config": f"설정 파일 {config_path().replace(os.sep, '/')}",
           "script": "스크립트 위치"}[ROOT_SRC]
    missing = [p for p in ("entries", "INDEX.md", "taxonomy.yaml") if not os.path.exists(os.path.join(ROOT, p))]
    if missing:
        say(warn, f"저장소 위치 {ROOT_FWD} ({src}): {', '.join(missing)} 없음",
            f"올바른 저장소 경로를 {config_path().replace(os.sep, '/')} 에 {{\"root\": \"<경로>\"}} 로 지정하거나 "
            "ONTOLOGY_ROOT 설정")
    else:
        say(ok, f"저장소 위치 {ROOT_FWD} (출처: {src})")
    if ROOT_SRC != "script" and os.path.normcase(ROOT) != os.path.normcase(SCRIPT_ROOT):
        say("[참고]", f"실행 중인 스크립트는 다른 체크아웃({SCRIPT_ROOT.replace(os.sep, '/')})에 있습니다: "
            "그 코드가 위 저장소의 데이터를 읽습니다")

    if not os.path.exists(os.path.join(ENGINE, "scripts", "session_start.sh")):
        # plugin layout (the common repo): the hooks and skills ship with the plugin; the plugin's own doctor checks
        # them, the personal folder and the knowledge release
        say("[참고]", "플러그인 구성: 훅·스킬은 sommelier 플러그인에 들어 있습니다. 전체 진단은 "
            f"python {ENGINE_FWD}/scripts/sommelier.py doctor")
        usage_section(say, ok, warn)
        print(f"요약: 수정 제안 {issues}건" + (" (모두 사용자 승인 후에만 적용)" if issues else " - 문제 없음"))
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
        say(warn, f"설정 파일을 읽지 못함 ({'; '.join(read_err)})",
            "JSON 문법 확인 (Claude Code의 /hooks 화면에서도 확인 가능)")
    on_windows = os.name == "nt"
    settings_p = os.path.join(home(), ".claude", "settings.json").replace("\\", "/")
    for ev, needle, tools in HOOK_EVENTS:
        found = [(m, c, f) for e, m, c, f in cmds if e == ev and needle in c.replace("\\", "/")]
        if not found:
            cmd = {"SessionStart": f"bash {ENGINE_FWD}/scripts/session_start.sh",
                   "UserPromptSubmit": f"python {ENGINE_FWD}/scripts/onto.py suggest",
                   "PostToolUse": f"python {ENGINE_FWD}/scripts/onto.py touch"}[ev]
            extra = ', "matcher": "Read|Grep|Glob|Skill|Bash|PowerShell"' if ev == "PostToolUse" else ""
            say(warn, f"{ev} 훅 없음 ({needle})",
                f"{settings_p} 의 hooks.{ev} 배열에 추가(기존 항목 유지): "
                f"{{{extra.lstrip(', ')}{', ' if extra else ''}\"hooks\": [{{\"type\": \"command\", \"command\": \"{cmd}\"}}]}}")
            continue
        m, c, f = found[0]
        where = "" if _rel_in_root(c) is not None else " (다른 위치의 스크립트를 가리킴)"
        if tools:
            need = [t for t in tools if (t != "PowerShell" or on_windows) and not _matcher_covers(m, t)]
            if need:
                say(warn, f"{ev} 훅 matcher \"{m}\"에 {', '.join(need)} 없음 ({f}){where}: 해당 도구로 한 조회·읽기가 기록되지 않음",
                    f"{home().replace(os.sep, '/')}/.claude/{f} 의 이 훅 matcher를 "
                    f"\"{'|'.join([x for x in m.split('|') if x] + need)}\" 로 변경 (다른 항목은 그대로)")
                continue
        say(ok if not where else warn, f"{ev} 훅 있음 ({f}){where}",
            f"훅 명령의 경로를 {ENGINE_FWD} 로 맞추기" if where else None)
    if not any(e == "PreToolUse" and "preinstall-check" in c for e, m, c, f in cmds):
        say("[참고]", "PreToolUse 설치 전 알림 훅(onto.py preinstall-check)은 설치되지 않음 (선택 사항)")

    # SKILL copy
    src_sk = os.path.join(ENGINE, "skill", "ontology", "SKILL.md")
    dst_sk = os.path.join(home(), ".claude", "skills", "ontology", "SKILL.md")
    try:
        same = open(src_sk, "rb").read() == open(dst_sk, "rb").read()
    except OSError:
        same = None
    if same:
        say(ok, "ontology 스킬 사본이 최신")
    else:
        say(warn, "ontology 스킬 사본이 " + ("없음" if same is None else "저장소 버전과 다름"),
            f"다음 세션 시작 때 자동으로 복사됩니다. 지금 하려면: cp \"{src_sk.replace(os.sep, '/')}\" "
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
        problems.append(f"7일 넘은 세션 상태 파일 {len(old)}개")
    if wts:
        problems.append(f"남은 임시 worktree {len(wts)}개")
    if stale_lock:
        problems.append("1시간 넘은 동기화 잠금(lock)")
    if git and is_repo and last_sync and now - last_sync > 3 * 86400:
        problems.append(f"마지막 동기화 {int((now - last_sync) // 86400)}일 전")
    if os.path.exists(os.path.join(sd, "sync_error")):
        problems.append("동기화 오류 기록 있음: " + _clip(open(os.path.join(sd, "sync_error"), encoding="utf-8",
                                                          errors="replace").read(), 100))
    if problems:
        say(warn, f"상태 폴더 {sd.replace(os.sep, '/')}: " + "; ".join(problems),
            "세션 시작 동기화(30분 간격)가 오래된 파일을 정리합니다. 계속 남으면 동기화가 돌지 않는 것이니 "
            "SessionStart 훅과 git 상태를 확인하세요."
            + (f"\n잠금 해제(승인 후): rm -rf \"{lock.replace(os.sep, '/')}\"" if stale_lock else "")
            + (f"\n오래된 세션 파일 삭제(승인 후): find \"{sd.replace(os.sep, '/')}\" -maxdepth 1 \\( -name 'hinted-*' "
               "-o -name 'snap-*' -o -name 'used-*' -o -name 'notified-*' -o -name 'announced-*' -o -name "
               "'preinstall-*' \\) -mtime +7 -delete" if old else "")
            + (f"\n임시 worktree 정리(승인 후): git -C \"{ROOT_FWD}\" worktree prune" if wts else ""))
    else:
        say(ok, "상태 폴더 정상")
    mode = choice_mode()
    say(ok, f"선택 모드: {'매번 묻기(ask)' if mode == 'ask' else '자동(auto)'} "
            f"({os.path.join(sd, 'prefs.json').replace(os.sep, '/')}; 바꾸기: onto.py mode ask|auto)")
    print(f"요약: 수정 제안 {issues}건" + (" (모두 사용자 승인 후에만 적용)" if issues else " - 문제 없음"))
    return 0
