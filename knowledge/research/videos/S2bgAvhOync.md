# Most People Use Claude Skills Wrong (6 Levels to Fix It) — Eric Tech (2026-11-26, 11:06, 10,723 views) — https://www.youtube.com/watch?v=S2bgAvhOync
Trust: influencer/practitioner (ex-Amazon/Microsoft engineer; sells a Skool community; sponsor ego lite). Signal 2/5:
mostly a well-produced recap of Anthropic talks and tweets (Barry Zhang's AI Engineer talk, Boris Cherny at YC, Thariq's
80% tweet, the Claude Cowork "record a skill" launch). Little new for an ontology that already covers skills; the
useful parts are the Cowork recording feature and the non-procedural skill types.

Six levels: 0 hand-written -> 1 Skill Creator -> 2 do the job once, then skill it -> 3 record a skill (Cowork)
-> 4 skills that are not steps (data/brand/definition/one-liner) -> 5 others' free skills -> 6 no skills (with/without test).

## Items
- [NEW] feature — Claude Cowork "Record a skill" (Claude desktop app)
  What: In Cowork click **+ > Record a skill**. Your screen, clicks, typing and voice are recorded while you do the
  task and narrate it like training a new hire. Claude turns the recording into a reusable skill saved as a slash
  command (demo: "Recorded demonstration · 23.4s" -> "Saved as /file-expenses"). @claudeai tweet: "Available on Pro,
  Max, and Team plans"; the-decoder article dated Jul 21 2026. Use case: weekly login to a supplier portal with no
  connector, so Claude learns to click through it.
  Evidence: [04:55]-[05:20], f_00056-f_00061 (tweet, Cowork UI, the-decoder). Confidence: high (on-screen tweet);
  verify the date and plan list on claude.com.
  Proposed entry: id=feat-cowork-record-a-skill, tags a:automation a:meta o:claude-app t:skill t:computer-use,
  keywords_ko [skill recording, screen-recording skill, Cowork, make skill by demo, record to automate], summary "Cowork '+ > Record a
  skill': record screen + voice while doing a task; Claude writes a reusable /skill (Pro/Max/Team, Jul 2026)."

- [UPDATE feat-skills] feature — skills that are not procedures (Anthropic "skills are just folders")
  What: Add a taxonomy: (a) **database skill** that points Claude at your own data (customers/orders/products tables)
  so it writes to each customer "like it knows them"; (b) **artifact/brand skill** holding brand colours, fonts and
  templates. Anthropic's example layout: `anthropic_brand/ SKILL.md, docs.md, slide-decks.md, apply_template.py`, and
  the "Crabracadabra brand guidelines" skill auto-applied to a pitch deck; (c) **definition skill** that fixes what one
  word means to you (e.g. "punchy"); (d) **one-line skill** (grill-me: "Interview me about my plan, one question at a
  time"). A skill can be as big as a library or one sentence.
  Evidence: [05:21]-[06:09], f_00062-f_00072. Confidence: high

- [NEW] strategy — One general agent + skills instead of many specialised agents
  What: Barry Zhang (Anthropic, AI Engineer talk): the team used to think every job needed its own agent. After Claude
  Code, the agent underneath proved universal, and what is missing is your know-how, packaged as skills. Practical
  rule: don't spawn a new project folder/CLAUDE.md/memory per "agent"; keep one agent, give it good skills, and keep
  improving the most-used ones. Anthropic slide: models = processors, agents = OS, skills = applications;
  "Skills are a concrete step towards continuous learning" (day 1 no skills -> day 30 many skills).
  Evidence: [00:00]-[02:38], [10:17], f_00001, f_00012-f_00025. Confidence: med (paraphrase of an Anthropic talk)
  Proposed entry: id=strat-one-agent-many-skills, tags a:meta a:ai-engineering o:claude-code t:skill t:subagent,
  keywords_ko [skills instead of agents, single agent, skill-centric, many agents, packaging know-how], summary "Prefer one general agent
  (Claude Code) plus domain skills over a fleet of specialised agents; skills carry the know-how (Barry Zhang, Anthropic)."

- [UPDATE feat-doctor-prompt-audit] feature — /checkup as announced
  What: Boris Cherny tweet (Jul 8 2026, on screen) "New in Claude Code: /checkup": 1) clean up unused
  skills/MCPs/plugins and save context, 2) dedup local CLAUDE.md against the checked-in one, 3) break a root
  CLAUDE.md into nested CLAUDE.md files plus skills, 4) turn off slow hooks, 5) update Claude Code, and more. The entry
  treats `/checkup` only as an alias of `/doctor prompt-audit`. Add the standalone /checkup scope (verify the current
  name and alias in the docs).
  Evidence: [09:48], f_00098. Confidence: med

- [UPDATE src-skills-sh] source — registry size
  What: Vercel tweet: the skills.sh registry reached 1 million agent skills and about 280 million installs in 7 months.
  Supports the entry's spam/noise caveat. Tip from the video: send Claude the skills.sh link and let it pick.
  Evidence: [00:14], f_00003, [08:25]. Confidence: high (tweet on screen)

- [NEW] tool (sponsor) — ego lite (ego browser)
  What: Free Chromium-based browser for AI agents. It imports your Chrome/Edge profile, so agents use your logins in
  their own "Spaces" without taking over your mouse. `/ego-browser` in Claude Code. It writes one JS snippet that does
  all steps in one pass. Vendor benchmark (31 tasks): average 398 s vs chrome-devtools-cli 587, agent-browser 605,
  browser-harness 615, playwright-cli 648; success 93.5% vs about 63%; $1.64 vs $2.66 per task.
  Evidence: [06:21]-[08:12], f_00073-f_00084. Confidence: low (sponsored, vendor numbers)
  Proposed entry: id=tool-ego-lite, status watch, tags a:automation a:testing o:browser t:browser-automation,
  keywords_ko [Ego Browser, agent browser, logged-in browser, browser automation], summary "Agent browser with your
  imported logins in separate Spaces; vendor claims 398 s vs 605 s and 93.5% vs ~63% success vs agent-browser (sponsored)."

- [KNOWN feat-skills] skill = folder + SKILL.md; description is the label Claude reads to decide; open standard
  ("70+ tools" per Anthropic, e.g. ChatGPT, Cursor, Copilot) [01:38]-[03:04].
- [KNOWN strat-kb-skill-description-triggers] "the description matters most" [01:48]. Nothing beyond the existing entry.
- [KNOWN skill-anthropic-skill-creator] Level 1: tell Claude to always use skill-creator for new skills [03:12].
- [KNOWN feat-skills] Level 2 kickoff prompt: "We're going to do this task together once. Watch every correction I
  make. At the end turn this into a skill using skill creator"; update the skill when new cases appear [03:40]-[04:06].
- [KNOWN skill-pocock-grill-me] one-line skill example, `/grill-with-docs` demo [05:46], f_00067-f_00068.
- [KNOWN strat-vet-third-party-skills] use trusted sources only, have Claude check a skill first (it can run code),
  then tweak it [08:31]-[08:40].
- [KNOWN strat-harness-subtraction-per-model] Boris: every ~6 months try without CLAUDE.md/skills/hooks ("hobbling");
  Thariq: about 80% of the Claude Code system prompt removed for the newest models (Jul 24 2026) [08:42]-[09:56].
- [KNOWN strat-ab-test-skill-before-adoption] "Skill test": same task with the skill on and off; if equal or better
  without it, cut or drop the skill [09:12]-[09:27]. The existing entry is stricter (3 runs, median).

## Outdated / superseded claims
- "Write skills by hand" (Level 0) is called outdated: let Claude/skill-creator write them, or record them.
- "One agent per job" is superseded by one general agent + skills (Anthropic's own reversal).
- Rules and skills written for older models can hobble Opus 5-generation models; re-test them on each model upgrade.

## Notable quotes (<=15 words each, at most 2)
- "One agent with great skills beats 100 agents you have to babysit." [10:20]
- "every six months, delete your CLAUDE.md. Delete your skills. Delete your hooks." (Boris Cherny, relayed) [08:55]
