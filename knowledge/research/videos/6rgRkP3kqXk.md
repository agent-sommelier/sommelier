# "A 2-million-won-per-job technique for removing the AI look from vibe coding, now free as a Claude Code skill, applied to my services" (Korean video) | unslop — To The J (TTJ) | AI·coding monetization (2026-11-11, 11:48, 64,835 views) — https://www.youtube.com/watch?v=6rgRkP3kqXk
Trust: practitioner/influencer (channel sells a paid class, link in description). Signal 3.5/5: applies the skill to
three of the author's own live products with side-by-side before/after pages and is candid about weak results (one
app barely changed, Korean font weights thinned, mood lost); but no controlled baseline, no repeated runs, no
time/cost numbers, single measurable figure (contrast 5.17:1). Transcript is Whisper (names fixed from slides).
Extra frames grabbed (scene detection missed fade-in slides): scratchpad/extra/6rg/A.jpg, B.jpg, C.jpg
(t_140 ... t_355).

## Items
- [NEW] skill — unslop (github.com/heydamir/unslop) by Damir Sokolovsky (@heydamir), CC BY 4.0
  What: Free skill that retrofits AI-generated ("vibe-coded") UIs — landing pages, dashboards, mobile app screens — to
  look human-designed. Published late Oct 2026 as the productised version of the author's paid "unslopping" service
  ($1,500 per screen, 3-day turnaround, refund if late; https://heydamir.design/unslop); >13k stars in under two weeks
  (claim, [00:30], [10:50]).
  Layout (slide [02:03], extra/6rg/A.jpg): `SKILL.md` (procedure), `references/signs.md` (64 AI tells in 10
  categories), `references/tokens.md` (spacing/colour rules), `references/effects.md`, `references/visuals.md`,
  `scripts/snapshot.mjs` (save a live site from a URL), `scripts/story.mjs` (10-second process video).
  Procedure: (1) render the screen and screenshot it; (2) write a diagnosis list, one line per tell; (3) choose scope —
  full rework if many tells, targeted fix if few, and if the screen is already fine say so and suggest only 2-3 small
  tweaks; (4) write a 5-line direction: Product, Character, World, Moments (where colour is concentrated), Signature
  (one product-specific mark) — the words clean/modern/minimal are banned because they fit any template; (5) STOP and
  wait for user approval ("please proceed" or "please change direction" — changing direction later means redoing everything);
  (6) 9 passes in fixed order: spacing, color, icons, copy, type, layout, details, visuals, motion (spacing first so
  everything else reads correctly; copy before type because headline length decides type size).
  Invariants: keep product name, features, section order (and in the CBT test, URLs/SEO paths); never invent features
  or numbers — e.g. a "10,000 users" claim is questioned and deleted if unverified.
  Core rule (SKILL.md as shown): colour/effects sprayed on chrome (menus, buttons, backgrounds) = slop; keep chrome
  quiet and concentrate colour on one or two content spots = design.
  Install (slide [04:40]): `git clone https://github.com/heydamir/unslop` then
  `mkdir -p ~/.claude/skills && cp -r unslop/skills/unslop ~/.claude/skills/`; Codex: one install command (not shown);
  Google Antigravity: folder copy. Use: in the project run `claude`, then `/unslop this dashboard` or
  `/unslop the landing hero`. URL-only mode: give a site URL, it snapshots the page (needs Playwright installed first)
  and produces a fixed version as code; optional 10-s "story" video where red lines measure spacing and turn white
  when aligned. Easier route: paste the GitHub URL and "apply this skill to every screen of this project" — Claude reads the
  repo's skill docs and follows them without installing.
  Evidence: [01:05]-[05:57]; extra/6rg/A.jpg (t_140 structure, t_200 rule, t_226 direction, t_252 nine steps),
  B.jpg (t_290 install, t_305/t_318 usage with diagnosis+direction, t_334 URL mode), C.jpg (license, easy route);
  f_00011 ("used by 10,000 people" check). Confidence: high for workflow/install (on screen), med for star/price claims.
  Before/after evidence (author's own products, no baseline/AB):
  - Repo demo dashboard "EmberAI" [02:23]-[03:17]: purple->blue gradient bg, gradient title text, glow on buttons/cards,
    emoji before each menu item, sparkle "New" badges, "Welcome back, Damir!" greeting, ALL-CAPS English labels, spacing
    7/13/11 px -> grey monochrome + one accent, title becomes "October 2026", colour only on card art and revenue chart.
  - Saju service (Syomipeiteu), biggest change [06:03]-[08:08]: full-bleed tree art -> single graphite background with art
    inside a card; mood headline -> functional headline; pill point badge -> small text; gold only for location marker
    and scores; navy gradient cards -> flat cards with hairlines; PC layout fixed (phone-width column + QR -> left nav,
    full-width content, 3 cards per row); tab bounce and glow removed, card-reveal motion kept. Menu names, art, reading
    text and payment flow untouched. Cons: saju "atmosphere" weakened; Korean text made globally thinner.
  - Certificate CBT service (Paeseupisi), 21 pages in one pass [08:11]-[09:33]: generic slogans -> product-specific copy,
    font weights lowered, black pill buttons -> blue rectangles, large-radius gradient cards -> thin-outline cards, all
    trailing periods on headings removed, category grid 6 -> 4 per row with larger text, wider question body, larger
    mobile tap targets; page URLs unchanged so search traffic is preserved.
  - JLPT app, almost no change [09:36]-[10:18]: small grey text raised to >=12 px, spacing snapped to a 4 px grid,
    secondary text contrast 5.17:1 (passes WCAG 4.5:1), sparkle icon on "show mnemonic image" -> image icon, English
    decorative "MY LEARNING" -> Korean "learning record"; menu order, 8-step flow and gold accent kept.
  - Each product kept its own palette (white+blue, graphite+gold, beige+gold); common effect = less decoration, calmer.
  Proposed entry: id=skill-unslop, status watch (adoption: none), tags a:design a:frontend o:web-ui o:mobile-app
  t:skill t:verification t:browser-automation, keywords_ko [unslop, remove AI tone, remove AI feel, slop removal, vibe coding design,
  UI improvement, dashboard design], summary "Retrofits AI-looking UIs: screenshot, diagnose 64 tells, 5-line direction, approval
  gate, 9 ordered passes (spacing first); keeps features, never invents numbers."

- [UPDATE skill-impeccable] skill — add unslop as an alternative and position it
  What: Comparison for the alternatives sections (impeccable is installed locally and adoption-relevant):
  - impeccable: full design-director toolkit (shape/critique/audit/polish/quieter/harden/document), DESIGN.md, detector
    hook, native binary; broadest; heavy tokens. Its `audit`/`quieter`/`polish` verbs overlap unslop's job.
  - unslop: narrow, single-purpose RETROFIT procedure for existing vibe-coded screens; text-only skill + two Node
    scripts (Playwright only for URL mode); explicit approval gate after diagnosis+direction; strong "don't change"
    invariants (features, section order, URLs, no fabricated stats). Best when an existing product looks AI-made and
    must keep its function/structure; also usable on a site you only have a URL for.
  - taste-skill / hallmark / frontend-design: GREENFIELD generation (pick direction/theme, source photos) — measured in
    fuNsKrTZTEQ (tells 4 -> 0/0/2). Not designed to diagnose and minimally fix an existing UI.
  Suggested rule: new page -> frontend-design (cheap) or taste-skill/hallmark (finished with photos); existing
  AI-looking UI -> unslop (or impeccable audit+polish if the project already uses impeccable/DESIGN.md).
  No head-to-head test exists between unslop and impeccable — proposal: A/B them on one of the user's screens.
  Confidence: med (positioning is my synthesis from both videos + entries)

- [UPDATE skill-taste-skill / skill-anthropic-frontend-design] — add unslop to alternatives ("for retrofitting an
  existing AI-looking UI rather than generating a new one"). Confidence: med

- [NEW] strategy — Five-line design direction before any UI change (ban "clean/modern/minimal")
  What: Before editing, state Product / Character / World / Moments (where colour and emphasis go) / Signature (one
  mark only this product would have); forbid template adjectives; get user approval before touching code because
  direction changes force a full redo. Applies to any design prompt, with or without unslop.
  Evidence: [03:41]-[04:06], extra/6rg/t_226, t_318. Confidence: high (on screen)
  Proposed entry: id=strat-five-line-design-direction, tags a:design a:frontend o:web-ui t:prompting t:planning-mode,
  keywords_ko [design direction, design brief, direction setting, design prompt, mood definition], summary "Write a 5-line direction (Product,
  Character, World, Moments, Signature), ban 'clean/modern/minimal', and get approval before editing UI."

- [NEW] strategy — Quiet chrome, concentrated colour; fixed fix order for UI polish
  What: Colour/effects belong on one or two content moments, not menus/buttons/backgrounds; polish in the order
  spacing -> color -> icons -> copy -> type -> layout -> details -> visuals -> motion. Concrete tells to remove:
  gradient text, glow on every card, emoji per menu item, sparkle badges, ALL-CAPS English micro-labels, greeting
  headlines with "!", trailing periods on headings, inconsistent spacing (7/13/11 px), low-contrast small grey text,
  decorative English labels in a Korean UI, sparkle icons used as generic "AI/magic" symbols.
  Evidence: [02:20]-[04:25], [08:57]-[09:04], [10:04]-[10:15]. Confidence: high
  Proposed entry: fold into strat-ai-ui-tells-checklist (proposed from fuNsKrTZTEQ) as a second source, or
  id=strat-quiet-chrome-concentrated-color, tags a:design o:web-ui t:verification, keywords_ko [AI tone, color placement, design order,
  spacing first], summary "Keep menus/buttons/backgrounds quiet, put colour on 1-2 content spots, and polish in a fixed
  order starting with spacing."

- [NEW] strategy — Before/after comparison page before shipping AI design changes
  What: Preserve the original screens, build a side-by-side (overlay / "show changes" 2x zoom) comparison page, judge
  visually, only then deploy; never auto-apply and ship. Results varied from major to negligible to slightly worse on
  already-good designs.
  Evidence: [06:10], [09:44], [11:10]-[11:20]. Confidence: high
  Proposed entry: id=strat-before-after-compare-page, tags a:design a:frontend a:code-review o:web-ui t:verification,
  keywords_ko [before-after comparison, comparison page, design verification, pre-deploy check], summary "Keep the original UI, generate a side-by-side
  before/after page and approve visually before deploying any AI redesign."

- [NEW] anti-pattern — AI design skills thin Korean typography
  What: Weights that look refined in English look weak in Hangul; unslop lowered weights globally on Korean screens.
  Re-check Korean font weights/sizes after any English-centric design skill.
  Evidence: [08:02]-[08:08], [11:20]. Confidence: med (one author's observation)
  Proposed entry: id=anti-korean-typography-thinning (or a Notes line in skill-unslop and the design skills), tags
  a:design o:web-ui t:verification, keywords_ko [Korean fonts, Korean typography, font weight, Korean readability], summary "English-tuned
  design skills tend to thin Korean text weights; re-check Hangul weight/size after applying them."

- [KNOWN feat-plugins-marketplaces / feat-skills] feature — "Paste the GitHub URL and tell Claude to apply the skill"
  without installing; same pattern as fuNsKrTZTEQ. Already implied by existing entries; could be a one-line Note.
  Evidence: [05:47]-[05:57]. Confidence: med

- [KNOWN tool-playwright-cli / mcp-playwright] tool — Playwright required for unslop's URL snapshot mode. Nothing new.

## Outdated / superseded claims
- None explicit. The video tempers the repo's demo: dramatic changes on the demo dashboard did not generalise; an
  already well-designed screen may get slightly worse.

## Notable quotes (<=15 words each, at most 2)
- "Don't trust it too much and apply it straight through to deployment." [11:10]
- "'Make it clean and modern' has basically become a banned phrase." [04:01]
