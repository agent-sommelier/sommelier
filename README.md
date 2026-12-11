# sommelier

A shared, weekly-refreshed knowledge base of ways to work with Claude: skills, plugins, MCP servers, built-in
features, models, external tools and working strategies. It comes with a small engine that ranks entries for the task
at hand, so a Claude Code session can pick a skill, tool or approach without reading the whole collection.

Status: preview. The engine plugin (one-step install) is not published yet. What works today is manual lookup from a
checkout or a downloaded zip.

## Who it is for

- Claude Code users who want a current, checked answer to "which skill, plugin, MCP or approach should I use for this?"
- People who want that answer to respect their own earlier choices, kept on their own machine.

## Three layers

| Layer | Where | Who changes it |
|---|---|---|
| Engine | `plugin/` (stdlib-only Python in `plugin/scripts/`, the `ontology` skill, the `CORE.md` template) | Maintainer only, as versioned releases. Updates need your action. |
| Shared knowledge | `knowledge/` (entries, tag taxonomy, retrieval evals, research notes, generated `INDEX.md`) | The weekly research job and the maintainer. Data only: no code runs from here. |
| Personal | A folder on your machine, never in this repo: your adoptions, rules, decisions, personal entries and evals, usage logs | Only you. |

Other folders: `docs/` (entry schema, the weekly procedure, the OS matrix), `.github/workflows/` (CI).

## Install

- Plugin (coming, Phase 3): `/plugin marketplace add` this repo, then install the engine plugin. Installing it is your
  consent to its hooks; engine updates stay manual.
- Manual (now): clone the repo, or download the zip from GitHub (no account needed), then run a lookup:

  ```
  python plugin/scripts/onto.py find landing page design      # Windows
  python3 plugin/scripts/onto.py find landing page design     # macOS / Linux
  ```

  Python 3.11 or newer, standard library only. The engine finds `knowledge/` next to `plugin/`; set `ONTOLOGY_ROOT`
  to point it elsewhere. `find` writes a small lookup log under `~/.claude/ontology-usage/` on your machine; set
  `ONTOLOGY_NO_LOG=1` to turn that off.

### Without GitHub

Git and a GitHub account are optional. The repo is meant to be public, so the zip download and (later) the weekly
knowledge tarball work without signing in. Back up your personal folder with any folder sync if you want it on
several machines.

## Weekly research

Today the weekly research job still runs against the maintainer's own repository. It will move here: a scheduled
cloud task will push `weekly/<date>` branches, and a GitHub workflow (`merge-weekly.yml`, present but disabled) will
merge only changes under `knowledge/` that pass the engine's checks, using main's own validator. Engine code never
changes through that path. `docs/MAINTENANCE.md` still describes the current procedure and paths of that job.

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
```

Use `python3` instead of `python` on macOS and Linux. CI runs the same commands on Windows, macOS and Linux.

## License

Not decided yet; see `LICENSE-TBD.md`. Until a license is added, no reuse rights are granted.

## 한국어 빠른 시작

Claude와 일하는 방법(스킬, 플러그인, MCP, 기본 기능, 모델, 도구, 작업 전략)을 매주 갱신하는 공통 지식 베이스입니다.
작업에 맞는 항목을 골라 주는 작은 엔진이 함께 들어 있습니다.

1. Python 3.11 이상을 설치합니다 (Windows: `python`, macOS/Linux: `python3`).
2. 이 저장소를 내려받습니다. `git clone` 또는 GitHub의 Code → Download ZIP (계정 없이 가능).
3. 압축을 푼 폴더에서 조회합니다: `python plugin/scripts/onto.py find 랜딩페이지 디자인 landing design`
4. 한 번에 설치되는 플러그인은 준비 중입니다(3단계). 그때까지는 위처럼 직접 조회만 할 수 있습니다.

개인 데이터(내 선택, 규칙, 결정, 사용 기록)는 이 저장소에 들어가지 않고 내 PC에만 남습니다.
