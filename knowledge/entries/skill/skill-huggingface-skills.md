---
id: skill-huggingface-skills
type: skill
title: Hugging Face skills (official)
summary: "Official HF skills: hf CLI, datasets, model training with TRL, vision training, Gradio, Spaces, papers, Jobs, Trackio, transformers.js."
keywords: [hugging face, model training, fine-tuning, dataset, machine learning, train a model, datasets, gradio, hf spaces, transformers, hf hub, share a model, ml demo app, vision model training]
tags:
  activity: [ai-engineering, data-analysis]
  object: [huggingface]
  technique: [plugin]
status: active
alternatives: [skill-k-dense-scientific-skills]
superseded_by: none
source_url: https://github.com/huggingface/skills
install: "/plugin marketplace add huggingface/skills && /plugin install hf-cli@huggingface-skills"
signals: {stars: 11495, last_commit: 2026-12-10, official: yes}
last_verified: 2026-12-11
---
## What
Skills: hf-cli, huggingface-datasets, trl-training, huggingface-vision-trainer, train-sentence-transformers,
huggingface-gradio, huggingface-spaces, huggingface-papers, huggingface-zerogpu, huggingface-trackio,
transformers-js, hf-mem, SageMaker deployment helpers.

## When to use / not
- Use: fine-tuning on HF Jobs, publishing datasets/models/Spaces, Gradio demos.
- Not: calling hosted LLM APIs (see claude-api).

## vs alternatives
- skill-k-dense-scientific-skills: classic ML/stats (scikit-learn, pytorch-lightning) locally.

## Notes
Training jobs cost money on HF infrastructure; needs an HF token.
HF Jobs also work as rented GPU for non-ML work: a showcase prompt line "use hf jobs for gpu for rendering" had the
agent offload Blender/three.js renders to Hugging Face Jobs (video #37, creator claim). Alternative: RunPod GPUs.

## Sources
- https://github.com/huggingface/skills
- https://youtu.be/5xOdW1uoqLg (#37 prompt [24:58])
