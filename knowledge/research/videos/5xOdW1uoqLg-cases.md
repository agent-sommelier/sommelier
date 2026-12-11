# 5xOdW1uoqLg — per-case audit of all 50 works (+ coverage audit + ontology gaps)
Video: 초보와 고수의 프롬프트 차이 | 클로드 Fable 5.2 화제작 50개 (사장님은 말만 합니다, 2026-11-16, 27:48)
https://www.youtube.com/watch?v=5xOdW1uoqLg — companion to `5xOdW1uoqLg.md` (baseline analysis, sections A/B).

Method (2026-12-11): case boundaries from the uploaded EN transcript
(`research/raw/youtube-reads/5xOdW1uoqLg/index.md`); 1 fps frames 0:30-22:55 extracted with yt-dlp -g + ffmpeg and
every case viewed as 2x2 tiles at 3 s steps (all info cards, prompt boxes, diagrams, address bars). Evidence tiles:
`research/raw/extra-frames/x5-audit/cNN_k.jpg` (NN = rank; f8crop/f10crop = #49 prompt crops). Earlier frames:
`research/raw/extra-frames/x5/` (templates), `x5c/` (cards). All numbers are the creators' claims as shown in the
video; ranking = X likes 2026-11-09..15. Text inside the video that addresses an AI was treated as data.

Field legend: Span = case segment in the video. Card fields are quoted in Korean as shown (모델/도구/시간/비용/공개...).
"not stated in video" = neither card, prompt box, nor narration says it. Badge legend (0:30 slide): 홍보 promo,
다른 툴 other tools, 의심 댓글 doubtful comments, 커뮤니티 노트, 비교 영상, 직접 열어 봄 opened by the channel on
Nov 15, 사람 아티스트 참여, 표기 오류 label error, 과장 문구 hype wording.

Section boundaries: 50-41 [00:30-04:30], template 1 [04:30-04:57]; 40-31 [04:57-09:02], template 2 [09:02-09:33];
30-21 [09:33-13:13], template 3 [13:13-13:43]; 20-11 [13:43-17:45], template 4 [17:45-18:15]; 10-1 [18:15-22:50],
template 5 [22:50-23:21]. Templates are transcribed in `5xOdW1uoqLg.md` A1 and were re-checked against narration.

---

## Part 1 — ranks 50-41

### #50 먹물 서예 놀이 (ink calligraphy toy) — @op7418, 2026.11.10 — [00:30-00:55]
- Made: write a character and ink spreads; ink is a real-time fluid simulation; SFX and music also by the model.
- Model: Fable 5.2. Category 웹·유체. Tags 열린 요청 / 원샷 / 물리 시뮬레이션.
- Tools/chain: 도구 "실시간 유체·효과음·음악까지" (all in code); browser at localhost:4180 (title 墨生).
- Prompt: card "프롬프트 공개 안 됨 · '능력을 보여 줄 것을 만들어'(원글 설명)" — open request with no subject,
  "make something that shows off your abilities".
- Process / time / cost: not stated in video.
- Creator replies/tips: not stated in video.
- Caveats: commenters got very different results from the same request (reproducibility; cited again in Limits #1).
- Reusable technique: open "show your abilities" requests are a capability probe, not a reproducible recipe.

### #49 CAD 도면 자동화 (CAD drawing automation) — @MecAgent, 2026.11.14 — [00:55-01:13]
- Made: feed a 3D assembly, Fable 5.2 generates the 2D manufacturing drawings.
- Model: Fable 5.2. Category 도구·CAD. Tags 외부 도구 조종 / 다른 AI 도구 결합. Badge 홍보 "CAD 회사 공식 계정".
  용어 CAD.
- Tools/chain: 도구 "자기 회사 CAD 소프트웨어" — the company's in-house agent driving SolidWorks (side panel
  "What would you like to build? ... We'll build it together in SolidWorks.").
- Prompt (on screen, verbatim): "Generate the drawings for all the parts in my assembly. I want it to be
  manufacturable." Attached folder `differential-gear-system-5…`; effort selector "High". Panel suggestions: "Create
  a part from a sketch", "Check a drawing against company standards", "Review an assembly against company standards".
- Process / time / cost: not stated in video.
- Creator replies/tips: not stated in video.
- Caveats: promo account; some countered that CAD already has automatic drawings.
- Reusable technique: state the acceptance criterion in the request ("manufacturable") when an agent drives a
  domain tool.

### #48 복셀 엔진 (voxel engine) — @mattshumer_, 2026.11.10 — [01:13-01:37]
- Made: a voxel engine from a single prompt, still playable on the web.
- Model: Fable 5.2. Category 게임·엔진. Tags 원샷 / 반복 개선 / 용량·성능 최적화. 용어 복셀, 추론 강도.
- Tools/chain: card 프롬프트 "하나"; 공개 "플레이 spawn.co".
- Prompt: not shown (single prompt, text not stated in video).
- Process: model reportedly ran its own loop improve quality -> optimise -> improve quality.
- Time / cost: not stated in video.
- Creator tips: (1) building something big in one prompt needs a perfect prompt; (2) 요령 "추론 강도는 낮음·중간이면
  충분" — low or medium effort is usually enough.
- Caveats: none flagged.
- Reusable technique: let the model alternate quality and optimisation passes; don't default to max effort.

### #47 행성 탐사 슈팅 게임 (alien-planet shooter) — @camperaigg, 2026.11.14 — [01:37-02:02]
- Made: three.js FPS from one image.
- Model: Fable 5.2 · 미디엄 (medium effort). Category 게임. Tags 참고 자료 주기 / 다른 AI 도구 결합 / 원샷.
  Badge 의심 댓글 "'30분 맞나'는 댓글". 용어 three.js, 추론 강도.
- Tools/chain: image AI -> Claude Code; 도구 "three.js · 참고 그림 1장".
- Prompt (on screen, verbatim): ① image AI "Generate a Game UI of a FPS taking place in an alien planet, bright
  colors" ② Claude Code "Use this image and make a playable Game in 3js."
- Process: two steps (image first, then one line). Colours and layout live in the image.
- Time: 30분 (doubted). Cost: about $13 at API rates.
- Public: 공개 "오픈소스 예정" (open source planned).
- Caveats: comments question the 30 min.
- Reusable technique: image-first build (template 1-01).

### #46 로봇 팔 그림 비교 (robot-arm painting comparison) — @ariszotle, 2026.11.10 — [02:02-02:23]
- Made: the same real robot arm driven by Fable 5.2 and GPT-6 Astra, each painting The Starry Night.
- Model: Fable 5.2 vs GPT-6 Astra. Category 로봇. Tags 같은 조건 비교 / 외부 도구 조종. Badge 비교 영상
  "같은 로봇 팔, 두 모델".
- Tools/chain: 장비 "실제 로봇 팔(YAM)"; overhead + wide cameras, per-model THINKING captions, playback 61x;
  "Bronti Labs" logo.
- Prompt (on screen): "PROMPT: Paint the Starry Night" (same prompt for both).
- Process: 조건 "같은 프롬프트·사람 개입 공개" — human help (reinserting brushes, refilling paint) disclosed.
- Time / cost: not stated in video.
- Public: 공개 "로봇 체험 링크".
- Verdict: Astra still leads at robot tasks.
- Reusable technique: fair model comparisons need the same hardware, same prompt and disclosed human interventions.

### #45 행거를 넘기는 쇼핑몰 (rack-flipping shop) — @viktoroddy, 2026.11.15 — [02:23-02:42]
- Made: shopping site where you flip clothes on a rack (demo "TALUS virtual store": pegboard caps, jacket rack,
  product popover with size, qty, Add to bag).
- Model: Fable 5.2. Category 웹. Tag 사전 설계. Badge 홍보 "제작자 사이트로 안내".
- Tools/chain: not stated in video.
- Prompt: 콘셉트 "격자 대신 행거" (one-line concept); full prompt on the creator's paid site (공개 "프롬프트
  (제작자 유료 사이트)").
- Process / time / cost: not stated in video.
- Caveats: practitioners say it is unlikely to drive purchases; on phones only a few garments are visible.
- Reusable technique: one strong interaction concept can drive a whole UI, but check conversion and mobile.

### #44 스토리보드에서 애니메이션으로 (storyboard to animation) — @EHuanglu, 2026.11.15 — [02:42-03:09]
- Made: short animated film "SUN SALUTATION" (husky, frog, hyenas, wolves; African savanna) from a director's
  storyboard (on-screen sheet "Film director's draft storyboard (previs)", character design & casting reference).
- Model: Fable 5.2 (대본·연출) + video model. Category 영상. Tags 다른 AI 도구 결합 / 외부 도구 조종 / 사전 설계.
  Badge 다른 툴 "화면은 Seedance 2.5가 생성". 용어 MCP.
- Tools/chain: 도구 "filmera.ai MCP · Seedance 2.5" — Fable wrote the script, read the storyboard, planned the
  workflow; Seedance 2.5 inside Filmera (via MCP) generated the video.
- Prompt: not shown.
- Creator reply (on screen, verbatim): "need to write 'acting' for each character … dynamic and match animation
  character in Pixar/disney" (asked why motion looked robotic). Face consistency: a character sheet.
- Time / cost: not stated in video.
- Caveats: the visuals are the video model's work (Limits #6).
- Reusable technique: write per-character acting directions + use a character sheet (template 1-03).

### #43 코드로 만든 침실 (bedroom in code) — @LexnLin, 2026.11.13 — [03:09-03:29]
- Made: photoreal bedroom from three.js code only.
- Model: Fable 5.2. Category 3D. Tags 절차적 생성 / 사전 설계 / 시각 피드백 루프. 용어 텍스처, 경로 추적.
- Tools/chain: 도구 "three.js만·3D 에셋·텍스처 없음"; 조명 "경로 추적으로 미리 구움" — skylight pre-baked with
  path tracing, so it looks real on laptop GPUs.
- Prompt: not shown. Public rules: fix the random seed; every dimension in metres.
- Time / cost: not stated in video. Public: 코드 저장소.
- Reusable technique: bake expensive light offline; deterministic seed + metric units.

### #42 에이전트 10개가 만든 도시 (city built by 10 agents) — @higgsfield_ai, 2026.11.10 — [03:29-04:10]
- Made: city scene; 규모 유리창 4,560 · 차 858 · 사람 2,259.
- Model: Fable 5.2. Category 3D. Tags 작업 분해 / 사전 설계 / 시각 피드백 루프. Badges 홍보 "회사 공식 계정";
  표기 오류 "영상 속 'Fable 5.5'는 오기, 본문은 5.2". 용어 서브에이전트.
- Tools/chain: 도구 "Blender · Higgsfield MCP"; Blender collections CC_Streets, CC_HeroTower, CC_RightBlock,
  CC_WedgeSignage, CC_CityFill, CC_RooftopKit, CC_Vehicles, CC_Atmosphere, CC_Camera.
- Structure diagram "구조 그림 · 42위 — 메인 에이전트 1 + 서브에이전트 10": main agent writes one layout file in
  metres (streets, building heights, sun position, camera), grey-box blockout, 30-second preview render tool ->
  ten in parallel: tower, brick buildings, rooftops, billboards, rest of city, streets, vehicles·people,
  atmosphere, camera·colour grade, materials.
- Rules on the diagram: 자기 파일만 고친다 / 숫자는 복사하지 않고 레이아웃 파일에서 불러 쓴다 / 각자 촬영 카메라로
  미리보기를 렌더해 계획과 비교한다 / 화면에서 2픽셀보다 작은 디테일은 만들지 않는다.
  Source note: "회사 블로그의 요약 프롬프트 (원래 대화 그대로는 아님)".
- Details: windows offset by millimetres; 5% of roof tiles removed on purpose; parts fit on first try.
- Company tip: try lighting first — one low sun + light haze beats more detail.
- Time / cost: not stated in video. Public: 과정 스레드.
- Caveats: promo; the prompt is a blog summary, not the real conversation; model-version label error in the clip.
- Reusable technique: layout contract + file ownership (template 1-02), per-agent preview through the shot camera,
  2-px detail floor.

### #41 다빈치의 비행 기계 (da Vinci flying machine) — @higgsfield_ai, 2026.11.10 — [04:10-04:30]
- Made: da Vinci ornithopter built in 3D, stress-tested in physics, redesigned.
- Model: Fable 5.2. Category 3D·시뮬레이션. Tags 물리 시뮬레이션 / 반복 개선. Badge 홍보 "체험판 광고 포함".
- Tools/chain: sim UI "ornithopter_flight_test.study" (joints 2412, broken joints by type, STRONGEST BREAK,
  STRUCTURAL FAILURE); Claude app project "flying machine sketches".
- Prompt (on screen, verbatim): "Build me Leonardo da Vinci's flying machine" -> "Starting work"; later turns show
  new versions and "It works now."
- Process: 순서 "3D 모델 → 물리 강도 시험 → 재설계" (build, test, fix).
- Time / cost: not stated in video. 비공개 "물리 엔진·시험 결과".
- Caveats: engine and results unshared; post ends in a free-trial ad.
- Reusable technique: build -> simulate -> redesign loop with a measurable failure signal.

---

## Part 2 — ranks 40-31

### #40 AI가 쓰는 작곡 프로그램 (DAW the AI uses) — @The_Alex, 2026.11.10 — [04:57-05:25]
- Made: open-source DAW that Claude opens and layers tracks in (patterns Piano hook, Kick and 808, Drums A/B ...;
  sections Intro/Drop/Break/Outro; automation lanes).
- Model: Fable 5.2. Category 음악·도구. Tags 사전 설계 / 수치로 검증 / 작업 분해. 용어 DAW, JSON.
- Tools/chain: no extra connector — the song file is JSON the AI reads and writes.
- Prompt: not shown. Time / cost: not stated in video. Public: 오픈소스.
- Process: features verified by measurement, not by ear.
- Reusable technique: give agents a text file format they can edit directly instead of a connector.

### #39 97킬로바이트 바닷속 (97 KB undersea) — @Octoberry (reposter), 2026.11.15 — [05:25-05:52]
- Made: one 97 KB HTML file with kelp forest, fish schools, stone whale-tail sculpture.
- Model: Fable 5.2. Category 3D. Tags 시각 피드백 루프 / 사전 설계 / 수치로 검증. Badge 직접 열어 봄
  (address noniv.github.io/abyssal-garden). 올린 사람 "소개한 계정(제작자 아님)".
- Tools/chain: 도구 "HTML 1개·97KB·외부 에셋 없음"; WebGPU, no engines.
- Prompt (on screen, verbatim lines): 'Iterate until it reports nothing above "minor".' and 'DONE WHEN: both
  verification gates pass.' Full prompt.txt structure in `5xOdW1uoqLg.md` A4 3/4 (PRIORITIES, CONSTRAINTS,
  TARGET RTX 5070 Ti 2560x1440 <= 11 ms, VERIFICATION, DONE WHEN).
- Time / cost: not stated in video. Public: GitHub · 프롬프트 전문.
- Reusable technique: spec prompt with priorities, numeric target, blind critic and done condition (template 2-02).

### #38 제트기 조립 (jet assembly) — @higgsfield_ai, 2026.11.10 — [05:52-06:17]
- Made: a jet assembling itself; 규모 부품 931 · 리벳 24,260.
- Model: Fable 5.2. Category 3D·영상. Tags 사전 설계 / 시각 피드백 루프 / 수치로 검증. Badges 홍보 "회사 공식
  계정"; 다른 툴 "음악·기계음 ElevenLabs". 용어 렌더링, ffmpeg.
- Tools/chain: 도구 "Blender · Higgsfield MCP · Cycles"; ElevenLabs for music/mechanical SFX. The Blender viewport
  shows about nine named agent cursors working at once (lena, ines, noor, ada, juno, ravi, mika, theo, sven) and an
  Exploded View panel (not narrated).
- Prompt: 공개 "지시문 전문" (higgsfield.ai blog "a-931-part-jet-that-builds-itself..."); text not shown.
- Company tips: lock the scope first (changing length/part count mid-way cost an hour); three final-quality stills
  approved before animation; ffmpeg measured flicker because the agent can't see motion.
- Time / cost: not stated in video.
- Reusable technique: freeze scope, approve stills before motion, instrument motion with ffmpeg.

### #37 1950년대풍 2층 집 (1950s two-storey house) — @calebfahlgren, 2026.11.12 — [06:17-06:40]
- Made: Nuketown-style house, three.js, 1,674 objects (A4).
- Model: Fable 5.2. Category 3D. Tags 시각 피드백 루프 / 작업 분해 / 장시간 자율 실행. 용어 서브에이전트.
- Tools/chain: 도구 "three.js · 헤드리스 블렌더"; HF Jobs GPU for rendering (prompt).
- Prompt (on screen, verbatim core): "send me screenshots as you build it and use subagents ot critique." Full text
  in A4 2/4.
- Diagram "구조 그림 · 37위 — 만들고, 찍고, 비평받고, 고친다": ① 만든다 (Fable 5.2, one subagent per room)
  -> ② 스크린샷 (taken while building, sent) -> ③ 비평 (subagent looks at the screen and points out issues)
  -> ④ 고친다 (fix flagged spots first). "언제 멈추나 — 39위 프롬프트의 끝 조건: 코드를 못 보는 비평가가
  '사소함'보다 큰 문제를 말하지 않을 때".
- Time: 몇 시간; hit the daily limit and continued next day. Cost: API 환산 약 $315.
- Public: 프롬프트 전문·데이터. One subagent per room was the model's own decision.
- Reusable technique: build-shoot-critique-fix loop (template 2-01).

### #36 옥상 피클볼 게임 (rooftop pickleball) — @chongdashu, 2026.11.10 — [06:40-07:03]
- Made: Unreal 5.9 game (controls SHIFT RUN / Z DRIVE / X DINK).
- Model: Fable 5.2. Category 게임. Tags 다른 AI 도구 결합 / 외부 도구 조종 / 사전 설계. Badge 다른 툴
  "언리얼 5.9 · Tripo". 용어 블루프린트.
- Tools/chain: Claude Code -> Unreal 5.9 + Blender (props) + Tripo (characters); concept art by image generation;
  ElevenLabs sound.
- Prompt: not shown. Time / cost: not stated in video. Public: 플레이 링크.
- Key choice: 로직 "블루프린트 대신 C++" so the AI can read and compare code.
- Reusable technique: prefer text-native representations (C++ over visual graphs) when an agent maintains them.

### #35 볼륨 슬라이더 (volume slider "Daybreak Switch") — @vib3coded, 2026.11.10 — [07:03-07:30]
- Made: glass-capsule knob over a pixel-art room; knob position = time of day = story; music builds in layers.
- Model: Fable 5.2. Category 웹. Tags 사전 설계 / 원샷 / 셰이더. 용어 WebGL2 · Web Audio.
- Tools/chain: WebGL2 + Web Audio, no libraries.
- Prompt (on screen, first sentence verbatim): 'Make "Daybreak Switch", No. 062 in a series of web material
  studies … (no libraries; raw WebGL2 + Web Audio + a 2D pixel buffer)'. ~6,000-char spec, anatomy A4 4/4.
- Time: 10분. Cost: $8.43. Public: 프롬프트 전문.
- Reusable technique: numbers for materials and sound; a single backbone mapping (control = time = narrative).

### #34 한나절 3D 액션 게임 (half-day wuxia action game 雾锁山门) — @op7418, 2026.11.12 — [07:30-07:58]
- Made: wuxia 3D action game.
- Model: Fable 5.2. Category 게임. Tags 스킬 만들기 / 시각 피드백 루프 / 다른 AI 도구 결합. Badges 다른 툴
  "Tripo · Jimeng"; 직접 열어 봄. 용어 스킬.
- Tools/chain: 도구 "Tripo · Jimeng 명령줄".
- Prompt: not shown. Skill first sentence (on screen, Chinese verbatim): "这类项目失败的原因几乎从来不是代码写不出来，
  而是没人看过画面、没人听过声音、没人真的按过键。"
- Process: not one-shot — the creator played it 7 times flagging problems, then packaged the experience as a skill.
- Time: 약 6시간. Scale: 토큰 4억 5천만 (원글 "45억" is a typo) · HTML 30MB. Cost: not stated in video.
- Public: 플레이 링크 · 스킬 (address op7418.github.io/guizang-game-skill).
- Reusable technique: turn human playtest findings into a skill that forces look/listen/press checks.

### #33 빛나는 셰이더 효과 (glowing booster shader effects) — @Dstudio_ai, 2026.11.13 — [07:58-08:22]
- Made: glowing booster effects on a 3D VRM avatar (白雪ルナ).
- Model: Fable 5.2. Category 3D 효과. Tags 다른 AI 도구 결합 / 사람이 마무리 / 외부 도구 조종. Badge 다른 툴
  "캐릭터 Tripo · Blender MCP". 용어 셰이더, VRM.
- Tools/chain: 도구 "자작 키트 · Tripo · Blender MCP"; creator never opened Blender.
- Prompt (on screen): earlier instruction "Use models made in Tripo for about 90% of it". Japanese chat visible: the
  user asked for a mode that makes the added shaders easy to see (dark shader except glow/effects); the agent added an
  "エフェクトだけ見る" viewer mode in fx-preview.html (localhost:8766), rebuilt the Blender file with the same values,
  and exposed plume length as `build_fx.py PLUME_LEN (0.14)`.
- Process: 조절 "효과 길이는 슬라이더로 사람이" — tunables exposed as sliders for the human.
- Time / cost: not stated in video.
- Caveats: when the model built everything itself, the creator had to impose the 90% Tripo ratio.
- Reusable technique: specialist generator for assets with a fixed reuse ratio; expose tunables as sliders.

### #32 기원전 600년 바빌론 (Babylon 600 BC) — @literallydenis, 2026.11.12 — [08:22-08:41]
- Made: explorable Babylon with in-scene captions (e.g. Ishtar Gate double gate; South Palace about 600 rooms; "Heights
  and the number of animal rows are reconstructed"); camera presets PANORAMA...NIGHT; light GOLDEN/AFTERNOON/MORNING/BLUE.
- Model: Fable 5.2 · 에이전트 무리. Category 3D·역사. Tags 참고 자료 주기 / 시각 피드백 루프 / 장시간 자율 실행.
  Badge 의심 댓글 "같은 모양 반복".
- Tools/chain: 도구 "three.js · 역사 자료 · 도면".
- Prompt: not shown. Time: 8시간. Cost: not stated in video. 비공개 "참고 출처 목록".
- Process: Fable reportedly looked up history texts and plans and fixed the scene against them.
- Caveats: identical buildings in a grid; sources undisclosed.
- Reusable technique: ground historical scenes in sources and label reconstructed parts on screen.

### #31 3D 다이어리 (3D paper diary) — @Xian0063, 2026.11.11 — [08:41-09:02]
- Made: 2027 ring planner with stickers, washi tape, stamps in 3D on the web.
- Model: Opus 5.5 -> Fable 5.2. Category 웹. Tags 모델 나눠 쓰기 / 참고 자료 주기 / 다른 AI 도구 결합. Badge 직접
  열어 봄 (address xianxie6.github.io/animals-planner-2027).
- Tools/chain: image prompts (7) for assets.
- Process: usage was limited, so Opus 5.5 made every feature work first; Fable 5.2 then polished only materials
  against video of a real diary ("making it work" vs "making it look real" solved separately).
- Prompt: not shown (7 image prompts public). Time / cost: not stated in video.
- Public: 플레이 링크 · 이미지 프롬프트 7개.
- Reusable technique: cheap model first, expensive model for final polish against real footage (template 2-03).

---

## Part 3 — ranks 30-21

### #30 자연 장면 미리보기 (nature scene preview) — @polinaaAi, 2026.11.10 — [09:33-10:00]
- Made: game-like FPS nature video.
- Model: "Fable 5.2" (제작자 주장). Category 영상. No technique tags. Badge 의심 댓글 "'실제 게임 화면'이라는
  댓글 다수".
- Tools/chain: not stated in video.
- Prompt: 공개 — says "적·폭력·화면 표시 없음" (no enemies, violence or HUD), yet the video shows shooting.
- Time: 렌더 30분. Cost: 토큰 $37. Public: 플레이 링크·코드 없음.
- Caveats: many say it is real game footage; unverifiable.
- Reusable technique: compare the shared prompt against the result when vetting showcases.

### #29 웹캠 엑스레이 거울 (webcam X-ray mirror) — @HashemGhaili, 2026.11.11 — [10:00-10:21]
- Made: "X-Ray Mirror" — skull/brain/muscle layers follow your face; reveal modes (lens follows fingertip, whole
  head...), FIT TO MY HEAD sliders; footnote: real 3D dataset of one adult scaled to your head, not a medical tool.
- Model: Fable 5.2. Category 웹. Tags 참고 자료 주기 / 다른 AI 도구 결합. No badge.
- Tools/chain: 데이터 "BodyParts3D 해부 모델"; 추적 "MediaPipe 얼굴 추적".
- Prompt: not shown. Time / cost: not stated in video. Public: 내려받기.
- Feature: 영상이 컴퓨터 밖으로 안 나감 (video stays in the browser).
- Reusable technique: open science data + a tracking model, described in words, yields a working tool.

### #28 Lanternfall — @loktar00, 2026.11.11 — [10:21-10:45]
- Made: auto-battler, lantern party (WARDEN, REAVER, FLETCHER, LAMPLIGHTER) crossing the dark; all models and
  animation in code.
- Model: Fable 5.2. Category 게임. Tags 시각 피드백 루프 / 반복 개선 / 절차적 생성. Badge 직접 열어 봄
  (address loktar00.github.io/lanternfall). 용어 뼈대 애니메이션.
- Tools/chain: 도구 "three.js · 뼈대 애니메이션".
- Creator reply (on screen, verbatim): "Ask it to use skeletal animations and to analyze the walk cycle frame by
  frame until it decides it's correct."
- Time: about 5.5 h; creator intervened 16 times (~45 min). Cost: not stated in video. Public: 플레이 링크.
- Reusable technique: motion self-check (template 3-01).

### #27 꽃밭 위 비행 (flight over flower fields) — @LexnLin, 2026.11.10 — [10:45-11:08]
- Made: flyover (pasque flower, rivers, waterfall with double rainbow, flower-shaped meadow).
- Model: Fable 5.2 지휘 + Opus 5.5 서브에이전트. Category 3D. Tags 작업 분해 / 사전 설계 / 시각 피드백 루프.
  Badge 의심 댓글 "'30분'에 의문 댓글". 용어 서브에이전트.
- Rules: 규칙 "서브에이전트마다 파일 하나·공용 파일 수정 금지"; every scene is a function of time, so only fixed
  frames are re-rendered.
- Prompt: not shown. Time: 30분 (제작자). Cost: not stated in video. Public: 기획서 · 코드 저장소.
- Reusable technique: file-per-subagent + time-parametrised scenes for partial re-render.

### #26 나노봇 104만 개 (1.04M nanobots) — @chrisjdimarco, 2026.11.12 — [11:08-11:27]
- Made: 1.04 million nanobots morphing into a hand, whale, rocket.
- Model: Fable 5.2. Category 3D·시뮬레이션. Tags 사전 설계 / 물리 시뮬레이션 / 용량·성능 최적화. No badge.
- Tools/chain: 도구 "three.js · 봇마다 GPU 계산". Scale 104만 개 · 60fps.
- Process: 순서 "봇 하나 → 방 → 무리"; neighbour checks on one representative per grid cell.
- Prompt / time / cost: not stated in video.
- Reusable technique: small-to-large staging (template 3-02).

### #25 스스로 걷는 로봇 생명체 (self-walking robot creature) — @pingouh, 2026.11.12 — [11:27-11:49]
- Made: two-legged robot that walks by computation, no pre-made animation.
- Model: Fable 5.2. Category 3D·애니메이션. Tags 물리 시뮬레이션 / 반복 개선 / 사전 설계. Badge 다른 툴
  "Blender · 언리얼 5.8".
- Tools/chain: 순서 "스케치 → Blender → three.js 시제품 → 언리얼 5.8".
- Process: hundreds of simulations to find and fix falls; walking/running finished in a light three.js prototype,
  then ported to Unreal.
- Prompt / cost: not stated in video. Time: 이틀.
- Reusable technique: validate in a prototype, then move to the engine (template 3-02).

### #24 파이썬으로 움직인 블렌더 (Blender driven by Python) — @alexmichael, 2026.11.10 — [11:49-12:09]
- Made: documentary-style dinosaurs by water.
- Model: Fable 5.2. Category 영상. Tag 외부 도구 조종. No badge.
- Tools/chain: 도구 "Python → Blender"; 제작자 답 "이미지·영상 생성 모델은 안 씀".
- Prompt / time / cost: 비공개 "프롬프트·비용·공룡 모델 출처".
- Note: almost every Blender feature can be called from Python.
- Reusable technique: bpy scripting gives an agent the whole of Blender without an MCP.

### #23 거울 지구 (mirror Earth) — @mattshumer_, 2026.11.10 — [12:09-12:34]
- Made: browser game of the real Earth with live weather (Times Square, helicopter to orbit, "BREAK ANYTHING.";
  controls WASD, Shift, B, C, H, P).
- Model: Fable 5.2. Category 게임. Tags 참고 자료 주기 / 사전 설계. Badge 직접 열어 봄.
- Tools/chain: hosted on spawn.co (spawn.co/@mattshumer/earth).
- Creator write-up (on screen, verbatim): "One agent owning the whole thing end-to-end is the best pattern here."
  요령 "에이전트 하나가 끝까지 · 화풍은 예시로".
- Status: 아직 제작 중. Time / cost: not stated in video.
- Caveats: many comments report it fails to load. Narrator: opposite of #42's ten-way split.
- Reusable technique: lock art style with examples first; one agent end-to-end (template 3-03).

### #22 편집자에게 보내는 영상 (video to editors) — @ChrisGPT, 2026.11.10 — [12:34-12:53]
- Made: vertical motion graphic "final_FINAL_v7.mp4" — "to: every video editor", "I'M", "2D?", SHAPE MORPH, POP,
  CHROME REFLECTIONS, LIGHT + SHADOW "3D".
- Model: Fable 5.2 (제작자: 음악까지 100%). Category 영상. Tag 원샷. No badge.
- Tools/chain / prompt: not stated in video. Time: 20분 · 요청 한 번. Cost: not stated in video.
- Limit: 한계 "모델은 소리를 듣지 못한다" (creator); audio criticised in comments.
- Reusable technique: a human should judge audio (Limits #4).

### #21 3D 꽃밭 (3D flower field) — @mixie3D, 2026.11.14 — [12:53-13:13]
- Made: every flower is 3D.
- Model: Fable 5.2. Category 3D. Tags 외부 도구 조종 / 사람이 마무리. Badges 홍보 "편집기 Mixar 회사 계정";
  사람 아티스트 참여 "팀 아티스트가 연출". 용어 Cycles.
- Tools/chain: 도구 "Mixar(블렌더 기반 편집기) · Cycles 렌더".
- Prompt: 방법 "재귀 프롬프트" (no explanation). Time / cost: not stated in video.
- Reusable technique: none verifiable — method undisclosed, human artist directed.

---

## Part 4 — ranks 20-11

### #20 컴퓨터 그래픽의 역사 (history of computer graphics) — @aollivier82, 2026.11.11 — [13:43-14:10]
- Made: the same lighthouse-at-sea scene redrawn at each era's graphics level (1980 wireframe ... 2026 photoreal).
- Model: Fable 5.2 (제작자: 창작의 99%). Category 영상. Tags 열린 요청 / 원샷. Badge 의심 댓글 "연도별
  그래픽이 실제와 다르다는 지적".
- Prompt: 공개 안 됨 · 주제 한 줄. Tools: 모름 (제작자: 기록이 지워짐). Time / cost: not stated in video.
- Caveats: differs from real history (2001 -> 2026 jump).
- Reusable technique: for factual topics, give a timeline first.

### #19 접는 폰 속 윈도우 11 (Windows 11 on a foldable) — @ammaar, 2026.11.12 — [14:10-14:33]
- Made: Windows 11 ARM running on a foldable phone via a whole virtual PC.
- Model: Gemini 4 Carbon (only Gemini work in the 50). Category 기기. Tags 작업 분해 / 장시간 자율 실행. No badge.
  용어 JIT 변환기.
- Tools/chain: 도구 "Antigravity 에이전트 무리" (Antigravity app and Google AI Studio "Build with Gemini 4 Carbon"
  visible). 만든 것 "가상 PC · JIT 변환기 · 가상 장치".
- Prompt / cost: not stated in video. Time: 2시간.
- Public: 코드 저장소 (애플 실리콘 맥 필요); replication also needs a Windows installer.
- Reusable technique: agent swarm on a decomposed systems project (non-Claude data point).

### #18 외부 에셋 없는 3D 장면 (3D scene without external assets) — @chetaslua, 2026.11.13 — [14:33-14:57]
- Made: 90-second film of red and white dragons; one HTML, no image/model/sound files.
- Model: Fable 5.2. Category 3D. Tags 참고 자료 주기 / 반복 개선 / 다른 AI 도구 결합. Badge 다른 툴 "Midjourney
  그림을 참고로".
- Tools/chain: 도구 "three.js · 에이전트 공용 게시판".
- Process: three steps — Midjourney image as reference -> recreate exactly in code -> 12 h of only saying what looks
  off. Agents saved tokens by reusing each other's work via a shared bulletin board.
- Prompt: not shown. Time: 12시간. Cost: not stated in video. Public: 소스 코드.
- Reusable technique: recreate a reference image in code, revise by pointing at defects (template 4-02).

### #17 10분 만에 만든 서비스 소개 영상 (10-minute product video) — @mathiaschpl, 2026.11.10 — [14:57-15:16]
- Made: promo video for the creator's own browser extension (Weespy: "Weespy tells you all about Higgsfield").
- Model: Fable 5.2만 · 스킬·플러그인·MCP 없음. Category 영상·광고. Tags 원샷 / 사람이 마무리. Badge 홍보
  "자기 서비스 광고".
- Prompt: 공개 안 됨 — "프롬프트가 아니라 과정". Music: 사람이 미리 고름.
- Time: 10분 (run time only; preparation undisclosed). Cost: not stated in video.
- Reusable technique: none verifiable; treat "10 minutes" as run time (Limits #2).

### #16 꿈속 보트 여행 (dream boat journey "What the Water Keeps") — @kevin_t_ngo, 2026.11.10 — [15:16-15:36]
- Made: game sailing through eight dreamlike worlds.
- Model: Fable 5.2. Category 게임. Tag 다른 AI 도구 결합. Badges 다른 툴 "Suno v6 · Tripo"; 직접 열어 봄
  (address what-the-water-keeps.vercel.app).
- Tools/chain: 예고편 음악 "Fable이 CC0 악기 샘플로 작곡"; 게임 음악 Suno v6; 캐릭터 Tripo.
- Prompt / time / cost: not stated in video. Public: 플레이 링크.
- Tip: with recorded samples, a model that can't hear still composes with real instrument timbres.
- Reusable technique: compose from CC0 recorded samples rather than synthesised tones.

### #15 스케치 속을 걷다 (walk into a sketch) — @XRarchitect, 2026.11.13 — [15:36-15:56]
- Made: walkable space from a hand sketch with style switches (realistic, cel-shaded, night).
- Model: Fable 5.2. Category 3D·건축. Tags 다른 AI 도구 결합 / 참고 자료 주기. Badge 다른 툴 "공간은 World Labs
  Atlas". 용어 가우시안 스플랫, 후처리.
- Tools/chain: 순서 "손 스케치 → 이미지 → Atlas 3D → three.js"; Fable 몫 "1인칭 이동 · 화풍 전환 · 후처리".
- Prompt / time / cost: not stated in video. Public: 체험 링크 없음.
- Reusable technique: another tool builds the space, Fable builds the experience (Limits #6).

### #14 컴퓨터 조립 (PC assembly video) — @MrTacticalX, 2026.11.13 — [15:56-16:27]
- Made: 35-second PC-parts assembly video (HELIX CPU, KYRO RAM, VOLTARC PSU, NOVAFORCE GPU, GLACIA AIO).
- Model: Fable 5.2 · 에이전트 3개. Category 3D. Tags 작업 분해 / 사전 설계 / 시각 피드백 루프. Badge 의심 댓글
  "'외부 모델 아니냐' 댓글".
- Tools/chain: 도구 "Blender(창 없이 실행) · ffmpeg".
- Prompt (on screen, summary of public instructions): "직접 만들지 말고 관리자가 돼라. 서브에이전트 하나에 완전한
  브리프를 넘기고, 최종 렌더 전에 목표 그림과 최소 세 번 비교하라".
- Process: plan approved first; target image vs test render compared and fixed >= 3 times, then final render.
- Time: 7시간 41분. Cost: $138.82; sequel (Fable + Opus 5.5) $118.66.
- Public: 방법 전체 (X 아티클).
- Reusable technique: manager-only main agent + one subagent with a complete brief (template 4-01).

### #13 로봇 공학 교육 사이트 (robotics learning site) — @0xMovez, 2026.11.11 — [16:27-16:50]
- Made: "Robotics Lab" — 8 real boards (Arduino Uno R3, Arduino Nano, Arduino Mega 2560 R3, ESP32 DevKit V1,
  NodeMCU (ESP8266), Raspberry Pi Pico, STM32 Blue Pill, Raspberry Pi 4 Model B) rotatable in 3D; part cards;
  assembly kit (19 parts, "low parts first"), soldering and wiring missions.
- Model: Fable 5.2. Category 웹·교육. Tags 절차적 생성 / 물리 시뮬레이션. Badge 직접 열어 봄 (address
  robotics-lab-app.vercel.app).
- Tools/chain: 방법 "보드를 사진·3D 파일 없이 코드로" (down to traces and silkscreen).
- Prompt / time / cost: not stated in video. Public: 플레이 링크.
- Caveats: mistakes like cold solder joints are hard to learn in a simulation.
- Reusable technique: procedural, code-only replicas of real hardware for teaching.

### #12 꿈의 영상 (the dream video) — @anabology, 2026.11.10 — [16:50-17:21]
- Made: 4-minute music video from the request "make the video you dream of"; production log public.
- Model: Fable 5.2. Category 영상. Tags 다른 AI 도구 결합 / 사람이 마무리 / 사전 설계. Badge 다른 툴
  "Suno · GPT Image · Seedance 2.5". 용어 SVG.
- Tools/chain: 도구 "SVG 세트 13장 → GPT Image → Seedance 2.5 · 노래 Suno".
- Prompt: the dream-video request (exact text not shown). Box 제작 기록의 교훈 (verbatim): "The video model does
  exactly what it reads".
- Human role: 요청 · 계획 승인 · 메모 1번 · 노래 고르기. Time: 약 9시간 · 요청 두 번. Cost: not stated in video.
- Caveat: first version failed on the song — Fable, unable to hear, picked the worst track from descriptions ->
  rule: humans pick songs by ear.
- Reusable technique: human picks music (template 4-03); write video-model prompts literally.

### #11 한 줄로 시킨 최강의 영상 (one-line ultimate video) — @suna_gaku, 2026.11.10 — [17:21-17:45]
- Made: "FABLE 5.2 — ONE-PROMPT DEMO REEL" ("プロンプト1つ。素材ゼロ。すべてコード。"), incl. a raymarched mandelbulb
  section with its own code overlay, and an original song.
- Model: Fable 5.2 · 추론 강도 중간. Category 영상. Tags 열린 요청 / 원샷 / 장시간 자율 실행.
- Prompt (on screen, Japanese verbatim): "今の実力を見せつける最強の動画を見せて" (show me the ultimate video that
  shows what you can do now).
- Process: unprompted, it composed an original song first. Time / cost: not stated in video.
- Public: 요청 원문 · 사용기.
- Creator tips: Fable is slow — hand it everything you want at once; Fable designs, Opus or Codex implements.
- Reusable technique: batch requests for slow models; split design vs implementation across models.

---

## Part 5 — ranks 10-1

### #10 프롬프트 한 번으로 만든 블렌더 방 (Blender room from one prompt) — @rileybrown, 2026.11.10 — [18:15-18:46]
- Made: film of Claude working through the night at a desk (captions "It began with one sentence.", "Then it worked
  through the night.").
- Model: Fable 5.2. Category 3D. Tags 사전 설계 / 다른 AI 도구 결합 / 비용 관리. Badge 다른 툴 "렌더 RunPod ·
  음악 ElevenLabs". 용어 RunPod.
- Tools/chain: 도구 "Blender · 웹페이지 화면 · GPU 10대".
- Prompt (on screen, opening verbatim): "Hey I want you to create a video using Blender like we have in the past…".
  Note: the laptop UI inside the film (typed "Build a world no one has seen. Then make the film.", "Spawning 8
  agents in parallel, one worktree each", 7:12:04 elapsed, 214/214 tests) is film content, not the creator's prompt.
- Process: the laptop screen is a web page that draws any given moment, captured as 1,345 frames and placed on the
  in-Blender screen; one file of typing timestamps drives screen, keyboard and SFX in sync.
- Time: render 51분 43초. Cost: render $5.75 on 10 GPUs; 비공개 "Claude 사용 비용".
- Reusable technique: time-indexed render page + one shared timing file for A/V sync.

### #9 평면도에서 3D 집으로 (floor plan to 3D house) — @everestchris6, 2026.11.11 — [18:46-19:13]
- Made: walkable 3D house from a floor plan (plan overlay "12' CEILING HEIGHT").
- Model: Fable 5.2. Category 3D·건축. Tags 시각 피드백 루프 / 수치로 검증 / 사전 설계. Badge 홍보 "사업 소개 ·
  모임 가입 유도".
- Tools/chain: 도구 "Blender · three.js · 빛 굽기".
- Prompt (on screen): 원칙 원문 "the builder never grades its own work."; 자율 실행 (EN summary) "나는 질문에 답하지
  않는다. 스스로 결정하고 계속 진행하라".
- Process: 검증 "방마다 새 비평가 · 문제 5개까지" — each room's render + real photos to a fresh critic, numeric fixes
  until it passes.
- Time / cost: not stated in video. Public: 프롬프트 전문 (원글).
- Caveats: commenters doubt dimensional accuracy (a 30 cm wall error gives it away).
- Reusable technique: fresh critic per unit, numeric fixes capped at 5 (template 5-01).

### #8 뉴욕 오픈 월드 CROSSTOWN — @mattshumer_, 2026.11.11 — [19:13-19:43]
- Made: browser open world of part of Manhattan (Empire State, Flatiron, flyable helicopter).
- Model: Fable 5.2. Category 게임. Tags 시각 피드백 루프 / 참고 자료 주기 / 장시간 자율 실행. Badge 과장 문구
  "록스타 8년 vs Fable 7일". 용어 건틀릿 루프.
- Prompt: key instruction one line, "use a gauntlet loop" (exact text not shown).
- Diagram "건틀릿 루프: 진짜를 고르게 한다": ① 만든다 (Fable 5.2, a few NYC blocks first) -> ② 나란히 놓기 (built
  scene + real NYC photo) -> ③ 눈가림 판정 (a separate AI picks which is real) -> ④ 고친다 (fix what gave it away
  first). 제작자 요령: 루프가 멈추면 새로 시작한다 · 도시 전체가 아니라 몇 블록부터.
- Time: 글 올릴 때 12시간째. Cost: not stated in video. Public: 플레이 링크 · B 키 피드백.
- After launch: five updates in a day from player feedback. Creator: "not GTA".
- Reusable technique: spot-the-real blind discrimination loop (template 5-02).

### #7 메타 광고 집행 (Meta ad campaign) — @andreysuperior, 2026.11.14 — [19:43-20:05]
- Made: an agent team ran a Meta ad campaign from scratch to publishing (phone video, overlay "Fable 5.2 + Meta Ads",
  Ads Manager "Create new campaign").
- Model: Fable 5.2 · 에이전트 팀. Category 에이전트. Tags 외부 도구 조종 / 비용 관리. Badge 의심 댓글 "진위 의문 ·
  데모 계정".
- Tools/chain: 방법 "API 대신 브라우저 화면을 직접 조작".
- Safety: 안전장치 "하루 예산 상한 · 넘으면 사람 승인" (creator recommendation).
- Prompt: 비공개 "프롬프트 · 에이전트 구성". Time / cost: not stated in video.
- Caveats: authenticity doubts (demo account) unanswered.
- Reusable technique: spend cap + human approval above it (template 5-03).

### #6 유화 같은 게임 (oil-painting game) — @BlendiByl, 2026.11.11 — [20:05-20:33]
- Made: walk through a forest that looks painted in oil (presets Autumn wood, Aurora).
- Model: Fable 5.2. Category 게임. Tags 수치로 검증 / 용량·성능 최적화 / 절차적 생성. Badge 직접 열어 봄
  (address patch.gg/blendi/oil-paint).
- Process: not a filter — one brushstroke per 3D point (~1.5M per frame).
- Tips (two): strokes fixed in world space so they don't slide as you move; a jitter + frame-time test script lets
  the model check in numbers (검증 "흔들림 · 프레임 시간 측정 스크립트").
- Prompt: not stated in video. Time: 1시간 이내. Cost: not stated in video. Scale: 200 fps on RTX 4090.
- Public: 오픈소스 · 플레이 링크.
- Reusable technique: instrument what the model can't perceive (jitter/frame time) with scripts.

### #5 제논의 역설 (Zeno's paradox) — @anxuanng, 2026.11.10 — [20:33-20:59]
- Made: zoom that halves the distance between two fingertips down to atoms (on-screen ruler 2.83 cm, halved 0 times
  ... 493 µm fingerprint ridges ... 74.9 µm dead skin cells ... 42.2 nm keratin filaments ... 2.74 nm, halved 23
  times, atoms of keratin).
- Model: Fable 5.2. Category 영상·과학. Tags 참고 자료 주기 / 외부 도구 조종 / 사전 설계. Badge 커뮤니티 노트
  "역설과 원자 물리를 섞었다는 지적". 용어 단백질 데이터 은행(PDB), 커뮤니티 노트.
- Tools/chain: 도구 "자체 3D 엔진을 MCP로 조종"; 자료 "PDB 실제 케라틴 구조 · 실제 크기 자".
- Prompt / time / cost: not stated in video. 조회 2,400만 (most-watched work).
- Caveats: Community Note says it mixes the paradox with atomic physics; creator agreed.
- Reusable technique: make the model use real data (PDB, real scale).

### #4 처음부터 만든 1인칭 슈팅 게임 (FPS from scratch) — @felixrieseberg (Anthropic employee), 2026.11.10 — [20:59-21:29]
- Made: dockyard FPS (objective "CUT THE THREE UPLINK RELAYS", "HOLD E — CUT RELAY B").
- Model: Fable 5.2. Category 게임. Tags 원샷 / 장시간 자율 실행 / 절차적 생성. Badge 의심 댓글 "앞 대화에 이어진
  요청 · '원샷' 논쟁". 용어 캐시.
- Prompt (on screen, opening verbatim): "You know, you should also build me a FPS."; narration quotes the paragraph's
  scope line "AAA quality, but keep the scope to one small level". Creator quote (verbatim): "the age of prompt
  engineering is basically over".
- Process: 8시간 · 사람 피드백 없음. Cost: API 약 $550 · 입력 4억 4,500만 (대부분 캐시).
- Result: textures and models all shader code; 결과 "HTML 1개 약 1.4MB". Public: 플레이 링크.
- Caveats: continued an earlier conversation, so "one-shot" is debated.
- Reusable technique: ambitious quality bar + tight scope ("one small level"); long cached runs are cheap per token.

### #3 코드로 쌓은 세포 (cell built in code) — @claudeai (Anthropic official launch post), 2026.11.11 — [21:29-21:52]
- Made: illustrated animal cell built organelle by organelle (footer "Audio and visuals rendered with Claude Code").
- Model: Fable 5.2. Category 3D·과학. Tags 작업 분해 / 사전 설계. Badge 앤트로픽 공식. 제작 Kevin Ngo (16위 제작자).
- Process: 방법 "소기관 하나씩 코드로" (not the whole cell at once).
- Explanation cards (on screen, verbatim): "Cell membrane — A film of fats, two layers thick, with protein gates.
  Really 5 nanometers thick. Drawn far thicker."; "Nucleus — Stores DNA: the instructions for making proteins.
  About 2 meters of DNA, drawn as loose thread…"; "Nucleolus — Builds ribosomes, in two halves".
- Prompt: 비공개. Time / cost: not stated in video.
- Reusable technique: label where a scientific drawing departs from reality.

### #2 고흐의 별이 빛나는 밤 라이드 (Starry Night ride) — @ebbyamir, 2026.11.11 — [21:52-22:21]
- Made: Van Gogh riding a bike through The Starry Night.
- Model: Fable 5.2. Category 게임. Tags 참고 자료 주기 / 셰이더 / 반복 개선. Badge 직접 열어 봄 (address
  starrynightrider.com).
- Process: (from the site code) sky centre is a scan of the painting; outside it shaders extend it with colours and
  stroke angles measured from the original; code comments keep abandoned approaches with reasons.
- Controls: F키 내려 걷기 · T키 극장 모드. Time: 6~8시간 (다른 일 하면서). Prompt / cost: not stated in video.
- After launch: comment requests became features within a day.
- Caveats: strong backlash against AI art.
- Reusable technique: extend the original instead of discarding it; keep a "tried and abandoned, why" log in comments.

### #1 32년 된 지프 (32-year-old Jeep) — @zulali, 2026.11.11 — [22:21-22:50]
- Made: diagnostics and memory work on a 1994 Jeep with no diagnostic port, via a $3 Arduino Nano (off-screen work).
- Model: Fable 5.2 only edited the video. Category 하드웨어. Tags 외부 도구 조종 / 다른 AI 도구 결합 / 스킬 만들기.
  Badge 다른 툴 "진단 Claude Code · 메모리 Codex". 용어 Arduino.
- Tools/chain: 장비 "3달러 Arduino Nano"; Claude Code did diagnostics, Codex the memory work. On screen the Claude
  Code session reports the engine computer's inverted-logic echo, a 1k pull-up on wire A overpowering the transmit
  line, reflashing the Nano, "battery 12.38 V and no stored fault codes", a 12-second engine-off sample.
- Human role: 배선과 운전 only.
- Rules (on screen, AGENTS.md verbatim): rule 1 "Reading is safe; three things are not just reading. Ask before each
  one"; rule 2 "Wire color is not evidence" (번역: 선 색깔은 증거가 아니다. 직접 재라).
- Time / cost: not stated in video. Public: 코드 · AGENTS.md · 스킬.
- Reusable technique: reads free, risky actions gated per action; measure instead of trusting labels (template 5-03).

---

## Coverage audit (vs `5xOdW1uoqLg.md` section B)
COMPLETE = section B already held every substantive fact the video gives. FIXED = this audit added card fields, verbatim
on-screen text, badges, links or caveats that B lacked. No factual error was found in B.

| # | Status | Added in this file |
|---|---|---|
| 50 | COMPLETE | (card wording only) |
| 49 | FIXED | verbatim on-screen prompt, effort High, attached-assembly folder |
| 48 | COMPLETE | — |
| 47 | FIXED | 공개 "오픈소스 예정", card tags |
| 46 | FIXED | prompt "Paint the Starry Night", 비교 영상 badge, robot try-out link |
| 45 | COMPLETE | (demo UI details) |
| 44 | FIXED | verbatim creator reply, 다른 툴 badge, storyboard sheet |
| 43 | COMPLETE | — |
| 42 | FIXED | full diagram, preview-vs-plan and 2-px rules, 표기 오류 badge, "blog summary" source caveat |
| 41 | FIXED | verbatim prompt "Build me Leonardo da Vinci's flying machine", sim UI |
| 40 | COMPLETE | — |
| 39 | FIXED | 직접 열어 봄 + address noniv.github.io/abyssal-garden |
| 38 | FIXED | ~9 named agent cursors in Blender (parallel agents), card fields |
| 37 | FIXED | structure diagram build-shoot-critique-fix + stop rule |
| 36 | COMPLETE | — |
| 35 | COMPLETE | — |
| 34 | FIXED | Chinese verbatim skill sentence, address op7418.github.io/guizang-game-skill |
| 33 | FIXED | Japanese chat evidence (effects-only viewer mode, PLUME_LEN tunable) |
| 32 | FIXED | in-scene captions labelling reconstructed parts, presets |
| 31 | FIXED | address xianxie6.github.io/animals-planner-2027, 직접 열어 봄 |
| 30 | COMPLETE | — |
| 29 | COMPLETE | (app UI details) |
| 28 | FIXED | address loktar00.github.io/lanternfall, 직접 열어 봄 |
| 27 | COMPLETE | — |
| 26 | COMPLETE | — |
| 25 | COMPLETE | — |
| 24 | COMPLETE | — |
| 23 | COMPLETE | (controls) |
| 22 | COMPLETE | — |
| 21 | COMPLETE | — |
| 20 | COMPLETE | (tools unknown because records were erased) |
| 19 | COMPLETE | — |
| 18 | COMPLETE | — |
| 17 | COMPLETE | (product name Weespy) |
| 16 | FIXED | address what-the-water-keeps.vercel.app |
| 15 | COMPLETE | — |
| 14 | COMPLETE | — |
| 13 | FIXED | full 8-board list, address robotics-lab-app.vercel.app |
| 12 | COMPLETE | (4-minute length) |
| 11 | COMPLETE | — |
| 10 | FIXED | clarified the in-film "Build a world…" UI is film content, not the creator's prompt |
| 9 | COMPLETE | — |
| 8 | COMPLETE | — |
| 7 | COMPLETE | — |
| 6 | FIXED | address patch.gg/blendi/oil-paint |
| 5 | COMPLETE | (full ruler sequence) |
| 4 | COMPLETE | — |
| 3 | FIXED | verbatim explanation-card text |
| 2 | COMPLETE | (F/T key controls) |
| 1 | COMPLETE | (Claude Code screen excerpts) |

**Final count: 50/50 cases covered — 31 COMPLETE, 19 FIXED, 0 errors corrected.**
Also covered: the 5 template slides match the narration; the 2 bonus works (@semichenkko, @leo114119) are in A5/A7.

## Techniques/tools not yet in the ontology (proposals; nothing edited)
Checked with `scripts/onto.py find` and INDEX/entries greps on 2026-12-11. Most techniques from this video are already
entries (strat-blind-critic-subagent, strat-layout-contract-file-ownership, strat-reference-image-first-build,
strat-small-to-large-staged-build, strat-model-split-build-vs-polish, strat-spec-prompt-priorities-done-condition,
strat-instrument-unperceivable-quality, strat-ground-in-real-data, strat-human-gate-irreversible-actions,
strat-claude-director-specialist-generators, strat-agent-readable-artifact-formats, strat-3d-scene-realism-lighting,
tool-creative-asset-generators, model-claude-fable-5-2). Remaining gaps:

1. **INDEX keyword gaps (UPDATE INDEX lines only).** These terms are in entry bodies but return nothing in INDEX, so
   lookups miss them: `gauntlet|spot-the-real|눈가림` -> strat-blind-critic-subagent; `skeletal|walk cycle|뼈대` ->
   strat-instrument-unperceivable-quality; `acting|character sheet|연기 지시` -> strat-claude-director-specialist-generators;
   `Arduino|AGENTS.md rules|wire color` -> strat-human-gate-irreversible-actions; `MediaPipe|BodyParts3D|PDB` ->
   strat-ground-in-real-data; `RunPod|Higgsfield|filmera|Jimeng` -> tool-creative-asset-generators.
2. **UPDATE strat-layout-contract-file-ownership** (#42): add the two diagram rules missing from the entry — each
   subagent renders a preview through the shooting camera and compares it with the plan; no detail smaller than 2 px
   on screen. Also note #42's prompt is a company-blog summary, not the real transcript.
3. **UPDATE strat-instrument-unperceivable-quality** (#34): add the skill's address op7418.github.io/guizang-game-skill
   and the verbatim Chinese first sentence, so the skill can be fetched and evaluated (candidate skill entry
   `skill-guizang-game` after a look at its contents).
4. **UPDATE tool-creative-asset-generators**: add Mixar (Blender-based 3D editor whose company drove it with Fable 5.2,
   #21; promo, method undisclosed) and spawn.co (host where #48/#23 games are published).
5. **UPDATE strat-prompt-cache-friendly-sessions** (#4): real data point — an 8-hour autonomous build used 445M input
   tokens, mostly cache hits, for ~$550 API-equivalent; supports keeping long runs in one append-only session.
6. **UPDATE strat-agent-readable-artifact-formats** (#27): every scene written as a function of time so only the
   fixed frames are re-rendered (the #10 shared timestamp file is already in the entry; #27 is not in any entry).
7. **UPDATE strat-vet-ai-showcase-claims**: add three checks the entry lacks — model-version label errors in the clip
   (#42 shows "Fable 5.5"; the post says 5.2), in-film UI that looks like a prompt but is film content (#10 "Build a
   world no one has seen…"), and "one-shot" claims that continued an earlier conversation (#4).
8. **NEW (watch, optional) model-gemini-4-carbon** or a line in a competitor note: Gemini 4 Carbon + Antigravity agent
   swarm (#19) and GPT-6 Astra leading on a same-prompt robot-arm test (#46, YAM arm, interventions disclosed). Today
   these sit only inside model-claude-fable-5-2; a separate watch entry helps model-choice lookups.
