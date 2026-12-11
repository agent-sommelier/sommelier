---
id: strat-reference-image-first-build
type: strategy
title: Reference image first then build exactly that
summary: "Generate or pick a target image (or style examples) first, then ask Claude to recreate it exactly in code and only point out what looks off."
keywords: [reference image, image first, mockup, lock style, copy this design, attached image, reference picture, mockup first, match this image, recreate this screenshot, style reference, looks like this, screenshot to code, image to ui]
tags:
  activity: [design, frontend, creative-coding]
  object: [web-ui]
  technique: [prompting, verification]
status: active
alternatives: [strat-spec-prompt-priorities-done-condition]
superseded_by: none
source_url: https://youtu.be/5xOdW1uoqLg
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Pictures carry colour, layout and mood far more precisely than words, so let an image be the spec.
1. Make the target screen with an image model (Midjourney etc.) or collect 3-10 reference images of the style.
2. Prompt in two lines: reference + goal + tech, e.g. `@target.png Make a three.js game that looks exactly like this.`
3. Iterate by pointing only at differences ("the sky is too saturated, the hull is too small"), not by re-describing.
4. For a style, lock it first with several example images, then build features.
Fill-in templates from the video:
- "Using [attached image] as reference, make a game playable in three.js." (template 1-1). #47 anatomy: image-AI
  prompt "Generate a Game UI of a FPS taking place in an alien planet, bright colors", then "Use this image and make
  a playable Game in 3js." - the image carries colour and layout; text says only what to make and which tech
  (effort medium, ~$13 API-equivalent claimed).
- "Recreate [reference image] exactly in three.js code. Use no external image, model or sound files." (template 4-2,
  #18: Midjourney ref, one HTML file, 12 h; revisions only point at what looks off).
- "Style examples: [several images/links]. Lock this style first, then start. You own it alone from start to end."
  (template 3-3, #23: "One agent owning the whole thing end-to-end is the best pattern here") - don't burn tokens
  building the unwanted style.
Web redesign variant (Metics Media): after content and real photos exist, save screenshots of designer sites
(Dribbble, Land-book, Awwwards, SiteInspire, Behance) in `References/`; prompt with file names, the element you like
in each, one main guide per section, "Use them for layout ideas only, and keep my own content, photos and
branding", and "ask me questions first". Exclude References/ from the deploy.
Leon Lin's variant (taste-skill/Cook author, via AI Labs): short prompt + 9-12 reference images, "same quality and
feel in your own style, not a copy". Sources: Dribbble crops of the part you want, mcp-design-reference-archives
(Inspo, awwwards-mcp), "name a similar app" so the agent searches, or skill-agent-browser to scroll, screenshot and
record a live site's motion.
Three directions first: "build three html designs for a landing page for <app> and open them in a viewer to view
side by side" -> `designs/index.html` with Desktop 1440 / Tablet 1024 / Mobile 390 toggles + a/b/c pages (9 min);
pick one, tweak, then build the real app. A mockup is cheaper to change than a built app (hallmark does a 1-of-3
theme pick inside its skill).
Targeted feedback: never "make it better" - name the exact colour/element and the change, or send an annotated
screenshot; if you lack the words, ask the agent to describe the section's layout, fonts and colours, then use its
words to request the change.

## When to use / not
- Use: UI, landing pages, games, 3D scenes, slides - anything with a visual target.
- Not: logic-heavy work with no visual output; when you have no taste reference yet (use brainstorming first).

## Pros / Cons
- Pros: tiny prompt; far fewer revision rounds; works at medium effort.
- Cons: Claude matches the reference, including its flaws; copyright of reference images; image != interaction spec.

## vs alternatives
- strat-spec-prompt-priorities-done-condition: text spec with numbers; prefer when behaviour/performance matter more than look. Combine both.

## Sources
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16: 50 top X works made with Fable 5.2, prompts and repos analysed;
  #47 [01:37], template 1-1 [04:30], #23 [12:10], template 3-3 [13:13], #18 [14:34], template 4-2 [17:45], anatomy [24:21])
- https://code.claude.com/docs/en/best-practices (give Claude images/screenshots as targets)
- https://www.youtube.com/watch?v=dSBMdZtIsnk (Metics Media, 2026-11-20; [20:27]-[22:28])
- https://www.youtube.com/watch?v=-bv2xKQzZio (AI LABS, 2026-11-12; refs [00:53]-[03:30], 3 mockups [03:39]-[04:56], feedback [11:11]-[11:50]; detail in research/videos/-bv2xKQzZio.md)
