---
id: strat-custom-review-ui-batched-notes
type: strategy
title: Bespoke review page with pinned, batched notes - Claude applies them only on "go"
summary: "Claude builds a localhost review page to pin notes to exact seconds/items; applies them only on 'go'; blocks Approve while checks fail."
keywords: [review page, review screen, review ui, feedback, timestamps, approve button, batch edits, inline comments, batched notes, pin notes, feedback page, timestamp notes, review video, notes on timeline]
tags:
  activity: [video-production, design, code-review]
  object: [web-ui, browser]
  technique: [verification, browser-automation]
status: active
alternatives: []
related: [strat-verification-feedback-loop-browser, strat-staged-claude-video-edit]
superseded_by: none
source_url: https://www.youtube.com/watch?v=EYzW3slyG24
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Instead of describing fixes in chat one by one, ask Claude to build a task-specific review tool and open it in the
Desktop Browser pane (or any local browser):
- The page shows the work in its natural form (video player + beat timeline, waveform trimmer, sound A/B list,
  design variants, slides) and lets you pin a note to an exact second, beat, element or item.
- Notes queue up; Claude applies them only when you say "go" or press Approve, so one turn handles a batch.
- The page also shows automated check results (e.g. a fresh-subagent frame check), marks notes "stale" when the
  item changed, and disables Approve while checks fail ("Can't approve: 2 failed checks").
- Prompt shape: "open the edit in a player in the browser panel, like a video editor: the whole video with a
  timeline below it, where I can jump to any item and leave a note at an exact second."

## When to use / not
- Use: media and design review (video cuts, storyboards, sound curation, UI screens, slide decks, image batches),
  any loop with many small human judgments.
- Not: one or two fixes (just say them); work a script can verify without a human.

## Pros / Cons
- Pros: precise references ("at 3:04") instead of vague prose; batching saves turns and tokens; gate makes the human
  approval explicit and auditable.
- Cons: building the page costs a turn or two; keep it in the project so later rounds reuse it.

## Variant: static HTML doc review (Dex Horthy, Nov 2026)
For PRDs/design docs the agent publishes static HTML with a tiny comment layer (localStorage, no backend); "copy"
puts structured XML on the clipboard to paste back: `<prd-review page=".." reviewer=".."><comment section="Solution >
.." kind="list-item"><target>..</target><body>..</body></comment></prd-review>`. Teammates send their blocks too.
In Claude apps, artifacts with native comments do this without custom code (feat-artifacts).

## vs alternatives
- strat-verification-feedback-loop-browser: Claude checks its own output in a browser; this adds the human's notes.
- strat-blind-critic-subagent: automated critic; its results can feed the page's check panel.

## Sources
- https://www.youtube.com/watch?v=EYzW3slyG24 (Chase AI, 2026-12-07; cut page [06:33]-[07:59], beat player and
  "say go" [12:24]-[13:38], sound-curation player [15:46]-[16:08])
- https://www.youtube.com/watch?v=OU0iA4Xo3Xw (Factory/Dex Horthy 2026-11-10; HTML PRD review XML [37:53]-[38:21])
