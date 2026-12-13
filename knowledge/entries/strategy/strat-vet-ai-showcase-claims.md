---
id: strat-vet-ai-showcase-claims
type: strategy
title: Vet viral AI showcase claims before adopting a technique
summary: "Before copying a viral AI build, check reproducibility, hidden prep/cost, prompt-vs-result mismatch, other tools' share, factual accuracy."
keywords: [verify claims, exaggeration, showcase, reproducibility, hidden costs, check sources, viral, credibility, viral claims, too good, viral demo, is it real, fake demo, overhyped]
tags:
  activity: [research, meta]
  object: [knowledge-base, social-media]
  technique: [verification]
status: active
alternatives: []
superseded_by: none
source_url: https://youtu.be/5xOdW1uoqLg
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Checklist (the video's six limits + its per-work badges) for any "built with Claude in N minutes" post, including
this ontology's own research:
1. Reproducible? Open requests give very different results for the same prompt (#50, #11, #20) - prefer works
   that share the exact prompt.
2. Hidden prep and cost: only the render cost disclosed (#10 $5.75), "10 minutes" after undisclosed prep (#17),
   "30 minutes" doubted (#27, #47). Typos inflate numbers (#34 "4.5B tokens" was 450M).
3. Claim vs evidence: shared prompt contradicts the video (#30: "no violence", video shows shooting), demo account
   (#7); no link or code = unverifiable. Only 21/50 shared a play link, repo or download.
4. What the model can't do: it cannot hear - music-heavy works drew audio criticism unless a human picked songs.
5. Factual accuracy: wrong years, dimensions, science (#20, #9, #5).
6. Whose work is it: video/3D/music by other tools (#44, #15, #12); human finishing (#21 team artist).
7. Labels and framing: model-version label errors in the clip (#42 shows "Fable 5.5", the post says 5.2); in-film UI
   that looks like a prompt but is film content (#10 "Build a world no one has seen..."); "one-shot" claims that
   continued an earlier conversation (#4); summarised prompts presented as the real one (#42 company-blog summary).
Also flag: promo posts by tool vendors, hype wording ("Rockstar 8 years vs Fable 7 days"), Community Notes.

## When to use / not
- Use: weekly ontology research, deciding whether a technique/tool deserves an entry, judging X/YouTube demos.
- Not: official docs and changelogs (verify facts there directly instead).

## Pros / Cons
- Pros: filters hype cheaply; keeps entries evidence-based; favours techniques with shared prompts/repos.
- Cons: may discard genuine but undocumented techniques - keep those as `watch` instead.

## vs alternatives
- strat-ground-in-real-data: the build-side counterpart (feed real data so outputs survive fact-checks).

## Notes
- The same failure kinds are named in the research literature: single runs and chosen settings hide variance (best and worst
  of 10 runs differ by about 10% on one benchmark), results that cannot be reproduced, and demos that overclaim from narrow
  tests (Leech et al., arXiv 2407.12220).

## Sources
- https://arxiv.org/html/2407.12220v2 (Leech, Vazquez, Kupper, Yagudin, Aitchison, "Questionable practices in machine learning",
  v2 2024-10-30; overclaiming, cherry-picking, irreproducibility; not about social-media demos specifically)
- research/videos/5xOdW1uoqLg-cases.md (per-case audit of all 50 works with badges and caveats, 2026-12-11)
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16; badges on work cards, #30 [09:37], #8 hype flag [18:47]-[19:44],
  numbers [23:21], limits [26:14]-[26:44])
