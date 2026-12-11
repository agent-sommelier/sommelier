# Everything new in Claude this month — Claude (official) (2026-11-23, 4:29, 1,340,658 views) — https://www.youtube.com/watch?v=EuOg5f_Egns
Trust: official Anthropic monthly recap. Signal quality 3/5 for this ontology: authoritative product names, plans and
availability, but mostly claude.ai/consumer features; only Fable 5.2, Claude Code desktop sidebar and `/btw` touch
Claude Code. Only 6 scene frames were detected; 24 extra frames grabbed under scratchpad/extra/euo/ (m1-m3.jpg).
Links in description: anthropic.com/claude-fable-and-mythos-5-2, claude.com/resources/articles/claude-duet,
.../claude-meetings, .../sheets-whiteboards-data, .../interactive-connectors-full-tool, code.claude.com/docs/en/desktop,
.../introducing-personal-finance-in-claude.

## Items
- [UPDATE model-claude-fable-5-2] model — Fable 5.2 launch claims
  What: "Best for the most ambitious, open-ended technical work"; faster than Fable 5.1; available on all paid plans,
  "Included on Max and Ultra plans" (slide). Demo claim: given an empty folder and one job, after 8 days it had built a
  working OS that boots on a laptop (slide: "A prototype from one engineer's experiment at Anthropic"). Pairs with the
  Opus/Sonnet/Haiku 5.5 family. Ontology already has release, price, speed; add the 8-day OS anecdote (marketing claim)
  and the "included on Max/Ultra" plan note (ontology says Fable may draw usage credits and is capped on Pro/standard Team).
  Evidence: [00:00-00:25] extra/euo/e008.jpg, e015.jpg, e022.jpg  Confidence: high (names/plans), low (OS claim unverifiable)

- [KNOWN model-claude-opus-5-5 / model-claude-fable-5-2] model — Selection rule repeated
  What: For most coding or knowledge work start with Opus 5.5 ("still our strongest daily driver"); move up to Fable 5.2 for
  the most ambitious problem; down to Sonnet 5.5 or Haiku when scope is smaller.
  Evidence: [04:00-04:17] extra/euo/e252.jpg (Up: Fable 5.2 / Start: Opus 5.5)  Confidence: high

- [NEW] feature — `/btw` side chat in Claude Code (desktop)
  What: Type `/btw` to open a side chat that can read the whole conversation so far, but nothing you ask is added back into
  the main conversation (slide: "Side chat - Nothing added to the conversation"). Use for quick questions ("why did we
  skip the cache in sync.ts?") without polluting the working context.
  Evidence: [03:22-03:36] extra/euo/e203.jpg, e207.jpg, e214.jpg  Confidence: high (shown in Claude Code on desktop; CLI
  availability not stated)
  Proposed entry: id=feat-btw-side-chat, tags a:meta a:coding o:claude-code t:context-management, keywords_ko [side chat,
  tangent question, quick question, avoid context pollution, btw], summary "/btw opens a side chat that reads the whole conversation but adds
  nothing back; ask quick questions without polluting the main session's context." (Could also be a bullet in
  feat-context-compaction.)

- [UPDATE feat-agent-view-and-teams or NEW] feature — Claude Code on desktop: one sidebar tracking every session
  What: Sessions grouped as Needs input / Working / Completed in a single sidebar (e.g. "Fix flaky login test" needs input,
  "Add retry to sync job" working). Ontology has `claude agents` dashboard for CLI; desktop equivalent not recorded.
  Evidence: [03:22-03:26] extra/euo/e203.jpg  Confidence: high
  Proposed entry: add bullet to feat-agent-view-and-teams ("Desktop: session sidebar Needs input/Working/Completed").

- [NEW] feature — Claude Duet (research preview)
  What: Separate app where Claude is a proactive agent: messages you first (morning brief), monitors connected apps and pings
  only when something needs attention; tasks run in the background on its own cloud VM (laptop can be off); before
  sensitive actions (sending a message, paying) shows exactly what it will do and waits for approval (email draft with
  "Not now / Send"). Waitlist; Pro, Max, Ultra in the US first.
  Evidence: [00:32-01:08] extra/euo/e036-e064.jpg, sheet_001 frame 2  Confidence: high
  Proposed entry: id=feat-claude-duet, tags a:automation a:planning o:mobile-app o:web-ui t:cloud-session t:scheduling,
  keywords_ko [Duet, proactive agent, morning briefing, assistant, personal assistant, notifications], summary "Claude Duet (research preview): proactive
  agent app that briefs you each morning, watches connected apps, runs tasks on its own VM and asks before sensitive actions."

- [NEW] feature — Claude Meetings (beta)
  What: Add Claude to a Google Meet from your calendar in Claude; it joins as a visible participant, takes notes and action
  items, builds docs/whiteboards live on request; afterwards notes + board are on the meeting's page. Stores transcript,
  summary and screen descriptions, never audio. Beta on Team and Enterprise.
  Evidence: [01:28-01:58] sheet_001 frame 3, extra/euo/e095.jpg, e105.jpg  Confidence: high
  Proposed entry: id=feat-claude-meetings, tags a:planning a:writing o:web-ui t:artifact, keywords_ko [meeting minutes, meeting,
  Google Meet, meeting notes, action items, meeting attendance], summary "Claude joins Google Meet as a visible participant, writes notes/action
  items and builds docs or boards live; transcript+summary kept, never audio; beta Team/Enterprise."

- [NEW] feature — Claude Whiteboards and Claude Sheets (beta); in-chat creatable types now Docs, Slides, Design, Whiteboards, Sheets
  What: Whiteboards: talk through a messy plan, Claude lays it out as a timeline with owners/dates; can turn a board into a
  doc or deck. Sheets: Claude builds tabs and formulas and edits the same cells as your team live, each edit outlined.
  Both join Docs, Slides and Design (from September) as things made in any conversation with no file upload.
  Evidence: [01:58-02:27] extra/euo/e125.jpg, e135.jpg, e140.jpg  Confidence: high
  Proposed entry: id=feat-claude-native-docs-sheets-boards, tags a:writing a:planning a:data-analysis a:presentation
  o:web-ui t:artifact, keywords_ko [whiteboard, sheet, spreadsheet, document, slides, collaborative editing], summary "claude.ai native
  editable types: Docs, Slides, Design (Sep 2026), Whiteboards and Sheets (beta Nov 2026) - made in chat, co-edited live."
  Note for the ontology: this changes default tool choice for docs/sheets/decks in claude.ai (vs .docx/.xlsx/.pptx skills,
  which remain for file deliverables).

- [NEW] feature — Claude Data (formerly Claude Dashboards), GA
  What: Connects to where numbers live (e.g. data warehouse) and turns them into a "data story" or a narrated video. Out of beta.
  Evidence: [02:27-02:42] extra/euo/e152.jpg  Confidence: high
  Proposed entry: id=feat-claude-data, tags a:data-analysis a:presentation o:web-ui t:mcp, keywords_ko [Claude Data,
  dashboard, data warehouse, data story, analysis], summary "Claude Data (ex-Dashboards, GA Nov 2026): connect a data
  warehouse and get data stories or narrated videos."

- [UPDATE feat-mcp-connectors] feature — Interactive connectors (full apps beside the conversation)
  What: Connected apps can open in full beside the conversation (partners Adobe, Atlassian, Box first); you edit yourself or
  ask Claude, approving each action as it goes (uses your signed-in account). Rolling out on web and desktop, all plans.
  Evidence: [02:42-03:04] extra/euo/e162.jpg (Adobe, Atlassian, Box tiles), e175.jpg  Confidence: high
  Proposed entry: add "interactive connectors" bullet; keywords_ko interactive connectors, app panel

- [NEW, low priority] feature — Mobile upgrades
  What: iPad/iPhone: what Claude makes opens beside the chat; iOS/Android: switch between multiple accounts (Personal/Work)
  without signing out.
  Evidence: [03:05-03:21] extra/euo/e186.jpg, e196.jpg  Confidence: high
  Proposed entry: fold into an existing mobile/remote entry (feat-remote-control) as a note; no own entry needed.

- [NEW, low priority] feature — Personal Finance in Claude (beta)
  What: Connect bank and card accounts (read-only; Claude cannot move or invest money; unlink any time) and ask about
  spending in plain language. Beta on Pro, Max, Ultra in the US.
  Evidence: [03:36-04:00] extra/euo/e228.jpg  Confidence: high
  Proposed entry: id=feat-personal-finance, tags a:data-analysis o:web-ui t:mcp, keywords_ko [household budget, spending analysis, personal finance,
  bank linking], summary "Read-only bank/card connection in Claude for spending questions (beta, US Pro/Max/Ultra)."

## Outdated / superseded claims
- "Claude Dashboards" name -> now "Claude Data" (out of beta). [02:27]
- "Copy your meeting/spreadsheet/app context into Claude yourself" -> Meetings, Sheets, interactive connectors bring Claude to
  where the work is. [01:17-01:28]

## Notable quotes (<=15 words each, at most 2)
- "type /btw to open a side chat" — Claude monthly update [03:26]
