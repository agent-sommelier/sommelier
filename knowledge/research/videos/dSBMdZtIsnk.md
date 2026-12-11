# Build Professional Websites with Claude Code (FULL GUIDE) — Metics Media (2026-11-20, 29:17, 166,274 views) — https://www.youtube.com/watch?v=dSBMdZtIsnk
Trust: influencer/tutorial channel (600K subs), beginner audience; two sponsors/affiliates are central to the workflow
(Artlist image generation, Hostinger hosting) — treat their recommendations as paid placement. Signal 3/5: the full
prompts, Claude's replies and the desktop UI are on screen and reproducible, but there is no baseline, no repeated
runs, no time/cost numbers (one claim: redesign "took only 10 minutes"), and no design skill is used or compared.
Transcript is auto-translated Korean captions of an English video; names fixed from screen (Cypress & Vale Realty,
Artlist, Hostinger, Seedream 5.0, Dribbble). Recording appears to be late Oct 2026 (reference files dated Oct 23,
Hostinger subscription Oct 29; model picker shows Fable 5.1, not 5.2). Surface: Claude Desktop app, Code tab, macOS,
Pro plan, Opus 5.5, effort High, permission mode Auto.

## Workflow captured (5 steps)
1. Setup [03:46]-[05:21]: Desktop app -> Code tab -> open/create a project folder (cypress-vale) -> environment "This
   computer" -> model Opus 5.5 ("strong at design"), effort High (default showed Medium), permission mode Auto
   (f_00012, f_00019 shows "Auto mode is now Claude Code's default permission mode ... code.claude.com/docs/en/
   permission-modes").
2. Plan, then ONE structured prompt [06:00]-[10:05] (f_00015-f_00018, checklist overlay "Your prompt, line by line"):
   What you're building / Your business / Pages & sections / Style / Goal / What you have / Questions first. Claude
   asked 4 multiple-choice questions (AskUserQuestion cards with a "(Recommended)" option and "Needs your input"
   badge, f_00019), then built index.html + listings.html + styles.css + SVG illustrations, ran a local preview
   server (localhost:8417) and checked both pages "in browser, desktop and mobile" (f_00024). Its summary listed
   "Replace these placeholders before you publish": invented contact details, invented reviews ("can cause legal
   trouble"), made-up numbers/listings, a fake license number (California DRE) — and said the hidden `.claude` folder
   only runs the local preview and need not be uploaded.
3. Customize [12:40]-[20:27]: one or two specific changes per message; screenshots pasted into chat to point at a
   section; "suggest 3 options, explain each, wait for my pick"; then images: Claude writes an image brief list
   (slots, aspect ratios), waits for approval, generates them through the Artlist MCP into Images/, self-QCs them
   (flagged the weakest one), then makes compressed web copies (Images/web) and wires them in.
4. Redesign from references [20:27]-[22:28]: screenshots of real designer sites saved to References/; prompt names
   files and the specific element liked in each, "use them for layout ideas only, keep my own content, photos and
   branding", questions first. Claude asked where each reference style should go, recommended a font change, and
   restyled (floating rounded nav, large modern H1, rounded cards, huge title over dark photo on listings/contact).
   Then "optimize for mobile" pass, swap placeholders for real data, check every button/link.
5. Publish/update [23:14]-[29:00]: Hostinger plugin for Claude Code (one-click install from hPanel) -> authenticate
   the hostinger MCP in-session -> "Publish this website to my Hostinger account on a free temporary address" ->
   connect a domain in hPanel (manual) -> later edits: "...ask me which H1 to use, and once I confirm publish the
   changes to my domain on Hostinger".

## Items
- [NEW] strategy — 7-part website brief prompt with a "clean hero" rule and "ask questions first"
  What: one prompt, one line per part: (1) what you're building + location; (2) 1-2 sentence business description +
  audience; (3) homepage sections in order + a NEGATIVE scope line ("Show featured properties only. We don't need a
  property search.") + extra pages; (4) style: mood + 3 named colours ("upscale, modern and calm, warm white,
  charcoal and a soft sage green"); (4b) anti-clutter rule: "At the top of each page, use one big, bold headline, one
  short line of text and a clear button, with no small labels, badges or extra notes. Keep paragraphs to one or two
  short lines." (author: without it Claude crowds the top with small text/labels/badges); (5) the ONE goal ("book a
  private viewing or a free consultation" -> tells Claude which button matters); (6) what you have ("no logo yet, so
  create a simple one; no photos yet, so focus on graphics that clearly show what we do"); (7) tech "simple static
  website using HTML and CSS, so it's easy to publish" + "If you have any questions before you start, ask me first."
  Evidence: [06:00]-[09:31] f_00015-f_00018 (full text on screen), [09:34]-[10:05] f_00019  Confidence: high (prompt
  shown); effect unmeasured
  Proposed entry: id=strat-website-brief-prompt, tags a:design a:frontend a:planning o:web-ui t:prompting,
  keywords_ko [homepage building, make a website, landing page, prompt template, website planning, brief, questions first], summary "One-shot
  site brief: build/business/sections+'don't need' line/style+3 colours/one goal/assets you have/static HTML; add a
  one-headline-one-button hero rule and 'ask me first'." Cross-link strat-spec-prompt-priorities-done-condition
  (generic version), strat-interview-driven-spec (heavy version), strat-ai-ui-tells-checklist (hero rule counters
  tells #4/#5).

- [UPDATE strat-reference-image-first-build] strategy — Redesign from screenshots of real designer sites, layout-only
  What: adds a concrete web recipe to the entry: collect screenshots from Dribbble (search your industry), Land-book,
  Awwwards, SiteInspire, Behance, footer.design, saaslandingpage.com; save them in a References/ folder in the
  project; prompt with the 5-part "reference prompt": where they are / what you like in each (named element) / the
  file names (pick 1-2 as the MAIN guide per section for consistency, e.g. "Use real-estate_02_homekey-top as the main
  guide for the section above the fold because of the big clean headline over the photo. I also like its rounded cards
  in real-estate_03_homekey-services-and-listings.png. From PlanetVision, I like the huge bold title over a dark
  photo.") / "Use them for layout ideas only, and keep my own content, photos and branding" / questions first. Claude
  then asked where each style should apply (AskUserQuestion, "Listings top + contact (Recommended)") and proposed a
  font change. Deploy step later excluded References/ (33 MB) from upload. Do this AFTER content and real images exist
  (references applied last). Claimed: redesign took ~10 min.
  Evidence: [20:27]-[22:28] f_00059-f_00070, extra/dSBMdZtIsnk/t1290.jpg (prompt + checklist), t1305.jpg (question),
  description links  Confidence: high (prompt on screen), med (outcome)
  Proposed entry: add "Web redesign variant" bullet + the layout-only guard sentence to strat-reference-image-first-build.

- [NEW] mcp — Artlist MCP (remote connector, sponsor)
  What: https://mcp.artlist.io/mcp — add as a claude.ai custom connector ("Connect MCP" button on artlist.io/mcp opens
  Claude -> Add custom connector -> OAuth login) for Claude/ChatGPT/VS Code. Generates AI images, video, music,
  voiceovers and searches the licensed music/SFX catalog from chat. Tools seen: 6 "interactive" (Get generation status,
  View style kit, Get Artlist track details, Search Artlist music catalog, Search Artlist SFX catalog, Open upload
  panel) and 9 "read-only" (Get balance, Get generation cost, ...); default per-group "Needs approval". Generation is
  priced first and needs approval: "1,200 credits for 12 images at 100 each, all with Seedream 5.0 ... would leave
  you 15,300 of your 16,500 credits", 4K/2K/3K sizes, aspect ratios 4:3, 21:9, 3:4, 3:2 (Seedream lacks 4:5). Images
  are saved directly into the project folder. Requires a paid Artlist plan (author recommends "AI Starter", monthly,
  16,500 credits, includes the Claude connection). Desktop gotcha: if the new connector doesn't appear, fully quit and
  restart the app.
  Evidence: [15:46]-[19:35] t1015.jpg (artlist.io/mcp page), f_00049-f_00052, f_00055 (tool permissions)
  Confidence: high (on screen); sponsored
  Proposed entry: id=mcp-artlist, status watch, tags a:design a:video-production a:creative-coding o:image o:audio
  t:mcp, keywords_ko [Artlist, image generation, AI images, photo generation, background music, sound effects, voiceover, Seedream], summary "Remote MCP
  (mcp.artlist.io/mcp) to generate images/video/music/voiceover and search licensed music/SFX from Claude; quotes
  credits and waits for approval; saves files into the project."

- [UPDATE tool-creative-asset-generators / strat-claude-director-specialist-generators] — Claude as image art director
  What: pattern shown end to end: "Review my site and write image prompts for photos that fit the design. At least two
  large photos and several small ones. Pick where photos would help most and tell me each one's position and shape or
  ratio. Show me the prompts first and wait for my approval." -> generation via an image MCP -> Claude QC'd the batch
  and flagged the weakest image for a redo -> "make smaller/compressed copies so the site loads fast, then use them"
  (Images/web; originals not uploaded) -> Claude reminded that the AI headshot is a made-up person to replace before
  launch. Add Artlist MCP / Seedream 5.0 as a row in the generator catalogue.
  Evidence: [15:09]-[20:05] f_00043-f_00053  Confidence: high

- [NEW] plugin — Hostinger plugin for Claude Code (sponsor)
  What: hPanel -> Dev tools -> API -> "Connect your tools" -> Claude Code -> One-click install: "Opens Claude Code with a
  prompt that installs the Hostinger plugin. No API key needed. macOS, Windows and Linux" (also listed: Cursor, Codex,
  VS Code, Devin Desktop, Antigravity; Manual setup and API tokens tabs). The plugin provides a `hostinger` web MCP
  connector ("Provided by the Hostinger plugin", status "Connects in sessions"); first use: Connectors panel ->
  Authenticate -> browser OAuth "Claude Code (plugin:hostinger:hostinger) is requesting access ... manage websites,
  hosting, domains, subscriptions". Shown: "What Hostinger plans do I have?" (read), then "Publish this website to my
  Hostinger account on a free temporary address": Claude created a site on a free *.hostingersite.com subdomain,
  uploaded only index.html, listings.html, css/, assets/, Images/web/ (left out References/, full-size originals,
  .DS_Store; 3.4 MB zip removed after unpack), verified both pages, stylesheet, favicon and photos over HTTPS. Domain
  registration/connection was done manually in hPanel. Later edits publish by prompt ("...publish the changes to my
  domain on Hostinger"). Note: the plugin was installed into a new session; connectors appear only in new sessions.
  Evidence: [23:14]-[28:56] f_00079-f_00086, f_00091 (API page), f_00051 (connector list), f_00083, f_00085
  Confidence: high (on screen); sponsored, single provider
  Proposed entry: id=plugin-hostinger, status watch, tags a:devops a:frontend o:web-ui t:plugin t:mcp, keywords_ko
  [Hostinger, web hosting, website deployment, domain connection, publish homepage, make site public], summary "Hostinger's Claude Code plugin (one-click
  from hPanel) adds a hosting MCP: create sites, upload/deploy, verify over HTTPS and manage domains by prompt."
  Gap: the ontology has no static-site deploy entry at all (Netlify/Vercel/Cloudflare Pages/GitHub Pages); Claude
  itself suggested "Netlify, GitHub Pages or Hostinger" (f_00024). Propose a comparison entry later.

- [NEW] feature — Claude Desktop Code tab workflow surface (as seen late Oct 2026)
  What: per-session model picker: Opus 5.5 / Sonnet 5.5 / Fable 5.1 ("Requires usage credits" on Pro) / Haiku 5.5,
  Effort submenu (default Medium), "Enable fast mode — Requires usage credits"; right rail: Environment (This computer,
  folder, "Save" as environment, Remote Control toggle), Context %, Connectors (with "Authenticate"/"1 to reconnect"),
  Outputs (files created), Servers (preview server site localhost:8417). Preview pane: annotation toolbar (mark areas to
  show Claude what to edit), maximize / open in new window, Viewport menu with Mobile. AskUserQuestion renders as
  paged multiple-choice cards with a Recommended option, Skip/Submit. Settings sidebar includes Connectors, Capabilities,
  Memory, Design systems, Reflect, Time and focus, Claude Code, Claude in Chrome, Extensions, Developer. Connector tool
  permissions per tool: allow / needs approval / block (claude.ai Customize).
  Evidence: f_00012, f_00019, f_00024, f_00051, f_00055, f_00080, f_00083  Confidence: high (UI on screen)
  Proposed entry: UPDATE feat-browser-chrome (preview annotations, Viewport->Mobile, open in window, Servers panel) and
  optionally NEW id=feat-desktop-code-tab, tags a:coding a:frontend o:claude-code t:browser-automation,
  keywords_ko [desktop app, Code tab, preview, Claude Desktop, preview annotations], summary "Claude Desktop Code tab: local folder
  sessions with live preview (annotate, viewport), outputs/servers rails, per-session model/effort and connectors."

- [KNOWN feat-permission-modes] feature — auto mode is the default permission mode; author recommends Auto for site
  builds so Claude only asks when needed. Desktop banner confirms. Nothing to add.

- [KNOWN model-claude-fable-5-2 / feat-fast-mode] model — Fable (5.1 in the picker then) and fast mode draw usage
  credits on Pro; author picks Opus 5.5 for design. Consistent with entries.

- [KNOWN strat-interview-driven-spec] strategy — "ask me questions first" lightweight variant: 4 questions (booking
  method, listing placeholders, number of homes, logo direction) instead of 20-60. Optional UPDATE: note the
  one-line trigger works in Desktop and renders as choice cards.

- [NEW, small] strategy — Mobile pass checklist Claude applied after "Please optimize for mobile"
  What: audit both pages at phone sizes; re-check at 320, 375 and 430 px widths; first screen fills the phone height
  with headline/line/button visible without scrolling; every link/button >= 44 px tall; hover effects only on
  pointer devices (no stuck raised cards after tap); remove large empty gaps; darker overlay for text on photos;
  smaller image copies for phones; theme-color tinting the browser bar; stop iOS text enlargement on rotation;
  compact menu with no-JS fallback.
  Evidence: [22:51]-[23:04] f_00074/f_00080  Confidence: high (Claude's on-screen summary)
  Proposed entry: fold into strat-ai-ui-tells-checklist as a "mobile QA" appendix (complements tell #10 horizontal
  overflow) rather than a separate entry.

- [KNOWN strat-ai-ui-tells-checklist] — Claude flagged its own invented reviews, numbers and contact details before
  publishing (tell #7) and noted legal risk of fake reviews; the workflow fixes tell #6 (no real photos) with generated
  photos and tell #3 (default font) via the reference redesign. Optional UPDATE: "ask Claude for a 'replace before
  publish' list" as a standard final step.

- [KNOWN] strategy (beginner basics, low value) — one or two specific changes per message instead of ten or "make it
  better"; paste a screenshot to point at a section; "suggest 3 options, explain each, wait until I choose"; revert or
  explain what you expected when a change is wrong; the project folder is the master copy. Evidence [12:54]-[14:40],
  [23:04], [28:59].

## Comparison with the measured design-skill entries (impeccable, frontend-design, taste-skill, hallmark, unslop)
- This video uses NO design skill: quality comes from (a) a structured brief with an anti-clutter hero rule,
  (b) real/generated photos, (c) screenshot references from real designer sites, (d) a mobile pass. It is closest to
  strat-reference-image-first-build + strat-ai-ui-tells-checklist, i.e. the "no install" path.
- Versus the A/B in notes/fuNsKrTZTEQ.md (cafe page, 10-tell checklist, Opus 5.5 high): baseline 4 tells;
  frontend-design 2 tells (no real photos, identical cards; 2.1x time/2.6x cost); taste-skill 0 tells with sourced
  real photos (3.1x/6x, 1 run); hallmark 0 tells with 3 real photos after picking 1 of 3 themes (2x/4.6x, 1 run). The
  video's end state would likely clear the same tells taste-skill/hallmark clear (real photos, distinctive type,
  varied sections) but at the cost of human effort (finding references, 4-5 prompt rounds) plus paid image credits,
  and it is unmeasured. It also cannot run headless or be repeated without the human curating references.
- Versus unslop/impeccable (notes/6rgRkP3kqXk.md): those are RETROFIT tools with a diagnosis list and approval gate;
  the video's reference redesign is also a retrofit, but driven by taste references instead of a tell catalogue. The
  two combine: run unslop/impeccable audit to remove tells, then give the reference screenshots as the direction (the
  "5-line direction" step).
- Practical rule for the ontology (proposal, not measured): greenfield business site for a non-designer ->
  this brief template + frontend-design (cheap) or hallmark/taste-skill if photos must be sourced automatically;
  when the user has taste references -> add the layout-only reference prompt; existing AI-looking site -> unslop or
  impeccable audit/polish, then references. Worth an A/B: same brief, (i) plain, (ii) + references, (iii) + hallmark,
  scored on the 10-tell list.

## Outdated / superseded claims
- None explicit. Note: the model picker showed Fable 5.1 (Fable 5.2 shipped Nov 9 2026); the author's "pick the newest
  Opus" advice now maps to Opus 5.5 (default) with Fable 5.2 on usage credits.

## Notable quotes (<=15 words each, at most 2)
- "Use them for layout ideas only, and keep my own content, photos and branding." [21:24] (on-screen prompt)
- "Made-up reviews on a real business site can cause legal trouble." [10:27] (Claude's build summary, f_00024)
