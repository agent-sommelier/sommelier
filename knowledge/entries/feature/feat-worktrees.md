---
id: feat-worktrees
type: feature
title: Git worktrees for parallel isolated sessions
summary: "claude --worktree <name> (or ask Claude / EnterWorktree) gives each session or subagent its own checkout under .claude/worktrees/."
keywords: [worktree, parallel work, isolation, separate branches, concurrent sessions, git worktree, worktrees, isolated checkout, same repo twice, branch per session, two tasks at once, avoid file conflicts, parallel claude sessions]
tags:
  activity: [coding]
  object: [github, codebase, claude-code]
  technique: [worktree, subagent]
status: active
alternatives: []
implements: [strat-parallel-sessions-worktrees]
superseded_by: none
source_url: https://code.claude.com/docs/en/worktrees.md
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- `claude --worktree feature-auth` (`-w`): creates `.claude/worktrees/<name>/` on branch `worktree-<name>`.
  `claude --worktree "#1234"` or a PR/MR URL branches from that PR. Mid-session: ask "work in a worktree" (EnterWorktree tool).
- Subagents: `isolation: worktree` frontmatter, or "use worktrees for your agents". Background sessions get one automatically.
- `.worktreeinclude` (gitignore syntax) copies gitignored files like `.env` into new worktrees.
- `worktree.baseRef`: `"fresh"` (default, from remote default branch) or `"head"` (carry local unpushed work).
- Resume: `claude --worktree <name> --resume <session-id>`.

## When to use / not
- Use: two+ sessions editing the same repo at once; parallel subagents that write files; risky experiments.
- Not: read-only work; agent teams (partition files instead).

## Notes
- Add `.claude/worktrees/` to `.gitignore`. Fresh checkout: install deps in the worktree.
- On exit, clean worktrees are removed; dirty ones prompt. Gitignored files are NOT counted as work - copy them out.
- Isolation blocks edits/commands targeting the main checkout; "Yes, don't ask again" approvals save to main checkout.
- Non-git VCS: WorktreeCreate/WorktreeRemove hooks. Git LFS `--local` installs need `git lfs pull` in the worktree.

## vs alternatives
- feat-agent-view-and-teams: dispatch/manage the parallel sessions. feat-subagents: delegated workers in one session.

## Sources
- https://code.claude.com/docs/en/worktrees.md
