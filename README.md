# sommelier

A shared, weekly-refreshed knowledge base of ways to work with Claude: skills, plugins, MCP servers, built-in
features, models, external tools and working strategies. It comes with a small engine that ranks entries for the task
at hand, so a Claude Code session can pick a skill, tool or approach without reading the whole collection.

Status: preview, not published. The plugin works from a local checkout (validated with `claude plugin validate`,
installed and removed in a throwaway config). The GitHub repo `agent-sommelier/sommelier` and its first signed
knowledge release do not exist yet, so `claude plugin marketplace add agent-sommelier/sommelier` and the daily
knowledge update fail today; until then install from a downloaded or local copy (below) and expect "no release
signing key" from `update`.

## Who it is for

- Claude Code users who want a current, checked answer to "which skill, plugin, MCP or approach should I use for this?"
- People who want that answer to respect their own earlier choices, kept on their own machine.

## Three layers

| Layer | Where | Who changes it |
|---|---|---|
| Engine | `plugin/`: the Claude Code plugin `sommelier` (stdlib-only Python in `plugin/scripts/`, hooks, the skills `sommelier:recommend` and `sommelier:setup`, the `CORE.md` template) | Maintainer only, as versioned releases. Updates need your action. |
| Shared knowledge | `knowledge/` (entries, tag taxonomy, retrieval evals, research notes, generated `INDEX.md`) | The weekly research job and the maintainer. Data only: no code runs from here. |
| Personal | A folder on your machine (`~/sommelier`; Linux `~/.local/share/sommelier`), never in this repo or the plugin folder: your adoptions, rules, decisions, personal entries and evals, usage logs | Only you. |

Other folders: `docs/` (entry schema, the weekly procedure, the OS matrix, the plugin design and the docs it rests
on, the migration from the manual setup), `tests/` (fresh-user simulation), `.github/workflows/` (CI, releases).

## Install

Needs Claude Code 2.1.323+ and Python 3.9+ (standard library only). The plugin's one required setting is the full
path of your Python, so it works however Claude Code is started (an app's PATH differs from a terminal's). In a
terminal:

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
until it is saved. Then restart Claude Code
and say "온톨로지 설치해줘" (or "set up sommelier"): the `sommelier:setup` skill checks Python, asks where your personal
folder goes, downloads the knowledge, runs a health check and asks five short onboarding questions. Every step that
writes something is shown first and runs only after your yes. Installing the plugin is consent to its three hooks
(session start, prompt hints, read logging; all local). Knowledge updates arrive by themselves at most once a day;
engine updates stay manual (`claude plugin update sommelier@sommelier`).

Remove: say "온톨로지 삭제해줘" (removes what setup created, backs up first, keeps your personal folder), then close
Claude Code and run `claude plugin uninstall sommelier@sommelier` and `claude plugin marketplace remove sommelier`.

### Without GitHub

Git and a GitHub account are optional. Download the zip of this repo (Code → Download ZIP, no account needed), unzip
it, then `claude plugin marketplace add <unzipped folder>` and install as above. Knowledge updates are plain HTTPS
downloads of public release files. Back up your personal folder with any folder sync if you want it on several
machines (or let setup make it a private GitHub repo, if you have an account).

### Manual lookup (no plugin)

```
python plugin/scripts/onto.py find landing page design      # Windows
python3 plugin/scripts/onto.py find landing page design     # macOS / Linux
```

The engine finds `knowledge/` next to `plugin/`; set `ONTOLOGY_ROOT` to point it elsewhere and `ONTOLOGY_NO_LOG=1` to
turn off the small local lookup log.

## Weekly research

A scheduled cloud task researches once a week and pushes only a `weekly/<date>` branch. The GitHub workflow
`merge-weekly.yml` checks that branch with main's own validator (allowlisted `knowledge/` paths only, size caps,
injection tripwires, check, index, eval, leak scan) and fast-forwards main only if everything passes; a held branch is
reported in an issue. Engine code never changes through that path, and every knowledge release still needs the
maintainer's approval. Procedure and routine prompt: `docs/MAINTENANCE.md`.

## Privacy

This repo holds no personal data: no names, e-mail addresses, host names, local paths, session ids, usage logs,
inventories or personal decisions. It was created as a fresh export with no history, and the export fails if its leak
scan finds any such trace. Your personal layer stays on your machine unless you choose to sync it somewhere.

## Development

```
python -P plugin/scripts/onto.py selftest   # network-free: check, eval, hook round trip, export + leak scan
python -P plugin/scripts/onto.py check      # entries, links, taxonomy
python -P plugin/scripts/onto.py index      # rebuild knowledge/INDEX.md (unchanged entries leave it as is)
python -P plugin/scripts/onto.py eval       # retrieval quality gate (main and held-out sets)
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

지식은 CC BY 4.0, 엔진은 MIT 라이선스입니다.

## 한국어 빠른 시작

Claude와 일하는 방법(스킬, 플러그인, MCP, 기본 기능, 모델, 도구, 작업 전략)을 매주 갱신하는 공통 지식 베이스입니다.
새 작업을 시작할 때 알맞은 항목을 찾아 비교해 주고, 내가 고른 것은 내 PC의 개인 폴더에 기억합니다.

아직 공개 전입니다: `agent-sommelier/sommelier` 저장소와 첫 지식 릴리스가 아직 없어서, 아래 명령의 저장소 이름
대신 내려받은 폴더 경로를 넣어야 하고 지식 업데이트는 아직 받을 수 없습니다.

1. Python 3.9 이상을 설치합니다. Windows는 python.org 설치 파일(설치 화면에서 "Add python.exe to PATH" 체크),
   macOS/Linux는 대개 이미 있습니다(`python3 --version`으로 확인).
2. 내 Python의 전체 경로를 확인합니다. 아래 명령이 출력한 한 줄이 플러그인에 넣을 값입니다.
   - Windows (PowerShell 또는 명령 프롬프트): `py -c "import sys;print(sys.executable)"`
     (예: `C:\Users\<이름>\AppData\Local\Programs\Python\Python312\python.exe`; `py`가 없으면 `python -c ...`)
   - macOS / Linux (터미널): `python3 -c "import sys;print(sys.executable)"` (예: `/usr/local/bin/python3`)
   - macOS에서 "개발자 도구를 설치하시겠습니까" 창이 뜨면 python.org 설치 파일로 Python을 설치한 뒤 다시 확인합니다.
3. 플러그인을 설치합니다. 둘 중 하나를 고르세요.
   - 터미널:
     ```
     claude plugin marketplace add agent-sommelier/sommelier
     claude plugin install sommelier@sommelier --config python="<2번에서 나온 경로>"
     ```
     (macOS/Linux는 `--config python="$(command -v python3)"`, Windows PowerShell은
     `--config python="$(py -c 'import sys;print(sys.executable)')"`로 2번을 한 번에 할 수 있습니다.)
   - 데스크톱 앱 또는 Claude Code 화면 안: `/plugin` 입력 → 마켓플레이스 추가에 `agent-sommelier/sommelier`(또는 압축
     푼 폴더 경로) → `sommelier` 설치 → "Python command" 칸에 2번에서 나온 경로를 붙여 넣기.
4. Claude Code를 다시 시작하고 "온톨로지 설치해줘"라고 말합니다. 나머지는 Claude가 하나씩 물어보며 진행합니다.

이렇게 보이면: 세션 시작이나 메시지마다 `Plugin option "python" isn't set` 같은 훅 오류가 나오면 3번에서 Python
경로를 넣지 않은 것입니다. 작업은 막히지 않습니다. "온톨로지 설치해줘"라고 말하면 Claude가 경로를 찾아 저장해 주고(승인
후), 다시 시작하면 사라집니다. `/plugin` → sommelier → Configure에서 직접 넣어도 됩니다.

GitHub 계정이 없어도 됩니다: ZIP으로 내려받아 `claude plugin marketplace add <압축 푼 폴더>`로 설치할 수 있습니다.
개인 데이터(내 선택, 규칙, 결정, 사용 기록)는 이 저장소에 들어가지 않고 내 PC에만 남습니다.

### Claude에게: 설치 절차 (사용자가 "온톨로지 설치해줘" / "sommelier 설치"라고 했을 때)

- 플러그인이 아직 없으면(`/sommelier:setup` 스킬이 안 보이면): 위 2번 명령으로 Python 절대 경로를 확인하고, 3번
  설치 명령을 그 경로와 함께 보여 준 뒤 승인을 받아 실행하거나 사용자가 직접 실행하게 합니다(`python3`/`python`
  같은 이름만 넣지 않습니다: Windows는 Microsoft Store 가짜 실행 파일, macOS 앱은 개발자 도구 바로가기가 잡힐 수
  있음). `claude` 명령이 없으면(데스크톱 앱) 3번의 `/plugin` 방법을 안내합니다. 설치 뒤 재시작이 필요하다고 알립니다.
- 플러그인이 있으면: `sommelier:setup` 스킬을 따릅니다(사전 점검 → 개인 폴더 위치 → 미리보기 → 승인 → 설정 →
  진단 → 온보딩 질문 5개). `~/.claude` 설정 파일은 직접 고치지 않습니다.
