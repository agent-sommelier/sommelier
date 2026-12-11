---
id: tool-creative-asset-generators
type: tool
title: Creative asset generators paired with Claude (3D, video, music, images, GPUs)
summary: "Generators called from Claude: Tripo 3D, Seedance video, Suno/ElevenLabs audio, Midjourney refs, World Labs splats, rented GPUs."
keywords: [assets, asset generation, 3d generation, video generation, music generation, tripo, suno, midjourney, seedance, world labs, generate images, text to 3d, ai music, voiceover, rent gpu]
tags:
  activity: [creative-coding, video-production, game-dev]
  object: [3d, audio, music]
  technique: [mcp, cli]
status: active
alternatives: []
implements: [strat-claude-director-specialist-generators]
superseded_by: none
source_url: https://youtu.be/5xOdW1uoqLg
signals: {evidence: medium, official: no}
last_verified: 2026-12-11
---
## What
Interchangeable specialist tools that 15 of the video's top 50 Claude works combined with Claude (versions as shown
in Nov 2026; creator claims). Claude writes their prompts, calls them via MCP/CLI/API and assembles the output.
| need | tools seen | example |
|---|---|---|
| 3D characters/models | Tripo (image/text -> 3D) | #16, #33 ("use Tripo models for ~90%"), #34, #36 |
| 3D spaces | World Labs Atlas (3D Gaussian splats from an image) | #15 hand sketch -> walkable three.js |
| video | Seedance 2.5 (via filmera.ai MCP), Jimeng CLI | #44 storyboard -> animation, #12, #34 |
| music / SFX / voice | Suno v6 (songs), ElevenLabs (music, SFX) | #12, #16; #10, #36, #38 |
| reference images | Midjourney, GPT Image | #18, #12, #47 (any image AI) |
| Blender pipeline | Higgsfield MCP + Blender, mcp-blender | #38, #42; #33 |
| Blender-based 3D editor | Mixar (vendor drove it with Fable 5.2; promo, method undisclosed, team artist directed) | #21 |
| GPU rendering | RunPod (10 GPUs, 51 min, $5.75), Hugging Face Jobs | #10; #37 |
| real data / tracking | MediaPipe + BodyParts3D, Protein Data Bank | #29; #5 |
| website photos (sponsored) | Artlist MCP (remote connector; Seedream 5.0; quotes credits, waits for approval) | site build: Claude writes the image brief, QCs the batch, makes compressed web copies |

## When to use / not
- Use: games, films, 3D scenes where hand-coding assets would burn hours of tokens or look worse.
- Not: when "everything procedural / no external files" is the point (#18, #39) or licences are unclear.

## Pros / Cons
- Pros: far better assets than code-drawn ones; Claude stays the integrator.
- Cons: each tool = extra account, API key, cost and licence terms; hidden cost (showcases often disclose only
  Claude or only render cost); outputs vary run to run.

## vs alternatives
- strat-claude-director-specialist-generators: the working pattern for using these tools.
- mcp-blender: Blender bridge that itself wraps Tripo, Hunyuan3D, Rodin, World Labs and Poly Haven.
- Skills measured in an A/B (Nov 2026): skill-sprite-gen (2D sprites via an image model), skill-img2threejs (photo ->
  code three.js model), skill-logo-design (logo + favicon/app-icon kit), skill-blender-skills (QA-checked meshes).

## Notes
- Verify each tool's current MCP/CLI before wiring it up; several were used through vendor MCPs (filmera.ai,
  Higgsfield) seen only in promo posts.
- kie.ai (aggregator API over many image/video models) and Higgsfield used for carousel visuals with the rule "only if
  nothing real": primary-source screenshots and real clips first, generated media last (strat-sns-self-improving-content-loop).
  Photoreal AI media of real people/news needs Meta's "AI info" label.
- SFX alternative that is recording-based and local: skill-earshot.
- Hosting: spawn.co publishes browser games made with Claude (#48 voxel engine, #23 mirror Earth; many reports
  that #23 fails to load).

## Sources
- research/videos/5xOdW1uoqLg-cases.md (per-case audit, 2026-12-11: tool badges per work, #21 Mixar, #48/#23 spawn.co)
- https://youtu.be/5xOdW1uoqLg (Boss Only Talks, 2026-11-16; numbers card [23:21], tool chains on cards #44 [02:43],
  #42 [03:29], #38 [05:52], #33 [07:58], #15 [15:37], #12 [16:51], #10 [18:19])
- https://www.youtube.com/watch?v=dSBMdZtIsnk (Metics Media, 2026-11-20; Artlist MCP [15:09]-[20:05], sponsored)
- https://www.youtube.com/watch?v=9gZXj1dqp40 (Nate Herk, 2026-11-27, sponsored by Blotato; Build step diagram [02:41]-[02:47])
