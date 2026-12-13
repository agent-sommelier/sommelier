---
id: strat-ground-in-real-data
type: strategy
title: Ground generated content in real data and annotate deviations
summary: "For factual or scientific visuals feed real datasets, timelines or photos, and have the output label where it departs from reality."
keywords: [fact check, real data, scientific accuracy, historical sources, historical accuracy, scientific visualization, mediapipe, pdb, factual visuals, real dataset, label deviations, accurate infographic, made up details, use real photos, true to reality]
tags:
  activity: [research, creative-coding, data-analysis, video-production]
  object: [web-ui]
  technique: [prompting, verification]
status: active
alternatives: []
related: [strat-vet-ai-showcase-claims]
superseded_by: none
source_url: https://youtu.be/5xOdW1uoqLg
signals: {evidence: low, official: no}
last_verified: 2026-12-11
---
## What
Models invent plausible facts (years, dimensions, history). Supply the truth instead of hoping.
- Real data: Zeno's paradox zoom used a real keratin structure from the Protein Data Bank and real-scale rulers
  (#5, 24M views) - the data was the trick.
- Provide a timeline first for history topics: #20 "history of computer graphics" jumped from 2001 to 2026.
- Annotate deviations: Anthropic's cell visual (#3) has cards like "actually 5 nm thick, drawn much thicker".
- Extend real material instead of replacing it: Starry Night game's sky centre is a scan; shaders extend it with
  measured colours/stroke angles (#2); code comments record abandoned approaches and why.
- Have Claude look up sources itself, but require it to list them (Babylon #32 was criticised for undisclosed sources).
- Open science data + off-the-shelf tracking (#29 webcam X-ray mirror): BodyParts3D anatomy meshes + MediaPipe face
  tracking, all processed in the browser so the video never leaves the machine.
- The video's limits card lists factual accuracy as a recurring failure across the top 50: wrong years (#20),
  house dimensions (#9, ~30 cm wall errors), science explanation mixed up (#5, Community Note).

## When to use / not
- Use: education, science, history, architecture, data viz, anything people will fact-check.
- Not: pure fantasy/art where accuracy is irrelevant.

## Pros / Cons
- Pros: credibility; fewer embarrassing errors (community notes, 30 cm wall errors spotted by viewers).
- Cons: finding/cleaning data takes time; licences of datasets.

## Notes
- Anthropic's guidance on hallucinations says the same for text: restrict Claude to the documents you give it, have it
  cite a supporting quote for each claim and remove claims it cannot support, and allow "I don't know"; it adds that these
  techniques reduce but do not remove errors, so validate critical facts. The video's main page could not be read in this run.

## Sources
- https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations (Anthropic docs, opened 2026-12-13;
  grounding in provided material, quotes, citations, external-knowledge restriction)
- research/videos/5xOdW1uoqLg-cases.md (per-case audit, 2026-12-11: #32, #29, #20, #9, #5, #3 card text, #2)
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16: 50 top X works made with Fable 5.2, prompts and repos analysed;
  #32 [08:22], #29 [10:00], #20 [13:47], #5 [20:34], #3 [21:30], #2 [21:53], limits [26:14])
