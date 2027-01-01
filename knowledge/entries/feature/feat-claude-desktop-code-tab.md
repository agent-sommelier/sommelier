---
id: feat-claude-desktop-code-tab
type: feature
title: Claude Desktop Code tab (panes, diff comments, side chat, iOS Simulator, saved environments)
summary: "Desktop Code tab: draggable panes (browser, terminal, diff, iOS Simulator), inline diff comments, Cmd+; side chat, saved environments."
keywords: [claude desktop, code tab, desktop app, side chat, diff comments, ios simulator, preview pane, inline diff comment, draggable panes, saved environments, no terminal, view the diff, split panes, claude code gui]
tags:
  activity: [coding, frontend, code-review]
  object: [claude-code, desktop, mobile-app, claude-app]
  technique: [verification, worktree]
status: active
alternatives: []
related: [feat-worktrees, feat-remote-control, feat-settings-what-claude-can-change]
superseded_by: none
source_url: https://code.claude.com/docs/en/desktop.md
signals: {official: yes}
os: [macos, windows]
last_verified: 2027-01-02
---
## What (verified in docs)
- Panes you can drag/resize: chat, diff, browser (live app preview), terminal (`Ctrl+\``), file, plan, tasks,
  subagent, and iOS Simulator (macOS; Claude runs/tests iOS apps there without computer use). Minimize keeps a
  pane small in a corner (Desktop v4.0.0+).
- Diff view: hover a line, click **+**, write a comment; submit all with Cmd/Ctrl+Enter - Claude applies them and
  shows a new diff. Then watch the PR through CI from the app.
- Side chat: Cmd/Ctrl+; (or `/btw`) asks about the session without adding to it (feat-btw-side-chat).
- Environment selector: local, SSH, WSL, cloud, or a saved environment (folders + worktree default); Desktop pre-creates
  up to 8 from your most-used folders. Environment card can edit CLAUDE.md ("Draft for me") and auto memory.
- Parallel sessions with worktree isolation, sessions that message each other, Dispatch from phone, Remote Control.

## Seen in demos, not found in docs (treat as claims)
- Pinning an answer as a chapter for navigation in long chats; a keep-computer-awake header button; an
  "Import N Claude Code CLI sessions" prompt on the start screen (ByteGrad, Desktop late Nov 2026).

## When to use / not
- Use: frontend/mobile work needing a visible preview; reviewing diffs line by line; running ~5 worktree sessions
  on one repo without terminal juggling.
- Not: headless/CI work (`claude -p`). Linux is beta (Ubuntu 22.04+ / Debian 12+, apt; docs desktop-linux).
- Also: tabbed Browser pane for external sites (Cmd/Ctrl+Shift+B, per-site approval); "Talk to Claude" voice calls
  (public beta, Pro/Max/Ultra/Team).

## vs alternatives
- feat-browser-chrome: drives your real Chrome with logins; the Desktop browser pane is the isolated preview.
- CLI + tmux/worktrees: scriptable, lighter; Desktop gives panes, diff comments and simulator.

## Sources
- https://code.claude.com/docs/en/desktop.md (panes, diff comments, side chat, environments)
- https://code.claude.com/docs/en/desktop-linux.md
- https://www.youtube.com/watch?v=WH-CuZEQa_A (ByteGrad 2026-11-22; Desktop tour [00:23]-[02:10])
- https://www.youtube.com/watch?v=O7DN7V65F4k (Maddy Zhang 2026-12-06; worktree sessions, live preview [02:02]-[02:41])
