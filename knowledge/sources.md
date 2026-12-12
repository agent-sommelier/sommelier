# Sources the weekly job re-checks

Detailed source entries live in `entries/source/src-*.md`; this is the quick list. Add new good sources here.

## Weekly checklist
Every weekly run opens each of these and names each id in the report's Research log, as checked or as failed (with the
reason). Add a line when a place proves worth a weekly look (next free id); never reuse an id.
- S01 Claude Code changelog: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
- S02 Claude Code docs, index of pages: https://code.claude.com/docs/llms.txt
- S03 Anthropic news: https://www.anthropic.com/news
- S04 Anthropic engineering: https://www.anthropic.com/engineering
- S05 Claude blog: https://claude.com/blog
- S06 Claude app changelog: https://claude.com/changelog
- S07 Model deprecations: https://docs.claude.com/en/docs/about-claude/model-deprecations
- S08 Claude developer platform, index of pages: https://platform.claude.com/llms.txt
- S09 Anthropic skills: https://github.com/anthropics/skills
- S10 Official plugins: https://github.com/anthropics/claude-plugins-official
- S11 Skill rankings (to find names, not to judge): https://www.shareuhack.com/en/tools/claude-skills-ranking
- S12 MCP registry: https://registry.modelcontextprotocol.io
- S13 GitHub, new and fast-growing SKILL.md / Claude Code repositories (search)
- S14 Hacker News, Claude Code threads of the week (search)
- S15 Reddit r/ClaudeCode and r/ClaudeAI, top of the week (often blocked: say so)
- S16 Independent blogs and measured comparisons of the week (search)
- S17 Problems of the week: security reports, outages, abandoned or hijacked skills, plugins and MCP servers (search)
- S18 Videos worth queueing for a local session (search by title; the content cannot be opened in the cloud)

## Official
- https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md
- https://code.claude.com/docs (release notes, features)
- https://www.anthropic.com/news · https://www.anthropic.com/engineering · https://claude.com/blog
- https://docs.claude.com/en/docs/about-claude/model-deprecations
- https://github.com/anthropics/skills · https://github.com/anthropics/claude-plugins-official
- Official Claude YouTube channel (monthly recaps, explainers; see src-claude-youtube-official)
- https://platform.claude.com/docs/en/managed-agents/overview (Managed Agents, dreams, permission policies)
- https://platform.claude.com/llms.txt (API feature pages: tools, structured outputs, Files, citations, batch, evals)
- https://code.claude.com/docs/en/costs · /plugin-evals · /plugins/code-intelligence · /github-actions (usage, evals, LSP, CI)
- https://support.claude.com/en/articles/11647753-understanding-usage-and-length-limits (plan limits)
- Session skill listing in Claude desktop (app-provided `anthropic-skills:*`, `dataviz`, installed plugins) - compare with entries
- Subagent model/effort and settings-advisor facts (re-check when CHANGELOG mentions subagents, effort, permission modes):
  https://code.claude.com/docs/en/sub-agents.md · /model-config · /permission-modes · /desktop · /computer-use · /chrome ·
  /workflows; https://platform.claude.com/docs/en/build-with-claude/effort · /about-claude/pricing;
  https://www.anthropic.com/engineering/multi-agent-research-system (research cost tiers)
- Desktop session tool descriptions (Agent tool `model`/`effort`, `ccd_settings`, `set_session_*`) - local sessions only;
  compare with feat-subagents and feat-settings-what-claude-can-change

## Vendor docs for production/integration gaps (round-1 coverage, 2026-12-11)
- https://www.canva.dev/docs/connect/canva-mcp-server-setup/ (Canva AI Connector)
- https://elevenlabs.io/docs/eleven-agents/operate/hosted-mcp (ElevenLabs hosted MCP; old repo archived)
- https://developers.google.com/youtube/v3/docs (upload quota, captions, thumbnails)
- https://zapier.com/mcp · https://github.com/zapier/mcp (Zapier MCP and plugin)
- https://github.com/tavily-ai/tavily-mcp · https://github.com/brave/brave-search-mcp-server · https://github.com/perplexityai/modelcontextprotocol
- https://www.canva.dev/docs/apps/mcp/access/ · /tools/ (Canva MCP plan gating per tool; help page refuses automated fetch)
- https://docs.zapier.com/mcp/overview/usage (Zapier MCP task billing; changes 2027-01-05)
- https://support.google.com/youtube/answer/72431 (thumbnail size/file limits)

## Vendor docs added in round 2 (productivity, onboarding, SNS insights, translation, observability; 2026-12-11)
- https://support.claude.com/en/articles/10166901-use-google-workspace-connectors (Gmail/Calendar/Drive connector abilities)
- https://claude.com/connectors (directory: Fireflies, Granola and other meeting/productivity connectors)
- https://code.claude.com/docs/en/common-workflows · /large-codebases · /sub-agents (codebase onboarding recipe, Explore)
- https://developers.facebook.com/docs/instagram-platform/insights (Instagram API insights metrics, permissions, deprecations)
- https://github.com/DeepL/deepl-mcp-server (official DeepL MCP; remote server option)
- https://langfuse.com/integrations · https://github.com/Arize-ai/phoenix (LLM observability)

## Install-deciding primary files (round-5 accuracy fixes, 2026-12-11)
- Plugin `hooks/hooks.json` + README in its repo (hook events, per-turn model calls, first-run installs), e.g.
  anthropics/claude-plugins-official plugins/security-guidance and plugins/claude-security/CI.md - not the blog post
- https://storybook.js.org/docs/ai/connect (source: storybookjs/storybook docs/ai/*.mdx; renderers, skills vs MCP) and
  npm `@storybook/addon-mcp` peer range
- https://code.claude.com/docs/en/claude-code-on-the-web · /remote-control (`--cloud`, `--teleport`, unsupported auth/providers)

## Ecosystem directories / leaderboards (trust signals only, not decision criteria)
- https://www.shareuhack.com/en/tools/claude-skills-ranking
- https://mcpmarket.com/ko/tools/skills/leaderboard
- https://registry.modelcontextprotocol.io

## Community
- User-provided video: https://youtu.be/5xOdW1uoqLg (per-case audit of all 50 works: research/videos/5xOdW1uoqLg-cases.md)
- https://youtu.be/fuNsKrTZTEQ (Boss Only Talks, 2026-11-25: controlled A/B of 13 popular skills/MCPs; see src-youtube-boss-only-talks)
- https://youtu.be/6rgRkP3kqXk (To The J (TTJ), 2026-11-11: unslop applied to 3 live products; practitioner, sells a class)
- https://youtu.be/AnUH-wLTizU (AI Engineer channel, Philipp Schmid talk 2026-11-11: harness subtraction, tokens per solved task; Gemini-measured)
- https://youtu.be/FXmf7Du3564 (Honjaps, 2026-11-20: claude.ai/Cowork/Claude Code usage map; claims verified against claude.com changelog)
- https://claude.com/changelog (claude.ai / Cowork feature launches - check weekly)
- AI Engineer YouTube channel (conference talks on agent harnesses/evals; vendor speakers - check numbers' model)
- https://www.youtube.com/watch?v=vlfCjWuv4es (AI Engineer, Lydia Hallie/Anthropic 2026-11-12: Rethinking Claude Code Best Practices; official)
- https://www.youtube.com/watch?v=_uyN-ie7L9g (AI Engineer, CJ Avilla/Anthropic 2026-11-10: Machine Trust - agent trust layers; official)
- https://www.youtube.com/watch?v=0RF9ml43ups (Nate Herk, 2026-11-22: prompt-cache rules relayed from Thariq Shihipar's claude.com posts; practitioner, verify against code.claude.com/docs/en/prompt-caching)
- https://www.youtube.com/watch?v=4d6OK7IGdBU (Ben AI, 2026-11-10: 6 token-saving mods; closed zip behind email sign-up - ideas only, never install unreviewed)
- https://www.youtube.com/watch?v=jz9mcLTkeUc (Parker Prompts, 2026-11-17: harness basics + LangChain/ETH Zurich evidence, Graphify/RTK/Ponytail)
- https://www.youtube.com/watch?v=BLXKd0IUqM8 (AI Engineer, Justin Poehnelt 2026-12-07: ast-grep rule + throwaway skill migrations, 212-run benchmark)
- https://www.youtube.com/watch?v=4vMut4ZEUoY (Onkeuteuri, 2026-12-08: 8 viral skills for Korean e-commerce; im-not-ai, Archify; influencer)
- https://www.youtube.com/watch?v=dSBMdZtIsnk (Metics Media, 2026-11-20: beginner website build + deploy; Hostinger/Artlist are sponsors)
- https://www.youtube.com/watch?v=wSYqwfd5mV0 (JeredBlu, 2026-11-16: Code Mode hands-on measurements, n=1)
- https://www.youtube.com/watch?v=9gZXj1dqp40 (Nate Herk, 2026-11-27: faceless Instagram loop; sponsored by Blotato, one self-reported account - see strat-sns-self-improving-content-loop)
- https://www.youtube.com/watch?v=EYzW3slyG24 (Chase AI, 2026-12-07: staged Claude video edit, review players; sells the skill - prompts shown verbatim)
- https://www.youtube.com/watch?v=Pe0JfLJMvik (Kyle School, 2026-11-18: Korean CLAUDE.md + skills lesson for non-developers; beginner, little new technique; repo zzsza/kyleschool-skills)
- https://www.youtube.com/watch?v=OU0iA4Xo3Xw (AI Engineer, Ross Cefalu & Dex Horthy/Factory 2026-11-10 workshop: orchestrator delegation, PR WIP limit, humanlayer/skills rpi; vendor, no benchmarks)
- https://www.youtube.com/watch?v=nT_oMAIZ3P4 (RoboNuggets, 2026-11-24: re-narration of the Lydia Hallie talk + trust-interview prompt; influencer)
- https://www.youtube.com/watch?v=O7DN7V65F4k (Maddy Zhang, 2026-12-06, paid Anthropic partnership: plan-mode post, hook config, /voice, PR-review task)
- https://www.youtube.com/watch?v=hdFfDdPXRVk (Nate Herk, 2026-12-04: 39 tricks roundup of official docs; stale-instructions arXiv paper, ownership sentence; sponsor Clay)
- https://www.youtube.com/watch?v=Jz4QT0vH-MU (Eric Tech, 2026-11-22: paraphrase of official docs for non-coders; clickbait title, little new)
- https://www.youtube.com/watch?v=WH-CuZEQa_A (ByteGrad, 2026-11-22: 15 live-demoed tips - hermetic claude -p, Storybook MCP, show-me, /batch, Desktop Code tab; sponsor Fish Audio)
- https://www.youtube.com/watch?v=GWydKZ8udfo (Office Worker AI Playbook, 2026-11-28: Korean narration of the Nov 25 best-practices page; verified accurate vs docs, nothing new; influencer)
- https://www.youtube.com/watch?v=XJILzLeuAfg (Eralnam / Boston Builder, 2026-11-25: 8 popular skills, all already tracked; install lines + overlapping-skills anecdote; influencer)
- https://www.youtube.com/watch?v=ZDEwE2_lJcU (Layperson, 2026-11-15: 31 Claude use-case montage from X/Reddit; low signal - only Anthropic-sourced facts used: Project Deal, Fable 5.2 showcases)
- https://www.youtube.com/watch?v=Z2alL7ve3bg (Greenkokki AI, 2026-11-14: claude.ai walkthrough for small-business owners - Research, Docs/Slides/Data, Design System, Projects vs Skills, Scheduled)
- https://www.youtube.com/watch?v=-bv2xKQzZio (AI LABS, 2026-11-12: Leon Lin's design workflow + Cook skill, Inspo/awwwards MCPs; influencer, sponsor MetalBear, one unmeasured test)
- https://www.youtube.com/watch?v=S2bgAvhOync (Eric Tech, 2026-11-26: 6 levels of skills - recap of Anthropic talks, Cowork Record a skill; sponsor ego lite)
- https://www.youtube.com/watch?v=DIOWx683NdU (Heodeu AI, 2026-12-08: multi-vendor orchestration patterns in T3 Code, codex-research routing skill; practitioner, no measurements)
- r/ClaudeAI, r/ClaudeCode, Hacker News (search "Claude Code"), practitioner blogs/X threads
