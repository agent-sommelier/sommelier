---
id: strat-rewind-instead-of-correcting
type: strategy
title: Rewind or restart a failed attempt instead of arguing in the same context
summary: "When Claude goes wrong, /rewind to the last good point or /clear with a better prompt; corrections in a polluted context compound errors."
keywords: [rewind, undo, restart, clear, failed attempt, fork, start over, went wrong, wrong direction, try again, polluted context, keeps failing, my corrections, going in circles]
tags:
  activity: [meta, coding]
  object: [claude-code]
  technique: [context-management, prompting]
status: active
alternatives: []
superseded_by: none
source_url: https://marmelab.com/blog/2026/04/24/claude-code-tips-i-wish-id-had-from-day-one.html
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
- Bad turn? Press Esc twice / `/rewind` to restore code + conversation to a checkpoint, then re-prompt with the
  missing constraint. Don't stack "no, not like that" corrections - the wrong attempt stays in context and biases.
- Two failed corrections -> `/clear` and write a better initial prompt with what you learned. Then push the lesson into the
  skill or CLAUDE.md, not the chat. Claimed evidence (test shown by Nate Herk, source unnamed, Sep 2026, Opus 5):
  +250K tokens of unrelated text barely hurt, but +250K of the model's own earlier attempts at the same problem cut
  solved tasks ~15% - your failed attempts are the worst kind of context.
- Explore alternatives with `/branch` or `claude -c --fork-session` (ykdojo tip 21) instead of overwriting.
- Accept abandonment: per InfoQ (Jan 2026), Boris Cherny abandons 10-20% of the remote sessions he starts from the
  CLI (`&`, often moved with `--teleport`) because of unexpected scenarios - not a measured rate for all sessions.

## When to use / not
- Use: off-track implementations, misunderstood requirements, hallucinated APIs.
- Not: small fixable slips (a one-line correction is cheaper).

## Pros / Cons
- Pros: cleaner context -> better next attempt; cheap; no sunk-cost spiral.
- Cons: rewind doesn't undo external side effects (pushed commits, sent messages, DB writes).

## Sources
- https://marmelab.com/blog/2026/04/24/claude-code-tips-i-wish-id-had-from-day-one.html
- https://github.com/ykdojo/claude-code-tips
- https://www.infoq.com/news/2026/01/claude-code-creator-workflow
- https://www.youtube.com/watch?v=hdFfDdPXRVk (Nate Herk 2026-12-04; own-attempts chart [01:39]-[02:13])
