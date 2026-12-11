---
id: feat-voice-dictation
type: feature
title: Voice dictation (/voice, hold or tap Space to speak)
summary: "/voice: push-to-talk (hold Space) or tap mode; speech transcribed live into the prompt; free of usage limits; needs a claude.ai login."
keywords: [voice mode, voice input, speak instructions, dictation, voice, microphone, speak my prompt, push to talk, talk to claude, hands free, speech input, instead of typing, no typing]
tags:
  activity: [meta, planning]
  object: [claude-code, audio]
  technique: [prompting]
status: active
alternatives: []
superseded_by: none
source_url: https://code.claude.com/docs/en/voice-dictation.md
install: "/voice   (or /voice hold | tap | off)"
signals: {official: yes}
last_verified: 2026-12-11
---
## What
- `/voice` enables dictation (persists across sessions); hold Space to record (hold mode) or tap to start and tap
  again to send (tap mode). Speech streams live into the prompt input, so voice and typing mix. Works in the CLI,
  agent view (dictate to a background session), the VS Code extension and the Desktop composer ("Listening...").
- Or in user settings: `"voice": {"enabled": true, "mode": "tap"}`. Language set in `/config`. Transcription does not consume messages/tokens or count toward `/usage` limits.

## When to use / not
- Use: long briefs - talking through a task naturally adds the why, what you tried and what worries you, which
  typed prompts tend to omit (practitioner claim).
- Not: API-key, Bedrock/Vertex/Foundry auth; cloud or SSH sessions and VS Code Remote (mic must be local);
  WSL without WSLg.

## Notes
- Audio is sent to Anthropic for transcription (not processed locally); see the data-usage docs.
- Older single-key setting `voiceEnabled` still exists; prefer the `voice` object.

## Sources
- https://code.claude.com/docs/en/voice-dictation.md
- https://code.claude.com/docs/en/commands (/voice [hold|tap|off])
- https://www.youtube.com/watch?v=O7DN7V65F4k (Maddy Zhang 2026-12-06; voice tip [02:41]-[03:04])
