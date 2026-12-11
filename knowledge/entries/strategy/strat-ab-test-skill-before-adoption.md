---
id: strat-ab-test-skill-before-adoption
type: strategy
title: A/B-test a skill, plugin or MCP before adopting it
summary: "Run same prompt with/without the skill (same model/effort, 3 runs, median), grade objectively, report time/cost; stars don't predict effect"
keywords: [compare skills, evaluate skill, skill test, ab test, skill effectiveness, comparison test, adoption decision, a/b test skill, skill worth it, try before adopting, without the skill, does it help, before installing, measure improvement]
tags:
  activity: [meta, testing]
  object: [claude-code]
  technique: [skill, plugin, verification]
status: active
alternatives: [strat-harness-subtraction-per-model]
related: [strat-kb-usage-telemetry-evals, strat-anthropic-skill-authoring, strat-lean-installed-skill-set, strat-vet-third-party-skills, strat-ai-ui-tells-checklist, strat-rule-plus-throwaway-skill-migration, strat-llm-app-evals, strat-fair-model-comparison]
superseded_by: none
source_url: https://youtu.be/fuNsKrTZTEQ
signals: {evidence: high, official: no}
last_verified: 2026-12-11
---
## What
Protocol from a controlled test of 13 popular GitHub skills/MCPs (Opus 5.5, effort high, Nov 2026):
1. Two clean Claude Code setups that differ only by the candidate; same one-line prompt, same model/effort, no steering.
2. 3 runs per side, report the median (single runs are noisy).
3. Grade with an objective check fixed in advance: hidden test suite, defect count (e.g. overlapping faces),
   a fixed checklist (strat-ai-ui-tells-checklist), measured load time, deliverables present.
4. Report the "price" separately from the verdict: time x and API-equivalent cost x vs baseline.
5. Verdict per task type (big / small / none); install only for the task types where it is "big".

## Measured results (verdict; time x / cost x vs plain Claude)
| candidate | domain | verdict | price |
|---|---|---|---|
| skill-img2threejs | photo -> three.js | big (1 run) | 4x / 4.9x |
| skill-threejs-game-skills | browser game | small | 2x / 1.9x |
| mcp-godot-ai | Godot | small | 1.1x / 1.3x |
| skill-logo-design | logo kit | big | 3.6x / 4.6x |
| skill-sprite-gen | sprite sheet | big (1 run) | ~1x / 1.8x + Codex |
| mcp-blender | Blender crate | none (worse) | 0.6x / 0.9x |
| skill-blender-skills | Blender crate | big | 2.3x / 2.2x |
| skill-anthropic-frontend-design | cafe site | big | 2.1x / 2.6x |
| skill-taste-skill | cafe site | big (1 run) | 3.1x / 6x |
| skill-hallmark | cafe site | big (1 run) | 2x / 4.6x |
| mcp-chrome-devtools | perf fix | small | slightly cheaper |
| plugin-superpowers | feature + tests | small | 1.7x / 2.4x |
| skill-ponytail | feature, minimal diff | big | cheaper |
Overall 8 big, 4 small, 1 none. Most "big" ones cost 2-6x, so install per task type, not globally.

## When to use / not
- Use: before installing any popular skill/plugin/MCP for repeated work; when two candidates solve the same need.
- Not: one-off tasks where the install itself costs more than the work.

## Notes
- Stars did not predict effect: the 38k-star Blender MCP made output worse; superpowers (300k+) only "small".
- Check telemetry defaults before adopting: godot-ai, mcp-blender and chrome-devtools-mcp send anonymous usage
  stats by default (opt-out flags in each entry).
- Opus 5.5 already packages outputs well without skills ("Claude does this without skills now" [08:09]), so
  measure against a current-model baseline, not memories of older models.
- n<=3 and one prompt per domain: treat numbers as direction, re-run on your own task before adopting.
- Richer design example: 4 arms (nothing / skill / rules / both), micro-VM, same short prompt, LLM judge per site,
  plus trajectory analysis (time to first edit, tool calls, tokens) - a skill can be right yet cost 2.6x tokens
  (strat-rule-plus-throwaway-skill-migration).
- Same lesson from a Korean creator listing 8 viral skills: don't install them all; pick per job (most hyped skills
  he tried were deleted).
- Official harness: `claude plugin eval` (feat-plugin-eval) runs this protocol for a plugin or skills directory - cases with graders, 3 runs with vs without (WITH / W/OUT / delta), HTML report, CI gate. Prefer it over hand-built setups; keep the manual protocol for MCP-only candidates or cross-tool comparisons.

## Sources
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25; method [00:26]-[00:48], verdict table [17:27]-[17:52])
- https://www.youtube.com/watch?v=BLXKd0IUqM8 (AI Engineer, 2026-12-07; [12:17]-[20:47])
- https://www.youtube.com/watch?v=4vMut4ZEUoY (Onkeuteuri, 2026-12-08; [09:24]-[09:33])
