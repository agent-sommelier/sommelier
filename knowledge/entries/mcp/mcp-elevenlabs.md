---
id: mcp-elevenlabs
type: mcp
title: ElevenLabs MCP (hosted, official) - TTS narration and voice tools
summary: "Official hosted ElevenLabs MCP (OAuth) for text-to-speech narration and voice agents; the old local elevenlabs-mcp repo is archived."
keywords: [elevenlabs, tts, text to speech, narration, dubbing, voiceover, ai voice, voice agent, read aloud, voice clone, audiobook, podcast voice]
tags:
  activity: [video-production, sns-management]
  object: [audio, youtube]
  technique: []
status: active
alternatives: [tool-faster-whisper, tool-creative-asset-generators]
implements: [strat-video-production-pipeline]
superseded_by: none
source_url: https://elevenlabs.io/docs/eleven-agents/operate/hosted-mcp
install: "Claude: + > Add connector > Add custom connector, URL https://api.elevenlabs.io/v1/mcp, sign in (OAuth)"
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- Hosted server `https://api.elevenlabs.io/v1/mcp`, OAuth into your ElevenLabs workspace (no API key in the client);
  EU/India/Singapore residency URLs exist. Tools: generate speech (returns a short-lived download link), plus voice-agent
  management (create/update/delete agents, transcripts, knowledge base, tests). The Claude connector-directory variant
  omits image/video/music generation.
- Previous local server `elevenlabs/elevenlabs-mcp` (uvx, API key; TTS, voice cloning, transcription, sound effects,
  audio isolation) was archived 2026-08-20 in favor of the hosted one - do not install it new.
- ElevenLabs credits are consumed per character/second; the free tier is small (10k credits/month per the old README).

## When to use / not
- Use: narration/voice-over for YouTube, Shorts, explainers; Korean is among supported languages of the multilingual models.
- Not: transcription of your own footage on a GPU machine - tool-faster-whisper is free and local.

## vs alternatives
- tool-faster-whisper: free local STT; ElevenLabs' cloud STT (Scribe) is sold via its API but is not listed in the hosted
  MCP page - for captions prefer faster-whisper.
- tool-creative-asset-generators: catalogue incl. other voice/music generators (Suno, etc.).

## Notes
- Agent updates via MCP publish directly to the target branch (main by default) and deletes are destructive - review calls.
- Voice cloning of a real person needs their consent; disclose AI voice where platforms require it.

## Sources
- https://elevenlabs.io/docs/eleven-agents/operate/hosted-mcp ; https://github.com/elevenlabs/elevenlabs-mcp (archived notice)
