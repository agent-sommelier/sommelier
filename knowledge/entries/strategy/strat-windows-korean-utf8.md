---
id: strat-windows-korean-utf8
type: strategy
title: Windows + Korean text without mojibake (cp949 vs UTF-8)
summary: "Korean Windows: force UTF-8 via PYTHONUTF8=1 or python -X utf8, -Encoding utf8 in PowerShell 5.1, explicit cp949 CSV encodings; avoid chcp."
keywords: [encoding, broken korean, mojibake, garbled text, cp949, windows, powershell, hangul encoding, utf-8, encoding error, powershell encoding, weird characters, unreadable text, csv encoding]
tags:
  activity: [coding, debugging, data-analysis]
  object: [korean, desktop, spreadsheet]
  technique: [cli]
status: active
superseded_by: none
source_url: https://peps.python.org/pep-0686/
signals: {official: yes}
last_verified: 2026-12-11
---
## What
Korean Windows defaults to the ANSI code page cp949 (euc-kr superset); tools that guess differ.
- Python: set `PYTHONUTF8=1` (user env var) or run `python -X utf8`; always pass `encoding="utf-8"` to `open()`.
  PEP 686 makes UTF-8 mode the default from Python 3.15; older versions still use cp949 for `open()` without encoding.
- Reading Korean CSV/Excel exports: try `encoding="utf-8-sig"` (BOM), else `encoding="cp949"`; write CSV for Excel as
  `utf-8-sig` so Excel shows Hangul. Never "fix" by re-saving in Notepad.
- PowerShell 5.1: `Set-Content`/`Add-Content` default to ANSI (cp949) -> pass `-Encoding utf8` (adds BOM);
  `Out-File`/`>` write UTF-16LE in stock 5.1 -> pass `-Encoding utf8`. To read UTF-8 output from native exes set
  `[Console]::OutputEncoding = [Text.Encoding]::UTF8` for the session. PowerShell 7 defaults to UTF-8 without BOM.
- Git Bash/Claude Code Bash tool: UTF-8 by default; prefer it for text pipelines. `chcp 65001` changes the console
  only and breaks some legacy tools - avoid as a global fix.
- Git: `git config --global core.quotepath false` shows Hangul file names instead of octal escapes.

## When to use / not
- Use: any Korean text through scripts, CSVs, logs or console output on Windows; first thing to check on garbled
  characters (mojibake).
- Not: macOS/Linux (UTF-8 already).

## Notes
- Windows "Beta: Use Unicode UTF-8 for worldwide language support" (system locale) fixes most cases globally but can
  break old cp949-only apps (some banking/government software) - a user decision.
- Detect an unknown file's encoding with `python -c "import sys;print(open(sys.argv[1],'rb').read()[:4])"` (BOM) or
  the `charset-normalizer` package.

## Sources
- https://peps.python.org/pep-0686/ ; https://docs.python.org/3/library/os.html#utf8-mode
- https://learn.microsoft.com/powershell/module/microsoft.powershell.core/about/about_character_encoding
