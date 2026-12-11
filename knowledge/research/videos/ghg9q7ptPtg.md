# Claude Code Review, explained — Claude (official) (2026-12-10, 6:57, 97,577 views) — https://www.youtube.com/watch?v=ghg9q7ptPtg
Trust: official Anthropic; interview with Morgan and Qing who lead the Code Review team (surnames not shown). Signal quality
4/5: concrete internal metrics with cited sources (slide footnotes), an explicit, reusable method for tuning any AI review
system, and the exact admin path to enable it. Many slides fade; 32 extra frames under scratchpad/extra/ghg/ (m1-m4.jpg).
Product page: https://claude.com/product/code-review (Team and Enterprise plans). Disclaimer on screen: "Code Review uses AI
and may miss bugs, security vulnerabilities, or other issues."

## Items
- [UPDATE feat-code-review] feature — Code Review (managed GitHub service): enablement path and defaults
  What: Turn on per repo in claude.ai admin: "Claude Ship (Beta)" -> Organization settings > Claude Ship > "Review" toggle
  (URL shown: claude.ai/admin-settings/claude-ship). By default it focuses on bugs that would break production. Steer
  what it flags or skips with team rules in a `REVIEW.md` file ("Add a REVIEW.md" shown). Recommended rollout: one repo,
  add more once you trust findings. Team/Enterprise only. Ontology has the GitHub app but not the Claude Ship admin path
  or the production-bug default focus; it ties feat-code-review to feat-ship-steward (Claude Ship umbrella).
  Evidence: [06:31-06:48] extra/ghg/g393.jpg, g400.jpg; sheet_006 frame 2  Confidence: high
  Proposed entry: (update) add admin path + REVIEW.md steering + rollout; keywords_ko Claude ship, review settings, REVIEW.md

- [UPDATE feat-code-review] feature — How it works: finder agents + verifier agents with consensus; severity-ranked output
  What: Several agents check each PR. Finder agents search through different "lenses"; verifier agents check each finding:
  is it legit, does it genuinely matter, is it a nit, did it exist before this PR. A finding is kept only if enough
  verifiers agree. Output: e.g. "Found 5 candidates, confirmed 3", ranked by severity (red bug, yellow nit, purple
  pre-existing issue). Reads the diff and the surrounding code.
  Evidence: [00:20-00:40] extra/ghg/g024-g033.jpg; [04:35-04:59] sheet_004  Confidence: high
  Proposed entry: (update) "How it works" paragraph.

- [UPDATE feat-code-review] feature — Re-review behaviour after fixes
  What: After a fix, Code Review focuses on what changed (not re-flagging code present since round 1); when it finds a bug it
  hunts for more of the same pattern across the PR so the author fixes them in one go.
  Evidence: [04:03-04:18] extra/ghg/g264.jpg-g290.jpg ("order.price * 100" pattern fan-out, "Verify")  Confidence: high

- [NEW] strategy — Tuning an AI review system with three numbers (incident-bug recall, action rate, rounds-to-pass)
  What: (1) Build an eval from your own past PRs whose bug caused an incident; count how many the reviewer catches (incidents
  are what change team behaviour, not "every issue under the sun"). (2) Track what engineers do with each finding: fixed it /
  said it was wrong / decided it didn't matter -> guards against "flag everything" gaming recall. (3) Count review rounds
  until a PR passes (agent authors fix whatever is flagged, so loops can run away). Tune one change at a time and keep only
  what improves those numbers. Use repo-level REVIEW.md for org-specific rules instead of baking them into the base reviewer
  (avoid overfitting to your own evals).
  Evidence: [02:24-03:48] sheet_002/003; [05:23-05:43]; [05:58-06:16] (lessons recap)  Confidence: high
  Proposed entry: id=strat-review-system-eval-metrics, tags a:code-review a:testing a:ai-engineering o:codebase o:github
  t:verification t:subagent, keywords_ko [review evaluation, review quality measurement, incident, review bot tuning, false positives, review rounds], summary "Tune
  AI code review with an eval of past incident bugs, the share of findings acted on, and rounds-to-pass; change one thing
  at a time."

- [NEW] anti-pattern — Many uncoordinated review bots per PR / unbounded review-fix loops
  What: Internally, a single PR had "half a dozen or up to ten different bots" stomping on each other and disagreeing. When
  both author and reviewer are agents, review->fix cycles ran "dozens and up to 50 rounds" with severe intent drift (final
  code far from the PR's intent); most repeated flags were code present since round 1. Fix: one coordinated reviewer,
  diff-focused re-review, pattern fan-out, round count as a metric.
  Evidence: [01:23-01:43], [03:33-04:09]  Confidence: high
  Proposed entry: fold into strat-review-system-eval-metrics ("Not / pitfalls"); also note in strat-writer-reviewer-simplify-pass
  and strat-ralph-loop-external-checks (loop drift risk).

- [UPDATE feat-code-review] feature — Published internal metrics
  What: Anthropic monorepo changes merged per day ~2,500 (May) -> 30,000+ peak (Sep) [source: "Redesigning source control at
  Anthropic", Oct 13 2026]. Internal PRs passing after one round 65% -> 78% after the diff-focus/pattern changes [source:
  "How the Claude Code team does code review", Oct 15 2026]. <1% of findings marked incorrect by engineers as of March
  [source: "Bringing Code Review to Claude Code", Mar 9 2026]. Claude Code codebase Jun->Sep: merged PRs more than doubled
  while share reverted dropped >40% [Oct 15 2026 post]. Example "your reviewer" slide: caught issues map to would-be incidents.
  Evidence: [01:01-01:10] extra/ghg/g065/g070; [04:20-04:28] g226; [05:02-05:15] g296-g314  Confidence: high (vendor metrics)

- [KNOWN strat-writer-reviewer-simplify-pass / feat-code-review] strategy — Good review = breaks existing feature, security hole,
  doesn't do what PR says, violates team standards; surface actionable problems without burying them under nits
  Evidence: [02:00-02:21] extra/ghg/g125-g140.jpg ("Any user can read any order", "Team rule: no customer data in logs")  Confidence: high

## Outdated / superseded claims
- Human "LGTM" skims of 1,000+ line PRs as the review gate -> not viable at agent-scale code volume. [00:00-00:19]
- Rolling your own multiple review bots per PR -> replaced internally by one managed multi-agent reviewer. [01:28-01:43]

## Notable quotes (<=15 words each, at most 2)
- "what is something that we would actually do differently if we caught" — Code Review team [02:54]
- "we saw some really crazy intent drift" — Code Review team [03:55]
