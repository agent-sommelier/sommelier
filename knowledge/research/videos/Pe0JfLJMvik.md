# Claude Code 사용법 3강 : CLAUDE.md와 스킬(Skill) 완벽 정리! (비개발자용) — 카일스쿨 (2026-11-18, 30:02, 28,610 views) — https://www.youtube.com/watch?v=Pe0JfLJMvik
Trust: practitioner/educator (Korean course for non-developers; slides + follow-along page https://learn.kyleschool.kr/claude-code/03-claude-md-skills/,
example skills https://github.com/zzsza/kyleschool-skills); signal quality 2/5 for this ontology — accurate beginner explanation of when CLAUDE.md and
skills load, but almost everything is already covered by feat-memory-claude-md, feat-skills, strat-lean-claude-md-agents-import and
feat-doctor-prompt-audit. Value: Korean teaching vocabulary, a /doctor screenshot with extra check items, and a starter rule list for non-developers.

## Items (only what goes beyond the ontology, plus KNOWN for completeness)
- [UPDATE feat-doctor-prompt-audit] feature — `/doctor` checkup steps and report shown (Claude Desktop, Korean UI, Opus 5.5)
  What: plan list on screen: install state + settings files; collect usage of skills, MCP servers, plugins; review CLAUDE.md duplication and
  shrink targets; **check hook speed, permission settings and denial records**; write report then ask whether to apply; apply approved changes.
  Sub-step "npm leftover installs, agents, skill frontmatter check". Report example: install/permissions OK; an installed skill last used 90 days
  ago keeps ~500 tokens resident -> suggest turning it off; fixes would save ~750 tokens.  Evidence: [21:39]-[22:25], frame f_00033 (slide sheet_004)
  Confidence: high (on screen). Add to entry: hook-latency / permission / denial-log checks and the "read-only first, report, then apply
  approved changes" flow; Korean keywords 닥터, 설정점검, 스킬정리.
- [UPDATE strat-lean-claude-md-agents-import] strategy — non-developer starter rules: which of the six to keep
  What: the video's "six rules worth adding" (f_00039 slide) and the ontology view:
  1. "Explain what you just ran simply and why; unpack jargon" — useful for non-developers, but the official Explanatory/Learning output style
     (feat-output-styles-statusline) does this without a CLAUDE.md line.
  2. Protect originals: never modify source files; save to output/ as YYYYMMDD_content.ext — good (non-inferable, cheap). Hard guarantee needs
     a hook/permission deny, not prose.
  3. Folder routing: raw/ = received source data, docs/ = meeting notes, templates/ = report formats — good (same as the "routing map" shape).
  4. "Changes touching >= 3 files or > 10 minutes: show a plan and get approval first" — good concrete threshold; alternative is plan mode.
  5. Company glossary: e.g. MAU defined with "active = ride request"; "reports to the division head fit on 1 page" — good (facts the code can't show).
  6. "Always summarise our conversation into history.md" — questionable: transcripts are already saved (/resume, session JSONL) and auto
     memory exists; a write every turn adds tool calls and tokens. Prefer auto memory or an on-demand handoff (strat-handoff-doc-fresh-session).
  Evidence: [23:46]-[25:59]  Confidence: high (slide text)
  Proposed: add a short "Non-developer starter set (Kyle School, 2026-11)" bullet listing 2-5 as good examples and 6 as an anti-pattern.
- [UPDATE feat-memory-claude-md] feature — Korean teaching vocabulary + correction of the "verify in a NEW conversation" loop
  What: metaphor "CLAUDE.md = 업무 수칙 (read at every clock-in), skill = 업무 매뉴얼 (opened when doing that task), prompt = 말";
  global = 전역 = `~/.claude/CLAUDE.md` (whole computer), project = folder CLAUDE.md; both load, global first. Loop slide (f_00015): say the
  same thing twice -> "CLAUDE.md에 추가해줘" -> Claude edits file -> verify in a new conversation -> repeat on new issues. Correct per docs
  (changes load on /clear, /compact or restart).  Evidence: [05:04]-[13:27]  Confidence: high
  Proposed: add keywords_ko [업무수칙, 전역클로드md, 글로벌클로드md, 프로젝트클로드md, 클로드md추가해줘].
- [UPDATE feat-skills] feature — Korean vocabulary + "make a skill after 2-3 repeats" threshold
  What: "skill list (name + description = 프론트매터) always read; body read when Claude judges it needed"; explicit `/skill-name` vs auto;
  global `~/.claude/skills/`, project `.claude/skills/`; one folder = one skill (SKILL.md + scripts/templates). Rule: one-off request -> no skill;
  make one only when a task repeats 2-3+ times; downloaded skills must be adapted to your style or deleted ("깎는다"). Create by doing the task once
  with Claude, then "지금까지 한 작업을 스킬로 만들어줘" (+ "애매한 것은 다시 질문해줘").  Evidence: [13:33]-[21:38], [25:59]-[27:46]  Confidence: high
  Proposed: add keywords_ko [업무매뉴얼, 프론트매터, 스킬로만들어줘, 스킬깎기, 글로벌스킬, 프로젝트스킬].
- [KNOWN skill-find-skills] skill — finding skills: Google "<need> skill github" or the find skill. Slide writes `/find-skill`; the actual skill is
  `find-skills` (Vercel skills CLI).  Evidence: [20:00]-[20:17]
- [KNOWN feat-memory-claude-md / strat-lean-claude-md-agents-import] — CLAUDE.md < 200 lines ("Claude Code official docs"), SKILL.md < 500 lines
  ("agentskills.io spec"), merge contradicting rules, Codex uses AGENTS.md and Claude Code now reads AGENTS.md too.  Evidence: [07:19]-[07:40], [20:47]-[21:38], f_00032
- [KNOWN skill-anthropic-skill-creator] — "turn what we just did into a skill".
- [NEW, low priority] source — 카일스쿨 (Kyle School) Korean Claude Code course for non-developers
  What: numbered lessons (1강 setup, 2강 first project/skills, 3강 CLAUDE.md + skills) with follow-along pages and a public skills repo
  (zzsza/kyleschool-skills: memory-place, cloudflare-deploy; trip-plan example).  Evidence: description, f_00026/f_00030
  Proposed entry: id=src-youtube-kyleschool, tags a:learning a:meta o:claude-code t:skill, keywords_ko [카일스쿨, 클로드코드강의, 비개발자,
  클로드코드입문, 한국어강의], summary "Korean non-developer Claude Code course with slides, follow-along pages and example skills; good for onboarding,
  little new technique." Only worth adding if the ontology keeps beginner sources for Korean users.

## Outdated / superseded claims (advice Anthropic now calls unnecessary or worse)
- His own project CLAUDE.md (f_00016, [09:21]-[10:25]) opens with an "절대 규칙" (absolute rules) section and lists the tech stack ("Next.js, Node 22,
  Google LLM SDK"). Anthropic (Nov 2026, Opus 5.5): emphatic/ALL-CAPS-style must-rules and stack/"where to look" facts are unnecessary and can
  cause more tool calls and worse results; keep only exact commands and facts code can't show (strat-lean-claude-md-agents-import,
  feat-doctor-prompt-audit). Run `/doctor prompt-audit` on such files.
- Code-style lines in CLAUDE.md ("specific names", "files under 500 lines", "catch specific exceptions and rethrow with context") — style a
  linter/formatter or hook can enforce belongs there, not in an always-loaded advisory file.
- "If CLAUDE.md gets long Claude won't always follow it, so remind it" [21:00]-[21:06] — the fix is to shorten and move must-follow rules into
  hooks/permission rules, not reminders.
- Rule 6 "always save the conversation to history.md" — redundant with saved transcripts/auto memory and costs tokens every turn (see above).
- The greeting demo (first reply "출근 완료했습니다, now HH:MM", time via `date`) forces a tool call in every new session; fine as a teaching toy,
  not as a real rule.
- Not outdated but incomplete: says to put shared rules in AGENTS.md for multi-agent use; the current recommendation is AGENTS.md as the source and
  `CLAUDE.md` = `@AGENTS.md` import (+ Claude-only lines).

## Notable quotes (<=15 words each, at most 2)
- "클로드.md는 200줄 아래를 권장을 하는 편이고요" [21:08]
- "두 번 이상 반복되는 일이 있다 / 그럴 때는 스킬로 만들어줘" [29:20]-[29:22]
