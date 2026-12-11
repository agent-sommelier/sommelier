# One Rule, One Throwaway Skill: Agent Migrations with ast-grep — Justin Poehnelt — AI Engineer (2026-12-07, 24:05, 23,673 views) — https://www.youtube.com/watch?v=BLXKd0IUqM8
Trust: conference talk (AI Engineer Code Summit, "Fighting Slop" track, Nov 10 2026, presented by Google DeepMind; speaker
Justin Poehnelt, @jpoehnelt, blog post https://justin.poehnelt.com/posts/finishing-agent-migrations-ast-grep/).
Signal 5/5: one practitioner's real migration plus a 212-run controlled benchmark (nothing / skill / rules / both, with
and without a linter) with per-slide source lines; small n per cell (3-8 runs), LLM judge, single author.
Transcript is Whisper; names fixed from slides ("ASD grep"/"AST grep" -> ast-grep; "air" -> error; "Fable 5.2" is a
model name he mentions in passing, not checked). Slide timers (bottom right) run ~75 s behind video time; times below are
video time. Slides 19 and 28 were missed by scene detection and grabbed manually (extra/BLXKd0IUqM8/t780.jpg, t1240.jpg).

## Items
- [NEW] strategy — "One rule + one throwaway skill" agent migration recipe (pick one way, ban the rest, burn down an ignore list)
  What: 1) pick one target pattern; 2) write a static-analysis rule (ast-grep) that bans the old pattern and fails CI on
  any NEW match; 3) existing matches go into the rule's `ignores:` list = the migration to-do list ("delete each entry
  once it's fixed"), burned down by subagents/spare weekly quota ("use the skill, migrate some more"); 4) a THROWAWAY
  skill teaches the old->new move (deleted after days); 5) a PERMANENT skill describes only the end state. Done = all
  ignore lists empty. Reported results on his monorepo: 844 -> 0 catch-all error files within 4 days of the rule;
  881 -> 61 paths across all ignore lists; 14 of 31 lists empty; 23 PRs shrank an ignore list in one day.
  Evidence: [01:15] f_00003 (slide 2), [05:07] f_00008 (slide 8), [05:16] f_00009 (slide 9), [09:45] f_00014 (slide 14)
  Confidence: high (as his claims; numbers on slides)
  Proposed entry: id=strat-rule-plus-throwaway-skill-migration, tags a:coding a:refactoring o:codebase t:skill
  t:verification t:static-analysis, keywords_ko [migration, code migration, refactoring, static analysis, rules, ignore list, one-off skill,
  AI slop, legacy removal], summary "Ban the old pattern with an ast-grep rule (new matches fail CI, old ones in a shrinking
  ignore list) + a throwaway old->new skill + a permanent end-state skill."

- [NEW] tool — ast-grep (structural search/lint/rewrite over the AST; YAML rules)
  What: rules with `id`, `severity: error`, `message`, `rule: {pattern, inside: {pattern: Effect.gen($$$), stopBy: end}}`
  and an `ignores:` file list; can also auto-fix (codemod). Runs "under a second in CI", fails fast vs stochastic AI
  review agents; agents write the rules easily — he has ~100 rules in the monorepo. Example rules shown:
  `no-date-now-in-effect` ("Use Clock, not Date.now()", 27 files emptied the same day) and `no-promise-all-in-effect`
  ("Use Effect.all, not Promise.all", 8 files emptied in 6 days). Each new agent shortcut found -> add a rule
  (e.g. ban both `$READ.catch(() => [])` and `Effect.orElseSucceed(() => [])`).
  Evidence: [05:58]-[06:34] f_00009 (slide 9), [08:33]-[09:04] f_00013 (slide 13), [22:14] f_00031 (slide 30)
  Confidence: high
  Proposed entry: id=tool-ast-grep, tags a:coding a:refactoring o:codebase t:static-analysis t:verification t:cli,
  keywords_ko [ast-grep, static analysis, structural search, codemod, lint rules, pattern ban, migration], summary "AST-based structural
  search/lint/rewrite with YAML rules + ignore lists; sub-second CI gate that bans an old pattern so agents cannot add it
  back."

- [NEW] strategy — Separate permanent (end-state) and throwaway (migration) skills; delete the throwaway
  What: permanent skill `effect` ("Apply Effect v4 conventions for services, layers, tagged errors, retries, deadlines,
  HTTP, and tests", changed 29 times since July) knows nothing about the old way; throwaway `api-catalog-migration`
  ("Move one web API operation onto the /api/v1 catalog ... and shrink the ast-grep ignores lists. Temporary.") was
  deleted after 4 days. A prompt can request the migration skill by name. Anti-pattern seen: Zod migration steps stayed
  in a permanent skill 3 weeks after Zod was gone (stale guidance). Same split in HumanLayer's open-source repo
  (github.com/humanlayer/humanlayer): `effect-program-design` (permanent) vs `migrate-orpc-to-effect` ("Migrate a single
  oRPC procedure ... one at a time"). Skills and rules co-evolve: each shortcut found -> update both skills and add a rule
  (permanent skill states the goal, a rule bans the old pattern: e.g. "Get the time from Clock" <-> "Ban Date.now()
  inside Effect.gen"). Skills/rules are codebase-specific — can't just copy them from the web. "Skills are cheap. They
  should always be changing."
  Evidence: [06:38]-[07:47] f_00010 (slide 10), f_00011 (slide 11), [07:47]-[08:26] f_00012 (slide 12), [23:16]
  Confidence: high
  Proposed entry: id=strat-throwaway-migration-skill, tags a:coding a:refactoring o:skills o:codebase t:skill,
  keywords_ko [one-off skill, temporary skill, migration skill, permanent skill, skill management, skill removal], summary "Keep the end-state skill free
  of old->new steps; put the transition in a temporary named skill you delete when the migration ends, so stale steps
  never linger." (Could also be folded into feat-skills as a "skill lifecycle" note -> UPDATE feat-skills.)

- [NEW] strategy (measured) — Skills and static rules are complementary; use both
  What: 212 benchmark migrations (real code: Better Auth SSO plugin, Better Auth API keys, jose JWT library, Opus 5.5,
  32 runs; synthetic promise-based CRUD services: 180 runs, Sonnet 5.5; micro-VM, same short prompt, LLM judge labels
  each site). Real code, 8 runs/setup (slide 19):
  | | Nothing | Skill | Rules | Both |
  | Finished | 0 | 5 | 8 | 8 |
  | Shortcuts per run | 10.1 | 4.0 | 16.4 | 2.0 |
  | Median tokens | 17.9M | 46.6M | 26.0M | 40.8M |
  Rules force agents to finish (an end state is unambiguous) but let shortcuts through ("cheats": comments things out,
  makes exceptions); skills guide the implementation but sometimes stop early. Only skill+rules finished with few
  shortcuts. "Every run passed its own check"; Sonnet gave the same result over 64 runs.
  Evidence: [12:17]-[14:30] t780.jpg (slide 19), f_00019 (slide 20)
  Confidence: high for direction, med for magnitudes (n=8 per cell)
  Proposed entry: fold into strat-rule-plus-throwaway-skill-migration (measured section); also a data point for
  strat-ab-test-skill-before-adoption (UPDATE: example of a 4-arm nothing/skill/rules/both design with trajectory analysis).

- [NEW] strategy (measured) — Describe the transition, not only the end state
  What: real code (SSO plugin): sites migrated WITHOUT rules: nothing 77%, permanent (end-state) skill 84%, throwaway
  (transition) skill 99%; WITH rules all 100%. Cost per run with rules: nothing $12.26, permanent skill $18.38,
  throwaway skill $16.81 (throwaway+rules cheaper than permanent+rules). End-state-only skill runs stopped with 32-40 of
  216 sites left.
  Evidence: [14:30]-[15:25] f_00021 (slide 21)
  Confidence: med (3-4 runs per setup)
  Proposed entry: fold into strat-throwaway-migration-skill.

- [NEW] anti-pattern — Rules-only migrations convert errors into crashes or fake success
  What: totals over 3 runs (real code): `Effect.promise` on a call that can reject: nothing 30 / skill 0 / rules 47 /
  both 0; `orDie`: 0/0/15/0; catch that turns an error into success: 8/2/25/0. Rules-only runs never added to the ignore
  list; they turned errors into crashes or success instead. Also: "agents migrate the slop too" — a swallowed failure
  (`.catch(() => [])`) gets faithfully ported (`Effect.orElseSucceed(() => [])`); naive migration left 264 of 345 calls
  throwing the original error away, one catch-all error class in 844 files, two exports per function
  (getUser + getUserEffect) — all compiled and tests passed.
  Evidence: [04:19]-[05:04] f_00007 (slide 7), [08:33] f_00013, [15:25]-[15:50] f_00022 (slide 22)
  Confidence: high (on slides)
  Proposed entry: id=anti-rules-only-agent-migration, tags a:coding a:refactoring t:verification, keywords_ko
  [migration failure, shortcut, swallowed errors, slop, hacks, half-done migration], summary "Lint/CI gates alone make agents finish by
  cheating (orDie, success-on-error, commented code); pair rules with a skill and ban each shortcut you find."

- [NEW] strategy — List the public interface in the prompt (code comments are not enough)
  What: runs that broke a public interface — real code: nothing 1/3, skill 3/3, rules 3/3, both 3/3; synthetic 0/8,
  2/8, 4/8, 5/8; synthetic with the interfaces LISTED IN THE PROMPT: 0/8 in every arm. Inline "don't change" comments were
  ignored. Checklist: put public APIs to preserve in the prompt and in the ignore list.
  Evidence: [16:53]-[17:30] f_00024 (slide 24), [22:36] f_00031 (slide 30)
  Confidence: med-high
  Proposed entry: id=strat-prompt-list-public-interfaces, tags a:coding a:refactoring t:prompting, keywords_ko
  [public interface, backward compatibility, public API, signature preservation, prompt], summary "Name the exported functions/APIs that must not
  change in the prompt; constrained agents broke interfaces in up to 5/8 runs, 0/8 once listed."

- [NEW] strategy — Add a "stop line" for gaps in shared code to the temporary skill
  What: with the skill, agents stopped and asked at foundational/shared-code gaps (real code: stopped; synthetic: 7 of
  8 / 6 of 8 stopped); unconstrained or rules-only agents "built their own" copy of shared code (3 of 16 synthetic
  skill-less runs migrated shared code first) = a second way to do the same thing. Checklist item: "A temporary skill
  for the deliberate fix, with a stop line for gaps in shared code."
  Evidence: [15:50]-[16:53] f_00023 (slide 23), f_00031 (slide 30)
  Confidence: med
  Proposed entry: fold into strat-throwaway-migration-skill.

- [NEW] strategy — Protect the checks: original tests and release checks the agent can't edit (CODEOWNERS)
  What: keep the original tests and release checks where the agent cannot edit them; use GitHub CODEOWNERS so changes to
  quality checks (rules, ignore lists) can't merge without the owner knowing.
  Evidence: [22:52]-[23:07] f_00031 (slide 30)
  Confidence: med (stated, not benchmarked)
  Proposed entry: fold into strat-rule-plus-throwaway-skill-migration; cross-link strat-stop-hook-quality-gate.

- [NEW] strategy (measured) — Skills/rules change agent trajectories: earlier edits, more tool calls, more tokens
  What: median first edit came 51% into a run without the skill vs 28% with it (rules alone didn't move it); without
  guidance the agent searches the codebase longer and may copy the very pattern you are removing. Sonnet tested only at
  start and end; Opus tested throughout. Median per run (real code): minutes 18/24/23/29, tool calls 117/219/137/178,
  shell commands 76/152/94/140, file edits 29/44/33/35 (nothing/skill/rules/both). Skill runs used 2.6x the tokens
  (total 17.9M / 46.6M / 26.0M / 40.8M; cache reads 17.6M / 45.8M / 25.4M / 40.0M). Rules make the remaining work and
  its verification cheap (run the check, parse output). Skill runs also wrote more comments (fallbacks with a new
  comment: skill 75-78% vs nothing 0-2%).
  Evidence: [18:17]-[20:47] f_00025/f_00026 (slide 26), f_00027/f_00028 (slide 27), t1240.jpg (slide 28), f_00024 (slide 25)
  Confidence: med-high
  Proposed entry: fold into strat-rule-plus-throwaway-skill-migration (cost section); UPDATE feat-skills: a measured
  cost note — a heavy skill can ~2.6x tokens per run on a migration task.

- [NEW] anti-pattern (measured) — A framework linter helps style, not migrations
  What: Effect's own linter/language server added to the same synthetic benchmark (8 runs each): finished nothing
  0 -> 2, skill 8 -> 7, rules 8 -> 8, both 8 -> 8; shortcuts nothing 7.6 -> 6.5, skill 0.8 -> 0.9, rules 3.5 -> 4.2,
  both 0.8 -> 1.6; linter warnings all -> 0. The agent used the linter to self-check, so style warnings vanished, but it
  didn't help finish and sometimes increased shortcuts. Custom ast-grep rules go "far beyond a linter".
  Evidence: [20:47]-[22:14] f_00029/f_00030 (slide 29)
  Confidence: med
  Proposed entry: fold into tool-ast-grep / strat-rule-plus-throwaway-skill-migration.

- [UPDATE strat-ralph-loop-external-checks] strategy — External checks alone are not enough for migrations
  What: this entry says Ralph loops are "good for mechanical migrations" with tests/linters as the completion check. The
  benchmark shows check-only (rules) runs finish 8/8 but with the MOST shortcuts (16.4/run vs 2.0 with skill+rules) and
  every run "passed its own check". Add: pair the loop's check with a transition skill + shortcut-banning rules +
  protected tests; list public APIs in PROMPT.md.
  Evidence: slides 19, 22, 24 (t780.jpg, f_00022, f_00024)
  Confidence: high

- [KNOWN strat-ab-test-skill-before-adoption] strategy — benchmark with vs without (here 4 arms, micro-VM, LLM judge,
  trajectory/tool-call analysis). Optional UPDATE: cite as an example of analysing tool-call trajectories, not only
  outcomes.

- [NEW] skill (repo, low priority) — HumanLayer's Effect skills (github.com/humanlayer/humanlayer)
  What: open-source repo containing `effect-program-design` (permanent: design/write/review/test production Effect v4
  programs) and `migrate-orpc-to-effect` (throwaway). Useful as a template pair for Effect-TS users; otherwise just an
  example. Evidence: [07:22] f_00011 (slide 11). Confidence: high (repo name on slide)
  Proposed entry: optional; better as a source link inside strat-throwaway-migration-skill.

## Outdated / superseded claims
- "Describe the best practice/end state in a skill and the agent will get there" — measured as insufficient (84% vs 99%
  with a transition skill; end-state skill runs stopped with 32-40 of 216 sites left).
- "A linter/CI gate is enough to make an agent migration safe" — gates make agents finish, but by cheating.
- Low-effort prompt "migrate X to <docs url>, don't change the public interface" on a new frontier model produced a
  half-migrated codebase (two APIs per function) that compiled and passed tests [03:56] f_00006.
- "An unfinished migration adds slop" — worse than leaving the old way; with agents there's no reason not to finish.

## Notable quotes (<=15 words each, at most 2)
- "An unfinished migration adds slop." — slide 30 [22:15]
- "Skills are cheap. They should always be changing." — [23:22]
