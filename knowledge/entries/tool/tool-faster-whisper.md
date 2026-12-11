---
id: tool-faster-whisper
type: tool
title: faster-whisper (and whisper.cpp) - local speech-to-text
summary: "Local Whisper transcription: faster-whisper (CTranslate2, GPU/CPU, Python) or whisper.cpp (C++, no Python); for videos without captions."
keywords: [whisper, speech recognition, transcription, stt, generate subtitles, podcast, speech to text, faster-whisper, transcribe audio, whisper.cpp, audio to text, transcribe meeting, lecture recording, local transcription, voice memo]
tags:
  activity: [video-parsing]
  object: [youtube, audio]
  technique: [cli]
status: active
alternatives: [tool-yt-dlp]
related: [tool-ffmpeg]
implements: [strat-video-production-pipeline, strat-meeting-notes-action-items]
superseded_by: none
source_url: https://github.com/SYSTRAN/faster-whisper
install: "pip install faster-whisper"
signals: {stars: 27406, last_commit: 2026-11-25, official: no}
last_verified: 2026-12-11
---
## What
- faster-whisper: up to ~4x faster than openai/whisper with same accuracy, int8 quantization, VAD, word timestamps.
- whisper.cpp (ggml-org, 56k stars): portable C/C++ build, runs well on CPU/Apple/Vulkan, no Python.
- openai/whisper (114k): reference implementation, slower.

## When to use / not
- Use when a video/podcast has no or poor captions, or audio must stay local (privacy).
- If captions exist, fetching them is far cheaper.

## Pros / Cons
- + Free, offline, Korean supported (large-v3 / turbo models best for Korean).
- - Large models need GPU/VRAM; CPU transcription of long videos is slow.

## vs alternatives
- mcp-youtube-transcript: existing captions only; prefer when available.
- Hosted STT APIs (OpenAI, Deepgram, transcribe-so plugin): faster, paid, audio leaves the machine.
- mcp-elevenlabs: cloud voice platform (TTS for narration; ElevenLabs also sells Scribe STT via its API); use faster-whisper for free local transcription.

## Sources
- https://github.com/SYSTRAN/faster-whisper ; https://github.com/ggml-org/whisper.cpp
