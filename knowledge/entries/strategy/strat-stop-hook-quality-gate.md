---
id: strat-stop-hook-quality-gate
type: strategy
title: "Stop-hook quality gate: run the tests before Claude may finish (exit 2 on failure)"
summary: "Stop hook runs tests before Claude may finish; exit 2 on failure (exit 1 won't block); guard with stop_hook_active. Layered gates: pending."
keywords: [stop hook, quality gate, enforce tests, done condition, prevent infinite loop, exit code, lint, tests before finish, exit 2, block finish, stop_hook_active, claude says done, finishes too early, tests still failing, fake done]
tags:
  activity: [testing, automation]
  object: [codebase]
  technique: [hooks, verification]
status: active
alternatives: [strat-tdd-failing-tests-first]
superseded_by: none
source_url: https://dev.to/lukaszfryc/claude-code-hooks-complete-guide-with-20-ready-to-use-examples-2026-dcg
signals: {evidence: high, official: no}
pending_proposal: [prop-2026-12-11-out-of-the-loop-workflow]
last_verified: 2026-12-11
---
## What
```bash
INPUT=$(cat)
[ "$(echo "$INPUT" | jq -r '.stop_hook_active')" = "true" ] && exit 0   # anti-loop: let 2nd stop through
git diff --quiet && git diff --cached --quiet && exit 0                  # nothing changed -> skip
out=$(npm test --silent 2>&1) || { echo "$out" | tail -30 >&2; exit 2; } # fail -> Claude keeps working
```
- Register under `hooks.Stop` (no matcher).
- Knowledge, not yet the default here (-> pending proposal proposals/2026-12-11-out-of-the-loop-workflow.md):
  Anthropic's three layers (Lydia Hallie, Nov 2026): every edit -> lint (`PostToolUse`, matcher `Edit|Write`; exit 2
  just shows the errors, the edit stays); every task marked complete -> that area's tests (`TaskCompleted`, exit 2 keeps
  the task open); end of the turn -> the whole suite (`Stop`). Prompting "always run tests" is not a guarantee.
- Exit code matters: test tools exit 1 on failure, and exit 1 is non-blocking - the task "just gets marked as
  completed anyway". Always map failure to exit 2 as above.
- JS/TS implementation of those layers 1-2 (Maddy Zhang, Dec 2026): PostToolUse `Edit|Write` ->
  `f=$(jq -r '.tool_input.file_path // .tool_response.filePath'); case "$f" in *.js|*.jsx|*.ts|*.tsx|*.mjs|*.cjs)
  cd "$CLAUDE_PROJECT_DIR" && ./node_modules/.bin/eslint "$f" 1>&2 || exit 2;; esac` (timeout 60);
  TaskCompleted -> collect changed + untracked JS/TS files (`git diff --name-only HEAD; git ls-files --others
  --exclude-standard`) and run `vitest related --run --passWithNoTests` on them only, `|| exit 2` (timeout 180).
  Swap ESLint for tool-oxlint to keep the per-edit hook fast. A `tsc --noEmit` Stop hook is the simplest TS gate.
- Stop-hook variants: typecheck+lint, a cross-model reviewer (strat-cross-model-review-codex), or a "did you update
  docs/tests?" checklist prompt hook.
- Gate on diff size / changed paths so trivial turns stay fast.
Token-cheap variant (Parker Prompts): "Add a Stop hook ... that runs npm run build whenever you try to finish. If the
build passes, say nothing; if it fails, send back only the error lines" - then delete the "check your work" line
from CLAUDE.md. Docs: if something must happen every time, make it a hook, a deny rule or a managed setting.

## When to use / not
- Use: repos with a fast, reliable test suite; unattended or parallel sessions.
- Not: slow suites (minutes) on every turn - run a targeted subset; flaky tests (endless fix loops).

## Pros / Cons
- Pros: "done" means green; removes the "should work now" failure mode.
- Cons: forgetting `stop_hook_active` causes infinite loops; can push Claude to hack tests - commit tests first.
- Gotcha: `cmd | tail >&2 || exit 2` never exits 2 (the pipe returns tail's status) - capture output first or `set -o pipefail`.

## vs alternatives
- strat-ralph-loop-external-checks: loop across fresh sessions instead of within one.

## Sources
- https://dev.to/lukaszfryc/claude-code-hooks-complete-guide-with-20-ready-to-use-examples-2026-dcg
- https://code.claude.com/docs/en/hooks
- https://www.youtube.com/watch?v=vlfCjWuv4es (Lydia Hallie, AIE 2026-11-12; hooks slide [12:20]-[13:19])
- https://zackproser.com/blog/codex-reviews-claudes-diffs
- https://www.youtube.com/watch?v=jz9mcLTkeUc (Parker Prompts, 2026-11-17; [07:32]-[09:00])
- https://www.youtube.com/watch?v=O7DN7V65F4k (Maddy Zhang 2026-12-06; settings.json on screen [06:39]-[07:01])
- https://www.youtube.com/watch?v=WH-CuZEQa_A (ByteGrad 2026-11-22; tsc Stop hook demo [18:23]-[19:46])
