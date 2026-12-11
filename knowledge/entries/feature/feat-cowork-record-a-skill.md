---
id: feat-cowork-record-a-skill
type: feature
title: "Cowork 'Record a skill': demonstrate a task on screen, Claude writes the skill"
summary: "Cowork + > Record a skill: record screen + narration doing a task; Claude makes a reusable skill (Mac desktop, Pro/Max/Team, Jul 21 2026)."
keywords: [record a skill, screen recording, record my screen, demonstrate task, cowork, make a skill, show claude how, demonstrate a task, teach by demonstration, skill from recording, learn my steps, show on screen, watch me do, teach claude task, repeat my workflow]
tags:
  activity: [automation, meta]
  object: [claude-app, desktop]
  technique: [skill, browser-automation]
status: active
alternatives: [skill-anthropic-skill-creator]
related: [feat-skills]
superseded_by: none
source_url: https://claude.com/changelog/record-a-skill
signals: {official: yes, published: 2026-07-21}
stage: ga
os: [macos]
last_verified: 2026-12-11
---
## What
GA Jul 21 2026 in the Claude desktop app for Mac, Pro/Max/Team. In Cowork choose **Record a skill** from the
composer's + menu (support docs also list Customize > Skills > Add > Record your screen), do the task while narrating
steps and reasons, and Claude turns the recording into a skill it can run again, naming the tools and integrations
it uses. You can create a new skill or update an existing one; review the proposed skill before saving.
Demo (video): a 23 s recording saved as `/file-expenses`.

## When to use / not
- Use: GUI chores with no connector (weekly supplier-portal download, expense filing), or when explaining in text
  is harder than showing.
- Not: tasks with an API/connector (build the skill from that instead); steps with passwords or payments.

## Pros / Cons
- Pros: non-developers capture know-how without writing SKILL.md; narration carries the "why".
- Cons: Mac desktop only at launch; recorded UI paths break when sites change; screenshots are stored with the task.

## vs alternatives
- skill-anthropic-skill-creator / "turn what we just did into a skill" (feat-skills): text route, any surface.

## Sources
- https://claude.com/changelog/record-a-skill (fetched 2026-12-11)
- https://support.claude.com/en/articles/12512198-use-custom-skills
- https://www.youtube.com/watch?v=S2bgAvhOync (Eric Tech, 2026-11-26; [04:55]-[05:20]; detail in research/videos/S2bgAvhOync.md)
