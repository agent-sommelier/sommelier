# "Every Way to Use Claude, Final Edition: One Map Covers It All (latest)" (Korean video) — Honjaps (2026-11-20, 10:58, 789,190 views) — https://www.youtube.com/watch?v=FXmf7Du3564
Trust: influencer / practitioner (Korean creator, says he has paid >10M KRW on Max; sells products in the
description). Signal quality 3/5: broad, beginner-to-intermediate overview of claude.ai + Cowork + Claude Code as of
Nov 2026; the author says every new feature's date and plan was checked against official Anthropic videos and docs, and
he separates free/paid/region. But: all product UIs are labelled "re-enactment screen" (reconstructed mockups, not real
screenshots), dates are his claims, and depth per feature is one sentence. Most value = (1) a clean user-facing map of
Claude surfaces ordered by delegation level, useful as a taxonomy; (2) several claude.ai/Cowork features the
ontology does not cover at all (it is Claude-Code-centric). Each date below needs verification before entry.

Reading notes: transcript is Whisper (ko). Scene detection caught the full map only at 00:45 (f_00002, 1280px); I
grabbed a 1080p frame at 45.0 s and six 2x crops to transcribe it exactly:
`fullmap.png` and `t1.png`..`t6.png` (local scratch, not kept).
A hi-res map is offered free at prinsketch.shop/claude-map (creator's shop; not fetched). Whisper fixes: "hanchang-euro" =
"han chang-euro" (in one window); "remembered by 4 units" = "remembered from the conversation" (likely); "gyeok-kkaji" = "to the end" (likely); "sonhaedo 5.5" =
"Sonnet 5.5"; "Entropic" = Anthropic.

## A. The map, transcribed exactly (frame 00:45, fullmap.png)
Center: "All Claude usage / Claude, final edition / Ask → Make → Delegate → Put to work / (Bigger jobs go to outer zones! ·
as of Nov 2026)" = All Claude usage, final edition. Ask -> Make -> Delegate -> Put to work (the bigger the job, the
further out the zone; as of Nov 2026). Arrows run clockwise from the center out to zones 1-7.

1. Start with one chat window
   - "Chat = Cowork, in one window (9/16) — Claude picks the mode!" (Chat and Cowork merged into one window on 9/16; Claude
     picks the mode)
   - ☑ State the output shape first:
   - ☑ /slides · /docs · /designs
   - ☑ Memory: edit/delete in Settings
   - ☑ Sensitive topics remembered only if you turn it on
   - ☑ Project = one conversation (beta); icon caption "folder → conversation"
   - Brain icon caption: "Memory organized by 「topic」!"
   - ex. shop inquiries: ask → table → delegate daily → even files (example: ask -> table -> delegate daily -> edit files)
2. Make
   - Icons: Docs, Slides, Design — "free plan too from 10/8!";
     Sheets, Whiteboard, Data — "11/10 · paid"
   - Side icon: co-edit (shared)
   - ☑ Comment on a part -> Claude fixes only that part
   - ☑ Side business: product-page drafts · sales sheet · to-do board
3. Into the apps you already use
   - Icons: Adobe and Box too, track changes, Chrome side panel;
     note "payments and passwords by your own hand!"
   - ☑ Google Docs/Sheets/Slides (Oct, paid)
   - ☑ Word = I approve each change
   - ☑ Adobe and Box inside Claude (11/10)
   - ☑ Chrome: read, click, type (Aug, paid)
4. Delegate (Cowork)
   - Icons: only decisions come to your phone as questions, scheduled tasks,
     OK with the computer off
   - ☑ Also on web and phone (July)
   - ☑ Scheduled tasks run even while the computer is off
   - ☑ Rolling out from Max
   - ☑ Weekly-repeating work · work you only need to check is done
   - ☑ My case: month-end bookkeeping · morning inquiry triage
   - ☑ Login, transfer, submit buttons: me
5. Put it to work on my computer = Claude Code (desktop app, OK without terminal knowledge)
   - Icons: desktop app, auto mode, limit → continue, in-app browser
     (in-app browser)
   - ☑ Auto mode + classifier (8/14)
   - ☑ Web/docs = Cowork / my files/site = Code
   - ☑ Before deploying, have Claude try to break in!
6. Several Claudes as a team
   - Icons: session-to-session messages, clone (fork), from outside: by phone
   - ☑ Finder Claude → organizer Claude → I review
   - ☑ Start with just two! (limits drain proportionally)
   - ☑ Session messaging = Mac/Linux first (Aug)
7. Coming soon (US / Team first)
   - Duet: proactive, 10/21
   - Personal finance: read-only, 11/5
   - Meeting: joins meetings, 11/12, Team
   - From Claude you command → Claude that takes initiative
   - Already covered — videos in description: Models? MCP? Settings? Coding on phone? Just starting?
     (models, MCP, settings, phone coding, getting started)
Center-bottom boxes:
   - Why Claude? ☑ one window end to end ☑ stops before
     risky actions ☑ long material at once (1M tokens)
   - Not yet... - US/Mac first - the more you delegate, the faster
     limits drain - lots of beta
   - One-line summary: 1 start in one chat window 2 delegate as the work grows 3 run several Claudes as a team 4 only
     payments/passwords by your own hand
   - A desk that stays on 24h? → Mac mini video

Model ladder slide [08:51, f_00014] ("Source: official Claude videos · Anthropic model announcements"): Fable 5.2 (Nov 9 · hardest
work) ↑ go up when stuck / Opus 5.5 (Sep · start most work here) — faster than Opus 5, 25% more limit, Pro·Max·Team /
↓ go down to save money / Sonnet 5.5 · Haiku 5.5 (clear, high-volume work).

## Items
- [NEW] feature — Chat and Cowork merged into one window; Claude picks the mode
  What: Since 9/16 (claimed) claude.ai no longer asks you to choose plain chat vs Cowork; a short question or "make a
  deck from last week's numbers" go in the same box and Claude scales up. Rolling out from Pro/Max. Usage tip: just
  write the task, but state the output shape up front with `/slides`, `/docs`, `/design(s)` prefixes (he says this came
  from an official video).
  Evidence: [00:45-01:20] map zone 1. Confidence: med (date/slash names unverified; map says "/designs", speech says
  "slash design").
  Proposed entry: id=feat-claude-app-cowork-unified, tags a:meta a:writing a:presentation
  o:claude-code (alias claude-app; see Taxonomy idea 5) t:artifact t:prompting, keywords_ko [cowork, chat, one-window, claude-app, slash-slides,
  output-shape], summary "claude.ai chat and Cowork share one window (Sep 2026); Claude sizes the job; prefix /slides,
  /docs or /design to fix the output shape."

- [NEW] feature — claude.ai create surfaces: Claude Docs, Slides, Design (GA incl. Free 10/8), Sheets, Whiteboard
  (beta, paid, 11/10), Claude Data dashboards (GA 11/10); comment-to-edit; link sharing with view/comment/edit roles
  What: Make documents, decks, design drafts in chat; leave a comment on a region and Claude revises only that part;
  Sheets builds tabs, formulas, dropdown lists; Whiteboard turns a spoken plan into a board with dates/owners; share by
  link with per-person roles (view, comment, edit) [03:00 f_00005]. This session's own tooling corroborates parts
  (Claude Docs connector; artifacts guide with slides/design/spreadsheet/whiteboard intents).
  Conflict to check: ontology feat-artifacts says "Standalone claude.ai/design closes by 2026-12-14; design-system sync
  moves to /design-sync" - may mean Design moved into the unified surface; verify.
  Evidence: [02:12-03:06] map zone 2, f_00004, f_00005. Confidence: med.
  Proposed entry: id=feat-claude-app-create-surfaces, tags a:writing a:presentation a:design a:data-analysis
  a:planning o:claude-code o:slides o:spreadsheet o:diagram t:artifact, keywords_ko [claude-docs, claude-slides,
  claude-design, claude-sheets, whiteboard, claude-data, dashboard, comment-to-edit, share-permissions], summary "claude.ai makes docs,
  slides, designs (free since Oct 2026) and sheets/whiteboards (paid beta, Nov); comment a region to revise it; share
  with view/comment/edit roles."
  Note: UPDATE feat-artifacts with a pointer to this entry (artifacts = Claude Code's publish path into the same pages).

- [NEW] feature — Claude inside existing apps: Google Docs/Sheets/Slides (Oct, paid beta), Word with tracked changes you
  approve one by one, Adobe and Box opened inside the Claude window (11/10, all plans rolling), Claude in Chrome side
  panel (Aug, paid; hand off from tab to desktop/phone)
  What: Usage rule: if the file already exists, don't recreate it in Claude; call Claude inside that file/app.
  Chrome: reads, clicks, types on logged-in pages; good for price comparisons and filling long forms up to submit;
  never hand it payments/passwords.
  Evidence: [03:21-04:24] map zone 3, f_00006-f_00007. Confidence: med (Chrome part KNOWN feat-browser-chrome).
  Proposed entry: id=feat-claude-in-office-apps, tags a:document-processing a:writing a:data-analysis o:docx
  o:spreadsheet o:slides o:browser t:mcp, keywords_ko [google-docs, google-sheets, word, track-changes, adobe, box, inside-the-app,
  existing-files], summary "Call Claude inside the file you already use: Google Docs/Sheets/Slides, Word (tracked changes),
  Adobe/Box apps embedded in Claude (Nov 2026)."
  Also [KNOWN feat-browser-chrome]: add "tab -> desktop/phone handoff" only if verified.

- [NEW] feature — claude.ai memory management by topic; sensitive topics opt-in
  What: Since Aug (claimed), memories Claude keeps from chats appear in Settings > Memory grouped by topic; edit
  wrong ones, delete unneeded; health/beliefs etc. not remembered unless you turn it on. Tip: when your job changes,
  edit this list first so you don't re-explain context. Projects becoming "one conversation" that runs sub-tasks in
  parallel and reports (beta, part of Pro/Max).
  Evidence: [01:39-02:08] zone 1. Confidence: med.
  Proposed entry: id=feat-claude-app-memory-projects, tags a:meta o:claude-code t:memory, keywords_ko [memory-settings,
  memory-management, memory-by-topic, sensitive-topics, project-conversation], summary "claude.ai memory lists what Claude remembers by topic in
  Settings for edit/delete; sensitive topics opt-in; Projects now one conversation running sub-tasks (beta)."
  (feat-memory-claude-md covers Claude Code only -> separate entry or a "claude.ai side" section.)

- [NEW] feature — Cowork on web/phone (July) + scheduled tasks that run with the computer off; only decisions pushed to
  phone (from Max, rolling)
  What: Selection rule: delegate tasks repeated weekly in the same order, or tasks you only check for completion
  (Monday sales roll-up, daily email triage, month-end bookkeeping + tax-schedule check, daily site check + inquiry
  triage). Keep login, money transfer and filing-submit buttons for yourself; Claude stops and asks there.
  Relation: feat-scheduled-tasks-cloud covers Claude Code /schedule; this is the Cowork/app equivalent.
  Evidence: [04:27-05:22] zone 4, f_00008-f_00009. Confidence: med.
  Proposed entry: id=feat-cowork-scheduled-tasks, tags a:automation a:data-analysis o:claude-code o:mobile-app
  t:scheduling t:cloud-session, keywords_ko [cowork, scheduled-tasks, delegate, weekly-repeat, phone-approval, computer-off, bookkeeping],
  summary "Cowork runs scheduled tasks in the cloud with your PC off and pushes only decisions to your phone; delegate
  weekly-repeating or check-only work; keep login/transfer/submit manual."

- [NEW] strategy — Choose surface by where the work ends: Cowork vs Claude Code
  What: "Web/docs = Cowork / my files/site = Code": work that finishes in web pages and documents -> Cowork; work that must
  touch files on your computer or site code -> Claude Code (desktop app; no terminal knowledge needed). Escalation
  ladder: ask (chat) -> make (docs/sheets) -> in-app -> delegate (scheduled) -> local computer (Code) -> team of Claudes.
  Evidence: [05:25-05:45], map center. Confidence: high (as a heuristic).
  Proposed entry: id=strat-claude-surface-by-delegation-level, tags a:meta o:claude-code t:cloud-session t:scheduling,
  keywords_ko [which-claude, cowork-vs-claude-code, usage-map, delegate, put-to-work, stages], summary "Pick the Claude surface by
  job size and where it ends: chat -> create -> in-app -> Cowork schedule -> Claude Code on your files -> multi-session
  team."

- [KNOWN feat-permission-modes] feature — Auto mode default on new sessions (8/14, Pro/Max/Team), separate classifier
  checks each action; Claude never self-approves; risky deletes still blocked/asked. Matches ontology (Aug 14 2026).
  Evidence: [05:46-06:03]. Confidence: high.

- [NEW] feature — Usage-limit card "Continue automatically" (auto-resume when the limit resets)
  What: When you hit the usage limit, the limit card has a checkbox "Continue automatically when the limit resets"; the task resumes
  after reset - good for queuing big jobs before bed. (Shown on a reconstructed claude.ai screen; ontology only
  records this for dynamic workflows v2.1.271+.)
  Evidence: [06:03-06:10] f_00010 (mockup). Confidence: low-med.
  Proposed entry: a line in feat-cowork-scheduled-tasks (or small feat-usage-limit-auto-resume after verification);
  keywords_ko [usage-limit, limit-exceeded, continue, auto-resume].

- [KNOWN feat-browser-chrome] feature — Desktop app in-app browser (July): Claude opens your site, clicks, finds breakage,
  re-verifies after fixing. Already covered (Browser pane).
  Evidence: [06:12-06:22]. Confidence: high.

- [NEW] strategy — Pre-deploy self-pentest: "Before deploying, have Claude try to break in!"
  What: Before publishing a site, ask Claude to try to read other users' data (attack your own app); "checking matters
  as much as building". Overlaps /security-review and feat-code-review, but the user-facing rule is worth a line.
  Evidence: [06:27-06:34] zone 5. Confidence: med.
  Proposed entry: UPDATE strat-verification-feedback-loop-browser or feat-code-review: add "pre-deploy: ask Claude to
  attempt data access as another user (/security-review)".

- [KNOWN feat-agent-view-and-teams] feature — Cross-session messaging (Aug), fork, phone -> home PC
  What: Separate sessions message each other directly (research Claude hands findings to organizer Claude, human only
  reviews); fork = a copy that knows the whole conversation; phone messenger drives the home PC's Claude (=
  feat-remote-control channels). New detail: session messaging Mac/Linux first; advice "start with two sessions - each
  extra Claude drains limits as fast".
  Evidence: [06:36-07:21] zone 6. Confidence: med.
  Proposed entry: UPDATE feat-agent-view-and-teams: add "beginner rule: start with 2 (finder -> organizer); Mac/Linux
  first (claim)".

- [NEW] feature (watch) — Claude Duet (10/21, US Pro/Max waitlist research preview): proactive app that picks what you
  should look at, keeps working after you put the phone down, asks before acting on your behalf.
  Evidence: [07:38-07:52] zone 7. Confidence: low-med.
  Proposed entry: id=feat-claude-duet (status watch), tags a:automation a:planning o:mobile-app t:scheduling,
  keywords_ko [duet, claude-duet, takes-initiative, assistant, proactive], summary "Proactive Claude app (Oct 2026 US research
  preview, waitlist): surfaces what needs attention, keeps working, asks before acting."

- [NEW] feature (watch) — Personal finance (US beta 11/5): connect bank/card accounts, Claude explains spending and
  balances, read-only (can't move money). Not in Korea.
  Evidence: [07:53-08:03]. Confidence: low-med.
  Proposed entry: id=feat-claude-personal-finance (watch), keywords_ko [personal-finance, household-ledger, spending-analysis, account-linking].

- [NEW] feature (watch) — Claude Meeting (11/12, Team/Enterprise beta, Google Meet first): joins video calls as a
  participant, builds docs and whiteboards during the meeting, leaves notes.
  Evidence: [08:07-08:14] f_00013. Confidence: low-med.
  Proposed entry: id=feat-claude-meeting (watch), keywords_ko [claude-meeting, join-meeting, meeting-notes, google-meet].

- [KNOWN model-claude-opus-5-5 / model-claude-fable-5-2 / sonnet / haiku] model — Ladder: start at Opus 5.5 (Sep),
  escalate to Fable 5.2 (11/9) when stuck, drop to Sonnet 5.5 / Haiku 5.5 for clear, high-volume work; all 1M context.
  Possible UPDATE model-claude-opus-5-5: "on Pro/Max/Team you get ~25% more usage within the same limits vs Opus 5"
  (claim attributed to official announcement; not in the entry). Verify.
  Evidence: [08:21-08:50] f_00014, [09:32-09:36]. Confidence: med.

- [NEW, low] feature — Claude Code asks before sending your account email outside (since Nov)
  What: One sentence: "Since November, Claude Code also asks first before sending my account email outside." Unclear which
  mechanism (auto-mode classifier rule? privacy prompt?). Verify in changelog before any entry.
  Evidence: [09:24]. Confidence: low.

- [KNOWN strat-human-gate-irreversible-actions] strategy — Payments, passwords, bank login, transfers and filing-submit
  are always done by the human; Claude stops before them. Consistent with the entry; the video's one-line slogan
  "only payments/passwords by my own hand" (Korean phrase) is a good Korean keyword to add.
  Evidence: [04:22], [05:06-05:12], [10:16]. Confidence: high.

- [NEW, low] strategy — Always-on "agent PC" (Mac mini) for local Claude sessions
  What: Local Claude Code sessions stop when the laptop closes; he keeps a 24h Mac mini as the agents' desk. Ontology
  alternative: cloud sessions / scheduled tasks (feat-cloud-sessions-projects) for work that must survive.
  Evidence: [10:23-10:50]. Confidence: med (opinion).
  Proposed entry: fold into feat-remote-control / feat-cloud-sessions-projects "When not" notes; keywords_ko [agent-pc,
  mac-mini, 24-hours, always-on].

## Taxonomy ideas
The map is a user-facing taxonomy by **delegation level / surface**, orthogonal to the ontology's current facets
(activity = what work, object = what thing, technique = how). Suggestions:
1. Add a 4th facet `surface:` (or `s:`) for where Claude runs: chat, cowork, claude-app-create (docs/slides/design/
   sheets/whiteboard/data), in-app (google-workspace, word, adobe, box, chrome-extension), claude-code-cli,
   claude-code-desktop, cloud-session, mobile, api. Today o:claude-code is overloaded (aliases claude-cli, desktop-app,
   claude-app), so a "which Claude do I open?" query can't be answered by tags.
2. Add an ordinal `autonomy:` level matching the map's zones: L1 ask -> L2 make -> L3 in-app -> L4 delegate/scheduled
   -> L5 act on my computer -> L6 multi-Claude team -> L7 proactive (Duet). Lets onto.py answer "smallest surface that
   can do this" and order results, and gives a clean structure for a Korean beginner guide / README map.
3. Add availability metadata to feature entries: `plans: [free, pro, max, team, ent]`, `region: [us-only, global]`,
   `os: [mac, linux, windows]`, `stage: [ga, beta, research-preview, waitlist]`. The video's biggest practical value is
   "can I (Korea, Windows, Max) use this yet?"; the ontology's `status` (active/watch) can't express that.
4. Add a `risk-gate` / human-only tag for actions Claude must hand back (payment, password, login, transfer, submit,
   outbound email) so strat-human-gate-irreversible-actions can be linked from every feature that touches them.
5. Coverage gap: the ontology has almost no claude.ai / Cowork entries (only one mention of Cowork). Either add an
   activity-agnostic `o:claude-app` object (split from o:claude-code) or explicitly scope the ontology to Claude Code
   and list app features in one umbrella entry.
6. A `start-here` map entry (like this video's center + one-line summary) generated from the autonomy facet would
   serve the ontology-first lookup rule for non-coding tasks.

## Outdated / superseded claims
- "Choose chat vs Cowork first" is outdated since the 9/16 merge (claimed) [00:45-00:52].
- "Projects = folder of chats" is being replaced by "project = one conversation that runs sub-tasks" (beta) [01:58].
- Approve-every-action permission flow replaced by auto mode default (8/14) [05:46] (already in ontology).
- "Team of Claudes inside one work window" (his earlier video) superseded by separate sessions messaging each other
  (Aug) [06:44-06:50].
- Possible conflict with ontology: feat-artifacts says standalone claude.ai/design closes by 2026-12-14; the video says
  Claude Design went GA to Free on 10/8. Verify which surface survives.

## Notable quotes (<=15 words each, at most 2)
- "Work that ends in the web and documents: Cowork" ... "work that must edit site code: Claude Code" [05:40]
- "Payments and passwords alone I do by my own hand." [10:16]
