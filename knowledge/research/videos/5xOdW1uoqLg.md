# 초보와 고수의 프롬프트 차이 | 클로드 Fable 5.2 화제작 50개 — 사장님은 말만 합니다 (2026-11-16, 27:48, 307,760 views) — https://www.youtube.com/watch?v=5xOdW1uoqLg
Trust: practitioner/curator (secondary digest of X posts). Signal quality 4/5: the author read each post, the
creator's replies, shared prompts and repos; shows prompts verbatim on screen; marks every work with badges
(홍보 = promo, 다른 툴 = other tools, 의심 댓글 = doubtful comments, 과장 문구 = hype wording, 직접 열어 봄 = opened
it ourselves on Nov 15, 커뮤니티 노트) and ends with a limits section. All numbers are the creators' claims
(ranking = likes on X, 2026-11-09..15). Not official Anthropic (except #3, which is Anthropic's launch post).

Reading notes: transcript = uploaded EN captions (auto-translated from KO subtitles). Scene detection missed the
fade-in slides for templates 1, 3, 4 (frames f_00039/f_00117/f_00140 are black), so I grabbed extra frames with
yt-dlp -g + ffmpeg -ss into `scratchpad/x5/` (t_MM_SS.jpg, 1080p) and per-work info cards into `scratchpad/x5c/`
(c_MM_SS.jpg). All transcriptions below are from those frames.

## A. On-screen transcriptions (verbatim KO + EN)

### A1. Ready-to-use templates ("바로 쓰는 프롬프트 틀")
Template 1 — 50-41위 "첫 열 개에서 가져갈 틀 세 가지" [04:30-04:57] (x5/t_4_50.jpg)
- 틀01 그림 먼저 (image first): "[첨부한 그림]을 참고해서 three.js로 플레이할 수 있는 게임을 만들어 줘."
  = "Using [attached image] as reference, make a game playable in three.js." Note: the image explains colour and
  layout; make it first with an image AI. Source: #47, creator reply.
- 틀02 레이아웃 파일 (layout file): "먼저 모든 치수와 위치를 layout 파일 하나에 미터로 정해. 서브에이전트는 그 파일을
  불러 쓰고, 자기 파일만 고쳐." = "First fix every dimension and position in metres in one layout file. Subagents
  load that file and edit only their own file." Note: numbers in one place make separately built parts fit without
  manual alignment. Source: #42, company summary prompt.
- 틀03 연기 지시 (acting directions): "캐릭터마다 연기를 글로 적어 줘. 동작은 픽사·디즈니 캐릭터처럼 역동적으로." =
  "Write out each character's acting. Motion dynamic like Pixar/Disney characters." Note: creator's answer to
  "motion looks robotic"; face consistency via a character sheet. Source: #44, creator reply.

Template 2 — 40-31위 "스스로 보게 하고, 숫자로 정하고, 나눠 쓴다" [09:02-09:33] (frames/f_00075.jpg)
- 틀01 비평가 두기 (add a critic): "만드는 동안 스크린샷을 찍어 줘. 코드를 보지 않는 서브에이전트가 화면만 보고 비평하게
  하고, 사소한 문제만 남을 때까지 고쳐." = "Take screenshots while you build. Have a subagent that does not see
  the code critique only the screen, and fix until only minor issues remain." Note: judge results with eyes other
  than the maker's. Source: #37, #39 prompts.
- 틀02 우선순위와 숫자 (priorities and numbers): "우선순위: 1 화질 2 프레임 3 용량 / 목표: [기기]에서 평균 [N]ms /
  끝 조건: [검증]을 통과하면 끝" = "Priorities: 1 visual quality 2 frame rate 3 size / Target: average [N] ms on
  [device] / Done: when [verification] passes." Note: numbers instead of "fast" let the model measure itself and
  know where to stop. Source: #39 prompt.txt.
- 틀03 싼 모델 먼저 (cheap model first): "1단계(싼 모델): 기능이 다 돌아가게 / 2단계(비싼 모델): 실물 영상과 비교하며
  재질만 다듬기" = "Stage 1 (cheap model): make every feature work / Stage 2 (expensive model): polish only the
  materials against video of the real thing." Source: #31.

Template 3 — 30-21위 "움직임은 스스로 검사하고, 작게 시작한다" [13:13-13:43] (x5/t_13_36.jpg)
- 틀01 움직임 자기 검사 (motion self-check): "캐릭터는 뼈대 애니메이션으로 움직여. 걷기 동작을 프레임 단위로 분석해서
  맞다고 판단될 때까지 스스로 고쳐." Note: lets a model that cannot see motion inspect it frame by frame.
  Source: #28 creator reply ("Ask it to use skeletal animations and to analyze the walk cycle frame by frame until
  it decides it's correct.").
- 틀02 작게 먼저 (small first): "먼저 [부품 하나]만 설계해. 맞으면 [작은 묶음], 마지막에 [전체]. 가벼운 시제품에서
  확인한 뒤 [엔진]으로 옮겨." Note: every stage gets a checkpoint, errors found early. Source: #26, #25.
- 틀03 예시로 화풍 정하기 (style by examples): "원하는 화풍 예시: [그림·링크 여러 개] 이 화풍부터 확정하고 시작해.
  처음부터 끝까지 너 혼자 맡아." = "...lock this style first, then start. You own it alone from start to end."
  Note: don't burn tokens building the unwanted; nail the style first. Source: #23 creator's write-up ("One agent
  owning the whole thing end-to-end is the best pattern here.").

Template 4 — 20-11위 "관리하게 하고, 그림을 재현하고, 귀는 사람이" [17:45-18:15] (x5/t_18_08.jpg)
- 틀01 관리자 지시 (manager direction): "너는 관리자다. 직접 만들지 말고 서브에이전트 하나에게 완전한 브리프를 넘겨.
  최종 렌더 전에 목표 그림과 최소 세 번 비교하게 해." Note: subagents can't see the original instructions, so the
  needed rules are copied into the brief verbatim. Source: #14 public instructions (summary).
- 틀02 그림을 코드로 재현 (recreate image in code): "[참고 그림]을 three.js 코드로 똑같이 재현해. 외부 이미지·모델·소리
  파일은 쓰지 마." Note: when revising, only point at what looks off; ran 12 hours. Source: #18 creator reply.
- 틀03 노래는 사람이 (human picks music): "노래는 내가 귀로 골라서 줄게. 너는 그 곡의 길이와 박자에 맞춰 장면과 전환을
  짜." Note: model can't hear; the song it chose from descriptions was the worst of 14. Source: #12 log, #22 creator.

Template 5 — 10-1위 "채점은 남이, 위험한 일은 사람이" [22:50-23:21] (x5/t_22_58.jpg)
- 틀01 새 비평가 (fresh critic): "방 하나를 끝낼 때마다 작업을 본 적 없는 새 비평가에게 렌더와 실제 사진을 보내.
  고칠 점은 숫자로, 다섯 개까지." = "...fixes as numbers, at most five." Note: the maker never grades its own
  work. Source: #9 prompt summary ("the builder never grades its own work.").
- 틀02 진짜 고르기 (spot the real): "눈을 가린 서브에이전트에게 만든 장면과 실제 사진을 보여 주고 어느 쪽이 진짜인지
  고르게 해. 들킨 이유를 다음 라운드에 고쳐." Note: ask "is it indistinguishable from real" instead of "does it
  look good". Source: #8 gauntlet loop.
- 틀03 위험한 일은 묻기 (ask before risky): "읽기는 마음대로 해도 된다. [되돌릴 수 없는 일]은 매번 무엇을 하는지 말하고
  물어봐. 하루 [금액]을 넘으면 내가 승인한다." Note: put a human approval point on anything involving money or
  physical things. Source: #1 AGENTS.md, #7 creator reply.

### A2. "50개에서 나온 숫자" [23:21] (x5/t_23_28.jpg)
- 48/50 made with Fable 5.2 (2 of them also with Opus 5.5); 1 Gemini 4 Carbon; 1 comparison video.
- 21 shared a play link / code repo / download. 15 used other AI tools (Tripo, Suno, ElevenLabs, Seedance,
  Midjourney, World Labs, Codex...). Stated build time 10 min .. 2 days; cost $8.43 .. ~$550 (excluding #10 which
  disclosed only $5.75 render cost).

### A3. Technique ranking "가장 많이 쓴 기법" [23:50-24:20] (x5/t_24_05.jpg)
Tagged from post/replies/repos; several tags per work; base = 50 works. Count, then example ranks shown:
1. 사전 설계 (upfront design: dimensions, order, priorities before building) — 19 — #3 #5 #9 #10 #12 #14
2. 다른 AI 도구 결합 (combine other AI tools) — 15 — #1 #10 #12 #15 #16 #18
3. 시각 피드백 루프 (visual feedback loop) — 12 — #8 #9 #14 #27 #28 #32
4. 참고 자료 주기 (give references) — 11 — #2 #5 #8 #15 #18 #23
5. 외부 도구 조종 (drive external tools) — 10 — #1 #5 #7 #21 #24 #33
6. 작업 분해 (task decomposition) — 10 — #3 #12 #14 #18 #19 #27
7. 원샷 (one-shot) — 9 — #4 #11 #17 #20 #22 #35  (requests ranged from 1 line to a 6,000-char spec)
8. 장시간 자율 실행 (long autonomous run) — 9 — #4 #8 #9 #11 #19 #28
9. 반복 개선 (iterative refinement) — 7 — #2 #8 #18 #25 #28 #41
10. 비용 관리 (cost management) — 6 — #4 #7 #10 #14 #37 #47

### A4. Prompt anatomy (colour-coded by role) [24:21-25:43]
1/4 "그림 한 장 + 한 줄" — #47 alien-planet shooter, creator's reply (x5/t_24_26.jpg):
  [blue ① image-AI reference] "Generate a Game UI of a FPS taking place in an alien planet, bright colors"
  [blue ② hand over the image] "Use this image" [orange goal] "and make a playable Game" [purple tech] "in 3js."
  Footer: effort Medium, ~$13 API-equivalent (creator); colour and layout are explained by the image.
2/4 "두 문장이 일을 했다" — #37 1950s two-storey house, verbatim incl. typos (x5/t_24_58.jpg):
  "i want you to build a triple AAA level mini house [orange goal+level] like the one in call of duty nuketown,
  like that two story house, [blue reference: famous game map name conveys era+mood] incredible detail, can run in
  threejs fps. [purple quality/tech] send me screenshots as you build it [green verify 1: screenshots] and use
  subagents ot critique. [green verify 2: subagent critique] this should be incredible. / use hf jobs for gpu for
  rendering [grey runtime: Hugging Face Jobs as rendering GPU]"
  Result: several hours, 1,674 objects, ~$315 API-equivalent; one subagent per room was the model's own decision;
  it hit the daily usage limit and continued next day [06:32].
3/4 "우선순위, 숫자, 끝 조건" — #39 97 KB undersea, prompt.txt (scene list abbreviated) (x5/t_25_12.jpg):
  [goal] "Build a real-time fantasy underwater scene that runs in the browser. It only needs to look beautiful and
  let me fly a free camera through it." [yellow priority, tie-break order] "PRIORITIES 1. Visual quality
  2. Stable frame pacing at the target spec 3. Small bundle size" [purple constraints] "CONSTRAINTS No
  Three.js/Babylon.js or other engines. WebGPU rendered. Everything procedural ... single self-contained
  index.html." [orange numeric target] "TARGET ... RTX 5070 Ti ... 2560x1440 ... GPU frame time <= 11 ms average"
  SCENE ... CONTROLS ... [green verification] "VERIFICATION Visual critic: a separate subagent that sees ONLY the
  your renders, never your code or reasoning. ... Iterate until it reports nothing above "minor"." [lime done]
  "DONE WHEN: both verification gates pass." Result: one HTML file, 97 KB.
4/4 "6천 자짜리 사양서" — #35 volume slider, thread excerpt (x5/t_25_30.jpg):
  [name+series framing] "Make "Daybreak Switch", No. 062 in a series of web material studies: a night-to-morning
  toggle in its own original style, as a single self-contained page" [purple tech limits] "(no libraries; raw
  WebGL2 + Web Audio + a 2D pixel buffer)." [teal width/accessibility] "Works at phone width." ... THE SWITCH
  [orange materials as numbers] "it magnifies (~1.28x) and bends the pixels under it;" "it splits R/G/B at its
  rim, ... a Fresnel tint;" [teal] "role="slider" with aria values." THE ROOM ... THE STORY, BY POSITION [pink
  backbone: knob = time = story] "The wall clock runs from 02:00 to 10:00." SOUND [yellow sound as numbers]
  "100 BPM, a four-bar loop in F (Fmaj7 · Am7 · Dm7 · Bbmaj7)" (+ knock frequency 98->60 Hz per side note).
  Result: 10 min, $8.43 (creator); original ~6,000 chars.

### A5. Bonus "프롬프트 하나의 차이" [25:43] (x5/t_25_52.jpg) — @semichenkko, same Fable 5.2 · High
Top = final prompt result, bottom = first prompt written sloppily on purpose (hype flag). Method: 3 follow-ups in
order structure -> detail -> light/finish. Final prompt sections: "STYLE · LAYOUT · LIFE · CAMERA & OUTPUT";
output hook: "Expose window.renderAt(t) for frame-by-frame capture". Identifying features spelled in numbers
(e.g. the crown's seven rays).

### A6. Limits "잘된 작품 뒤에 남은 문제" [26:14] (x5/t_26_30.jpg)
1 결과가 재현되지 않는다 — same request, very different results; the more open the request, the bigger the
  variance (#50 #11 #20). 2 숨은 비용과 시간 — only render cost disclosed, 10 min with undisclosed prep (#10 #17 #37).
3 주장과 증거가 다를 때 — screen differs from shared prompt, demo account; no link/code = unverifiable (#30 #7 #27).
4 모델은 소리를 듣지 못한다 — music-heavy works drew audio criticism; good ones had humans pick songs (#22 #12 #18).
5 사실 정확도 — years, house dimensions, science explanations wrong (#20 #9 #5).
6 어디까지가 모델의 몫인가 — video model made the visuals / another 3D tool made the space; separate roles (#44 #15 #12).

### A7. Bonus pelican [26:50] (x5/t_27_10.jpg) — @leo114119, model claim split Gemini 4 Carbon vs Opus 5.5
Shared prompt (Chinese, verbatim): "先和我一起确认计划，再分阶段做，每个阶段结束都停下给我看 demo" = confirm the
plan with me first, build in stages, stop at the end of each stage and show me a demo. Method: build shared tools
and specs first, write an art brief per panel for subagents (20 panels, each a different art era).

### A8. Wrap-up "잘 나온 작품의 공통점" [27:19] (x5/t_27_26.jpg)
01 먼저 설계한다 (design first) 02 참고 자료를 준다 (give references) 03 스스로 보고 고치게 한다 (let it check and
fix itself) + set an end condition and checkpoints for human review.

## B. The 50 works — tool chain and reusable technique (from info cards; all creator claims)
Format: rank. title (X handle) — model / tool chain / time-cost — technique tags on card — reusable takeaway.
50. 먹물 서예 놀이 (@op7418) — Fable 5.2 / real-time fluid, SFX+music all code — tags 열린 요청·원샷·물리 시뮬레이션 —
    open "make something that shows off your abilities"; commenters saw very different results from the same request.
49. CAD 도면 자동화 (@MecAgent, promo) — Fable 5.2 on company's in-house CAD agent (SolidWorks visible) — 3D model ->
    2D manufacturing drawings; critics: CAD already auto-draws. [00:55]
48. 복셀 엔진 (@mattshumer_) — Fable 5.2, one prompt, play spawn.co — model ran its own quality->optimise->quality
    loop; tips: one-prompt big build needs a perfect prompt; low/medium effort usually enough. [01:14]
47. 행성 탐사 슈팅 게임 (@camperaigg) — image AI screen -> Claude Code "Use this image and make a playable Game in 3js",
    effort medium, ~$13 API, 30 min (doubted) — image-first. [01:37]
46. 로봇 팔 그림 비교 (@ariszotle) — Fable 5.2 vs GPT-6 Astra on the same real robot arm (YAM), same prompt, human
    interventions disclosed — verdict: Astra still leads at robot tasks. [02:04]
45. 행거를 넘기는 쇼핑몰 (@viktoroddy, promo) — Fable 5.2 — one-line concept "rack instead of grid"; prompt on paid
    site; critics: unlikely to drive purchases, poor on phones. [02:23]
44. 스토리보드에서 애니메이션으로 (@EHuanglu) — Fable 5.2 as director (script, storyboard reading, workflow) +
    filmera.ai MCP -> Seedance 2.5 video — acting directions per character, Pixar/Disney dynamics, character sheet
    for face consistency. [02:43]
43. 코드로 만든 침실 (@LexnLin) — Fable 5.2, three.js only, no 3D assets/textures, path-traced light pre-baked (real
    look on laptop GPUs), code repo — published rules: fix the random seed, all dimensions in metres. [03:09]
42. 에이전트 10개가 만든 도시 (@higgsfield_ai, promo) — Fable 5.2 + Blender + Higgsfield MCP; 4,560 windows, 858
    cars, 2,259 people — main agent writes one layout file (streets, heights, sun, camera) + grey-box blockout;
    10 subagents each edit only their file and read numbers from layout -> fit first try; windows offset by mm, 5%
    roof tiles removed on purpose; company tip: lighting first - one low sun + light haze beats more detail. [03:29]
41. 다빈치의 비행 기계 (@higgsfield_ai, promo/free-trial ad) — Fable 5.2: 3D model -> physics stress test -> redesign;
    engine and results not shared. [04:11]
40. AI가 쓰는 작곡 프로그램 (@The_Alex) — Fable 5.2 built an open-source DAW Claude opens; song = JSON the AI
    reads/writes, no connector; features verified by measurement not by ear. [05:00]
39. 97킬로바이트 바닷속 (@Octoberry, reposter) — Fable 5.2, one HTML 97 KB, no assets; GitHub + full prompt —
    priorities, numeric target, blind visual critic, DONE WHEN (anatomy 3/4). [05:25]
38. 제트기 조립 (@higgsfield_ai, promo; full instructions on higgsfield.ai blog) — Fable 5.2 + Blender + Higgsfield
    MCP + Cycles, ElevenLabs for music/mechanical SFX; 931 parts, 24,260 rivets — lock scope first (changing
    length/part count mid-way cost an hour); 3 final-quality stills approved before animation; ffmpeg measured
    flicker because the agent can't see motion. [05:52]
37. 1950년대풍 2층 집 (@calebfahlgren) — Fable 5.2 + three.js + headless Blender, HF Jobs GPU rendering; hours,
    ~$315 API, hit daily limit — two sentences: screenshots while building + subagent critique (anatomy 2/4). [06:06]
36. 옥상 피클볼 게임 (@chongdashu) — Claude Code -> Unreal 5.9 + Blender + Tripo (characters), concept art by image
    gen, ElevenLabs sound; all logic in C++ not Blueprints so AI can read/compare code; play link. [06:41]
35. 볼륨 슬라이더 (@vib3coded) — Fable 5.2, WebGL2 + Web Audio, no libraries; 10 min, $8.43; full prompt (~6,000
    chars) — spec with numbers; knob position = time of day = story (anatomy 4/4). [07:04]
34. 한나절 3D 액션 게임 (@op7418) — Fable 5.2 + Tripo + Jimeng CLI; ~6 h, 450M tokens (post's "4.5B" is a typo),
    HTML 30 MB; play link + skill — not one-shot: creator played it 7 times flagging problems, shared that experience
    as a skill whose first sentence: such projects fail not because of code but because nobody looks at the screen,
    listens to the sound or presses the keys. [07:31]
33. 빛나는 셰이더 효과 (@Dstudio_ai) — Fable 5.2 + own kit + Tripo + Blender MCP (creator never opened Blender) —
    effect lengths exposed as sliders for a human; ratio rule "Use models made in Tripo for about 90% of it". [07:58]
32. 기원전 600년 바빌론 (@literallydenis) — Fable 5.2 agent swarm + three.js, history texts/plans, 8 h — model looked
    up sources and compared; critics: identical buildings in a grid, sources undisclosed. [08:22]
31. 3D 다이어리 (@Xian0063) — Opus 5.5 -> Fable 5.2; play link + 7 image prompts — Opus made all features work,
    Fable polished only materials against video of a real diary (usage limits forced the split). [08:41]
30. 자연 장면 미리보기 (@polinaaAi) — "Fable 5.2" (claimed), $37 tokens, 30-min render; prompt says no enemies/violence
    yet video shows shooting; many say real game footage; no link/code — compare prompt vs result. [09:37]
29. 웹캠 엑스레이 거울 (@HashemGhaili) — Fable 5.2 + BodyParts3D anatomy data + MediaPipe face tracking; video stays
    in the browser; download — open science data + tracking AI from a verbal description. [10:00]
28. Lanternfall (@loktar00) — Fable 5.2, three.js, skeletal animation, play link; ~5.5 h, creator stepped in 16 times
    (~45 min) — frame-by-frame walk-cycle self-check. [10:22]
27. 꽃밭 위 비행 (@LexnLin) — Fable 5.2 directs + Opus 5.5 subagents; 30 min (doubted); plan + code repo public —
    one file per subagent, shared files "do not edit"; every scene a function of time so only fixed frames are
    re-rendered. [10:46]
26. 나노봇 104만 개 (@chrisjdimarco) — Fable 5.2, three.js, per-bot GPU compute, 1.04M at 60 fps — one bot -> room ->
    swarm; neighbour checks on one representative per cell. [11:09]
25. 스스로 걷는 로봇 생명체 (@pingouh) — Fable 5.2: sketch -> Blender -> three.js prototype -> Unreal 5.8, 2 days —
    hundreds of simulations to fix falls; validate in a prototype, then move to the engine. [11:28]
24. 파이썬으로 움직인 블렌더 (@alexmichael) — Fable 5.2, Python -> Blender, no image/video gen models (claimed);
    prompt/cost/dinosaur model source undisclosed. [11:50]
23. 거울 지구 (@mattshumer_) — Fable 5.2, real weather in real time, still in progress, spawn.co/@mattshumer/earth —
    one agent end-to-end ("best pattern here") + lock art style with many examples first; many load failures. [12:10]
22. 편집자에게 보내는 영상 (@ChrisGPT) — Fable 5.2, 20 min, one request, "100% Fable incl. music" — creator admits the
    model can't hear; audio criticised. [12:35]
21. 3D 꽃밭 (@mixie3D, promo Mixar) — Fable 5.2 inside Mixar (Blender-based editor), Cycles render — "recursive
    prompting" only; team artist directed (human finish). [12:54]
20. 컴퓨터 그래픽의 역사 (@aollivier82) — Fable 5.2 ("99% of creative work"), one-line theme, tools unknown — history
    wrong (2001 -> 2026 jump): give a timeline first for factual topics. [13:47]
19. 접는 폰 속 윈도우 11 (@ammaar) — Gemini 4 Carbon + Antigravity agent swarm, 2 h — virtual PC with JIT instruction
    translator and virtual devices running Windows 11 ARM; repo needs Apple-silicon Mac + Windows installer. [14:11]
18. 외부 에셋 없는 3D 장면 (@chetaslua) — Fable 5.2 + three.js + agent shared bulletin board, 12 h, one HTML, no
    image/model/sound files; source code — Midjourney ref recreated exactly, then only "what looks off"; agents reuse
    each other's work via the board to save tokens. [14:34]
17. 10분 만에 만든 서비스 소개 영상 (@mathiaschpl, promo) — Fable 5.2 only, no skills/plugins/MCP; 10 min run time;
    music pre-picked by human; "a process, not a prompt"; prep undisclosed. [14:58]
16. 꿈속 보트 여행 (@kevin_t_ngo) — Fable 5.2 trailer music from CC0 instrument samples; Suno v6 game music; Tripo
    characters; play link — recorded samples give real timbres even though the model can't hear. [15:17]
15. 스케치 속을 걷다 (@XRarchitect) — hand sketch -> image -> World Labs Atlas 3D Gaussian splats -> three.js
    (Fable: first-person walk, style shifts, post-processing); no link — another tool built the space, Fable the
    experience. [15:37]
14. 컴퓨터 조립 (@MrTacticalX) — Fable 5.2 with 3 agents, headless Blender + ffmpeg, 7 h 41 min, $138.82; sequel with
    Opus 5.5 split $118.66; full method as X article — main agent only manages, one subagent gets a complete brief;
    plan approved first; >=3 comparisons of target image vs test render before final. [15:57]
13. 로봇 공학 교육 사이트 (@0xMovez) — Fable 5.2, 8 real boards (Raspberry Pi 4, Arduino Uno...) drawn in code incl.
    traces and silkscreen; soldering/wiring missions; play link — critics: cold joints can't be learned in a sim. [16:28]
12. 꿈의 영상 (@anabology) — Fable 5.2: 13 SVG sets -> GPT Image -> Seedance 2.5, songs Suno; ~9 h, two requests;
    human: request, plan approval, 1 memo, song pick; full log public — lesson "The video model does exactly what it
    reads"; Fable picked the worst track from descriptions -> rule: humans pick songs by ear. [16:51]
11. 한 줄로 시킨 최강의 영상 (@suna_gaku) — Fable 5.2 effort medium, one Japanese line "今の実力を見せつける最強の動画を
    見せて" — unprompted, it composed an original song first; tips: Fable is slow, hand it everything at once; Fable
    designs, Opus or Codex implements. [17:22]
10. 프롬프트 한 번으로 만든 블렌더 방 (@rileybrown) — Fable 5.2 + Blender + web page screen + 10 GPUs on RunPod
    (51 min 43 s render, $5.75), ElevenLabs music; prompt "Hey I want you to create a video using Blender like we have
    in the past..."; Claude cost undisclosed — laptop screen = web page that draws any moment, captured as 1,345
    frames; one typing-timestamp file drives screen, keyboard and SFX in sync. [18:19]
9.  평면도에서 3D 집으로 (@everestchris6, promo) — Fable 5.2 + Blender + three.js + light baking; full prompt — "the
    builder never grades its own work"; each room's render + real photos to a fresh critic, numeric fixes (max 5)
    until it passes; autonomy rule (summary): "I won't answer questions; decide yourself and keep going"; viewers
    spotted ~30 cm wall errors. [18:47]
8.  뉴욕 오픈 월드 CROSSTOWN (@mattshumer_, hype "Rockstar 8 yrs vs Fable 7 days") — Fable 5.2; 12 h at posting; play
    link + B-key feedback — one-line key instruction "use a gauntlet loop": ① build (a few NYC blocks) ② side by side
    with a real NYC photo ③ blindfolded AI picks which is real ④ fix what gave it away first; creator tips: if the
    loop stalls, start fresh; start from a few blocks, not the whole city; 5 updates in a day from player feedback.
7.  메타 광고 집행 (@andreysuperior) — Fable 5.2 agent team drove the Meta Ads browser UI instead of the API; daily
    budget cap, above it human approval; prompt/agent setup undisclosed; authenticity doubts (demo account). [19:44]
6.  유화 같은 게임 (@BlendiByl) — Fable 5.2, <1 h, ~1.5M brushstrokes/frame, 200 fps on RTX 4090; open source + play
    link — strokes placed at 3D points and fixed in world space (no sliding); jitter + frame-time test script so the
    model checks in numbers. [20:06]
5.  제논의 역설 (@anxuanng, 24M views) — Fable 5.2 drives own 3D engine via MCP; real keratin structure from PDB,
    real-scale ruler — real data was the trick; Community Note: mixed the paradox with atomic physics. [20:34]
4.  처음부터 만든 1인칭 슈팅 게임 (@felixrieseberg, Anthropic employee) — "You know, you should also build me a FPS." +
    "AAA quality, but keep the scope to one small level"; 8 h, no human feedback, ~$550 API, 445M input tokens mostly
    cached; textures/models all shader code, one 1.4 MB HTML; continued an earlier conversation (one-shot debate);
    quote "the age of prompt engineering is basically over". [21:00]
3.  코드로 쌓은 세포 (@claudeai, Anthropic launch post, by Kevin Ngo of #16) — organelle by organelle in code;
    explanation cards call out where the drawing departs from reality ("actually 5 nm thick, drawn much thicker");
    prompt not public. [21:30]
2.  고흐의 별이 빛나는 밤 라이드 (@ebbyamir) — Fable 5.2, 6-8 h (while doing other work), starrynightrider.com — sky
    centre is a scan of the painting; shaders extend it with measured colours/stroke angles; code comments record
    abandoned approaches and why; comment requests shipped within a day; AI-art backlash. [21:53]
1.  32년 된 지프 (@zulali) — 1994 Jeep, no OBD port, $3 Arduino Nano; Claude Code diagnostics, Codex memory work;
    Fable 5.2 edited the video; human did wiring and driving; code + AGENTS.md + skill public. AGENTS.md rule 1:
    "Reading is safe; three things are not just reading. Ask before each one". Rule 2: "Wire color is not evidence"
    (measure directly). [22:22]
Bonus: 프롬프트 하나의 차이 (@semichenkko) and 6천 년 미술사로 그린 펠리컨 (@leo114119) — see A5, A7.

## Items
- [UPDATE strat-spec-prompt-priorities-done-condition] strategy — Spec prompt anatomy + technique ranking
  What: add full technique ranking (A3: upfront design 19, other AI tools 15, visual loop 12, references 11, drive
  external tools 10, decomposition 10, one-shot 9, long autonomous 9, iteration 7, cost mgmt 6); template 2-2
  skeleton verbatim; #35 anatomy (name+series framing, tech limits, width/accessibility, materials/sound as numbers,
  one "backbone" idea knob=time=story); bonus final-prompt sections STYLE/LAYOUT/LIFE/CAMERA & OUTPUT with
  identifying features as numbers; anti-pattern: open "show off your abilities" requests are irreproducible
  (#50/#11/#20). Optional: enforce DONE WHEN with /goal (feat-loop-goal).
  Evidence: [23:50]-[25:43] x5/t_24_05.jpg, t_25_12.jpg, t_25_30.jpg, t_25_52.jpg  Confidence: high
- [UPDATE strat-blind-critic-subagent] strategy — fresh critic per room, max 5 numeric fixes; gauntlet loop detail
  What: template 5-1 verbatim (fresh critic each room, render + real photos, fixes as numbers, at most five);
  #9 prompt principle "the builder never grades its own work"; #8 gauntlet 4-step diagram + tips (restart when the
  loop stalls; start with a few blocks; in-game B-key player feedback -> 5 updates/day); template 2-1 verbatim; #37
  build->screenshot->critique->fix diagram (subagent per room chosen by the model). Evidence: [18:47]-[19:41],
  x5/t_22_58.jpg, frames/f_00075.jpg, x5c/c_18_58.jpg, sheet_017  Confidence: high
- [UPDATE strat-layout-contract-file-ownership] strategy — manager brief must copy the rules
  What: template 4-1 verbatim: "You are the manager. Don't build; hand ONE subagent a complete brief; compare with the
  target image at least 3 times before final render" + key reason: subagents can't see the original instructions,
  so copy needed rules into the brief verbatim; template 1-2 verbatim (all dimensions in metres in one layout file);
  #14 numbers (3 agents, headless Blender + ffmpeg, 7h41m, $138.82 -> Opus split $118.66). Evidence: [16:05],
  x5/t_18_08.jpg, x5/t_4_50.jpg, x5c/c_16_14.jpg  Confidence: high
- [UPDATE strat-human-gate-irreversible-actions] strategy — verbatim AGENTS.md rules
  What: #1 AGENTS.md: "Reading is safe; three things are not just reading. Ask before each one" and "Wire color is
  not evidence" (don't trust proxies; measure directly); template 5-3 fill-in text ("[irreversible action]: say what
  you'll do and ask every time; above [amount]/day I approve"). #7 used browser UI not API. Evidence: [22:40],
  x5/t_22_58.jpg, sheet_019/020  Confidence: high
- [UPDATE strat-instrument-unperceivable-quality] strategy — more probes and the playtest lesson
  What: #38 approve 3 final-quality stills before animating (+ffmpeg flicker); #6 world-fixed strokes + jitter /
  frame-time script (200 fps RTX 4090); #34 skill first sentence (fail because nobody looks/listens/presses keys) ->
  human playtests are part of the loop; template 4-3 verbatim ("I'll pick the song by ear; you cut scenes and
  transitions to its length and beat"; Fable's own pick was worst of 14); #16 CC0 instrument samples. Evidence:
  [06:06], [07:37], [20:16], x5/t_18_08.jpg  Confidence: high
- [UPDATE strat-small-to-large-staged-build] strategy — correction + revision order
  What: correct "2-3 stills" -> 3 final-quality stills (#38); add template 3-2 verbatim; bonus pelican prompt
  verbatim (plan first, stages, stop and demo each stage) + shared tools/spec first, art brief per panel; revision
  order structure -> detail -> light & camera. Evidence: [06:06], [11:15], [26:00], [27:08] x5/t_13_36.jpg,
  x5/t_27_10.jpg  Confidence: high
- [UPDATE strat-reference-image-first-build] strategy — verbatim templates and constraints
  What: template 1-1 and 4-2 verbatim ("recreate [ref] exactly in three.js; use no external image/model/sound files";
  revise by pointing at what looks off; 12 h); template 3-3 (style examples first + "you own it alone end-to-end");
  #47 anatomy (image explains colour+layout, text says only what + which tech; medium effort ~$13). Evidence:
  [01:37], [14:42], [24:27] x5/t_24_26.jpg  Confidence: high
- [UPDATE strat-model-split-build-vs-polish] strategy — data points
  What: #31 split forced by usage limits; #27 Fable directs + Opus 5.5 subagents; #11 "Fable is slow: hand it
  everything at once"; template 2-3 verbatim; 2 of 48 Fable works used Opus too. Mostly known; add template text.
  Evidence: [08:41], [10:46], [17:34], frames/f_00075.jpg  Confidence: med
- [UPDATE strat-agent-readable-artifact-formats] strategy — renderAt(t) deterministic capture
  What: expose `window.renderAt(t)` so any moment renders deterministically for frame-by-frame capture (bonus prompt);
  #10 web page captured as 1,345 frames and mapped onto a Blender screen, rendered on 10 RunPod GPUs for $5.75;
  #27 scenes as functions of time -> re-render only fixed frames. Evidence: [10:59], [18:24], x5/t_25_52.jpg
  Confidence: high
- [UPDATE strat-ground-in-real-data] strategy — #29 open-data + tracking, limits card
  What: #29 BodyParts3D anatomy + MediaPipe face tracking, processed in-browser (privacy); limits card 5 (years,
  dimensions, science wrong in #20/#9/#5). Evidence: [10:00], x5c/c_10_03.jpg, x5/t_26_30.jpg  Confidence: med
- [UPDATE strat-video-to-notes-transcript-frames] strategy — scene detection misses fade-in slides
  What: in this read, 3 of 5 template slides landed on black fade frames; fix = also sample frames a few seconds
  after each chapter start and on a floor interval, or re-grab exact timestamps with `yt-dlp -g` + `ffmpeg -ss <t>
  -i <url> -frames:v 1` (no download). Evidence: frames/f_00039.jpg, f_00117.jpg, f_00140.jpg (black) vs
  x5/t_4_50.jpg etc.  Confidence: high
- [UPDATE src-youtube-boss-only-talks] source — trust details
  What: views 307,760; uses per-work badges (promo / other tools / doubtful comments / hype / opened ourselves /
  community note) and a limits section; good model for showcase vetting. Evidence: cards throughout  Confidence: high
- [UPDATE strat-compound-engineering-loop] strategy — playtest experience distilled into a skill (#34)
  What: creator played the game 7 times, flagged problems each time, then packaged the lessons as a public skill whose
  first sentence states the failure mode (nobody looked/listened/pressed keys). Example of compounding non-code
  work into a skill. Evidence: [07:37]-[07:54], sheet_008 slot 6  Confidence: med
- [UPDATE model-claude-fable-5-2] model — practitioner notes (claims)
  What: Fable 5.2 used in 48/50 top X works (Nov 9-15 2026); practitioners: slow -> batch the whole request; can't
  hear audio; reported runs $8.43 (10 min) to ~$550 (8 h, mostly cache reads); a ~$315-equivalent run exhausted a
  subscription's daily limit; common pairing Fable designs/directs + Opus 5.5 (or Codex) implements. Evidence:
  [06:32], [17:36], [21:09], x5/t_23_28.jpg  Confidence: med
- [UPDATE feat-effort-levels] feature — practitioner effort data points
  What: with a complete prompt, low/medium effort is usually enough for big one-shot builds (#48); #47 and #11 ran at
  medium; bonus used High. Evidence: [01:27], [01:55], [17:28], x5/t_25_52.jpg  Confidence: med
- [UPDATE skill-huggingface-skills] skill — HF Jobs as GPU for rendering
  What: #37 prompt line "use hf jobs for gpu for rendering": the agent offloaded Blender/three.js renders to Hugging
  Face Jobs. Evidence: [24:58] x5/t_24_58.jpg  Confidence: med
- [UPDATE strat-anthropic-long-running-harness] strategy — autonomy directive + caching economics
  What: #9 "I won't answer questions; decide yourself and keep going" (summary of the prompt); #4 8 h with no human
  feedback, 445M input tokens mostly cached (~$550 API) - caching is what makes multi-hour runs affordable; #28
  creator intervened 16 times (~45 min) over 5.5 h. Evidence: [10:38], [18:56], [21:09], x5c/c_18_58.jpg
  Confidence: med
- [NEW] strategy — Claude as director, specialist generators make the assets
  What: #2 technique (15/50): Claude plans, scripts and wires the pipeline; specialist models make assets (Tripo 3D
  characters, Seedance video, Suno/ElevenLabs audio, Midjourney/GPT Image references, World Labs Atlas spaces)
  called via MCP/CLI; set an explicit ratio ("Use models made in Tripo for about 90% of it") so the model doesn't
  rebuild everything itself; human picks taste-critical items (songs); when evaluating, separate what the model did
  from what other tools did. Evidence: [07:58]-[08:15], [15:40], [16:58], x5/t_24_05.jpg, x5c/c_8_12.jpg
  Confidence: med
  Proposed entry: id=strat-claude-director-specialist-generators, tags a:creative-coding a:video-production
  a:automation o:web-ui t:mcp t:subagent t:prompting, keywords_ko [AI도구조합, 에셋생성, 3D생성, 영상생성, 음악생성,
  감독역할, 파이프라인], summary "Claude directs the pipeline while specialist generators (3D, video, music, image)
  make assets via MCP/CLI; fix a reuse ratio and keep humans on taste calls."
- [NEW] strategy — Prompting video models via Claude: acting directions + character sheet
  What: when Claude writes prompts for a video model, write each character's acting explicitly and ask for dynamic
  Pixar/Disney-like motion; keep faces consistent with a character sheet; lesson "The video model does exactly what
  it reads" (#12). Template 1-3 verbatim. Evidence: [02:55]-[03:08], [16:51], x5/t_4_50.jpg, x5c/c_17_02.jpg
  Confidence: med
  Proposed entry: id=strat-video-model-acting-directions, tags a:video-production a:creative-coding o:youtube
  t:prompting, keywords_ko [영상생성프롬프트, 연기지시, 캐릭터시트, 얼굴일관성, 스토리보드, 시댄스], summary "Video
  models do exactly what they read: script each character's acting, ask for dynamic motion, and pin faces with a
  character sheet."
- [NEW] mcp — Blender MCP (and headless Blender via Python)
  What: agent drives Blender so the human never opens it (#33 Blender MCP; #38/#42 via Higgsfield's MCP + Blender +
  Cycles); alternatives: headless Blender run from scripts (#14, #37) or bpy Python (#24). Repo not shown in the video
  (commonly ahujasid/blender-mcp - verify before entry). Evidence: [08:02], [05:52], [11:54], x5c/c_8_00.jpg
  Confidence: med (tool exists in video; exact server unverified)
  Proposed entry: id=mcp-blender, tags a:creative-coding a:video-production o:3d t:mcp, keywords_ko [블렌더, 블렌더MCP,
  3D모델링, 렌더링, 사이클, 3D자동화], summary "Lets Claude drive Blender (modeling, materials, Cycles renders) via
  MCP; headless bpy scripts are the no-server alternative."
- [NEW] tool — creative AI asset generators seen with Claude (bundle; one entry suggested)
  What: Tripo (image/text->3D characters; #16 #33 #34 #36), Seedance 2.5 (video; via filmera.ai MCP #44, #12),
  Suno v6 (songs; #12 #16), ElevenLabs (music/SFX; #10 #36 #38), Midjourney / GPT Image (reference images; #18 #12),
  World Labs Atlas (3D Gaussian splats from images; #15), Jimeng CLI (#34), Higgsfield MCP (#38 #42), RunPod (rented
  GPU render farm; #10), MediaPipe + BodyParts3D (#29), Protein Data Bank (#5). Evidence: x5/t_23_28.jpg + cards
  Confidence: med (names on screen; capabilities per video)
  Proposed entry: id=tool-creative-asset-generators, tags a:creative-coding a:video-production o:3d o:audio t:mcp,
  keywords_ko [트리포, 시댄스, 수노, 일레븐랩스, 미드저니, 월드랩스, 가우시안스플랫, 에셋], summary "Catalogue of
  asset generators practitioners pair with Claude: Tripo 3D, Seedance video, Suno/ElevenLabs audio, Midjourney refs,
  World Labs splats, RunPod GPUs."
- [NEW] strategy — Realism tricks for code-built 3D scenes
  What: lighting first: one low sun + light haze beats more detail (#42 company tip); deliberate imperfection
  (windows offset by a few mm, 5% roof tiles removed); pre-bake path-traced lighting instead of real-time lights for
  laptop GPUs (#43); fixed seed + metres (#43); world-anchored brushstrokes for painterly styles (#6); extend real
  material (painting scan + shader continuation, #2). Evidence: [03:13], [03:54]-[04:04], [20:18], [21:58]
  Confidence: med
  Proposed entry: id=strat-3d-scene-realism-lighting-imperfection, tags a:creative-coding a:design o:web-ui
  t:prompting, keywords_ko [3D사실감, 조명, 쓰리제이에스, 라이트베이킹, 불완전함, 절차적생성], summary "For code-built
  3D, fix lighting first (low sun + haze), add deliberate imperfection, bake path-traced light, and anchor styles in
  world space."
- [NEW] strategy — Vet AI showcase claims before adopting a technique
  What: the video's six limits as a checklist for the ontology's own research: reproducibility (open requests vary),
  hidden prep/cost (render-only costs), claim vs evidence (prompt contradicts video, demo accounts, no link/code),
  model can't hear, factual accuracy, which part other tools did; prefer works with links/code (21/50) and check
  badges (promo, hype). Evidence: [26:14]-[26:44], x5/t_26_30.jpg  Confidence: high
  Proposed entry: id=strat-vet-ai-showcase-claims, tags a:research a:meta o:knowledge-base t:verification,
  keywords_ko [검증, 과장, 쇼케이스, 재현성, 숨은비용, 출처확인], summary "Before copying a viral AI build, check
  reproducibility, hidden prep and cost, prompt-vs-result mismatch, other tools' share and factual accuracy."
- [NEW] model — Gemini 4 Carbon (competitor; Google, 2026-11-10)
  What: only Gemini work in the top 50: with an Antigravity agent swarm it built a virtual PC (JIT instruction
  translator + virtual devices) running Windows 11 ARM on a foldable phone in 2 h (#19); also claimed for the pelican
  bonus. Evidence: [00:00], [14:11], x5c/c_14_13.jpg  Confidence: low (single showcase)
  Proposed entry: id=model-gemini-4-carbon, tags a:coding a:ai-engineering o:claude-api t:model-selection,
  keywords_ko [제미나이, 구글모델, 경쟁모델, 안티그래비티], summary "Google model released Nov 10 2026 alongside
  Fable 5.2; showcased building a virtual PC with an Antigravity agent swarm in 2 hours."
- [NEW] model — GPT-6 Astra (competitor; OpenAI)
  What: same robot arm, same prompt, painting Starry Night: verdict "Astra still leads at robot tasks" (#46, human
  help disclosed). Useful for cross-model choice on embodied/robotics tasks. Evidence: [02:04]-[02:17], sheet_003
  Confidence: low
  Proposed entry: id=model-gpt-6-astra, tags a:automation a:ai-engineering o:hardware t:model-selection,
  keywords_ko [GPT6, 아스트라, 오픈AI, 로봇, 경쟁모델], summary "OpenAI model that beat Fable 5.2 at a real robot-arm
  painting test (Nov 2026); consider for embodied/robotics control."
- [KNOWN strat-agent-readable-artifact-formats] — JSON song files (#40), C++ over Blueprints (#36), sliders for human
  tuning (#33), Blender via Python (#24). Already in entry.
- [KNOWN strat-layout-contract-file-ownership] — one agent end-to-end vs ten-way split (#23 vs #42); shared bulletin
  board (#18). Already in entry.
- [KNOWN strat-ground-in-real-data] — PDB keratin (#5), cell deviation cards (#3), timeline first (#20), Starry
  Night extension (#2), Babylon sources (#32). Already in entry.
- [KNOWN strat-spec-prompt-priorities-done-condition] — lock scope first (#38 lost an hour). Already in entry.

## Outdated / superseded claims
- "the age of prompt engineering is basically over" (#4, Anthropic employee) is contradicted by the video's own
  count: top works mostly used upfront design (19/50) and structured specs; the one-paragraph FPS continued an earlier
  conversation, so "one-shot" is disputed.
- Hype flags: #8 "Rockstar 8 yrs vs Fable 7 days" (creator: not GTA); bonus first prompt deliberately sloppy;
  #34 post said 4.5B tokens - actually 450M; #42 video label "Fable 5.5" is a typo for 5.2.
- Doubtful: #30 (prompt says no violence; video shows shooting; likely real game footage), #7 (demo account), #27/#47
  "30 minutes".

## Notable quotes (<=15 words each, at most 2)
- "The video model does exactly what it reads" — #12 production log [16:51]
- "the builder never grades its own work." — #9 prompt [18:51]
