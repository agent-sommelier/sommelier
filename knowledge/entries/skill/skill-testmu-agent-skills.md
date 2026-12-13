---
id: skill-testmu-agent-skills
type: skill
title: TestMu AI (LambdaTest) test-framework skills
summary: "Vendor set of ~69 test skills (playwright-skill, cypress-skill, jest-skill...) as 8 Claude Code plugins; also flaky-test fixes, migrations."
keywords: [write tests, test framework, unit test, e2e, qa, lambdatest, testmu, jest, cypress, flaky tests, cypress tests, playwright tests, switch test framework, test migration]
tags:
  activity: [testing]
  object: [codebase, web-ui]
  technique: []
status: watch
alternatives: []
superseded_by: none
source_url: https://github.com/LambdaTest/agent-skills
install: "/plugin marketplace add LambdaTest/agent-skills && /plugin install testmu-web-e2e@testmu-agent-skills"
signals: {stars: 407, last_commit: 2026-12-09, official: yes}
last_verified: 2026-12-13
---
## What
One skill per framework, named `<framework>-skill` (`playwright-skill`, `cypress-skill`, `selenium-skill`,
`jest-skill`, `vitest-skill`, `pytest-skill`, `junit-5-skill`...), plus practice skills (`flaky-test-fixes-skill`,
`cicd-pipeline-skill`) and cloud-migration skills; idioms, fixtures and cloud-grid options.
Claude Code: grouped into 8 plugins by job (`testmu-web-e2e`, `testmu-mobile`, `testmu-unit`, `testmu-bdd`,
`testmu-practices`, `testmu-cloud`, `testmu-agent-testing`, `testmu-migrations`):
`/plugin marketplace add LambdaTest/agent-skills`, then `/plugin install <plugin>@testmu-agent-skills`.
Single skill: `npx skills add LambdaTest/agent-skills --skill playwright-skill`.
Cypress also publishes cypress-io/ai-toolkit (cypress-author).

## When to use / not
- Use: writing or migrating tests in one specific framework (Cypress, Jest, Selenium...) and you want its idioms; moving a suite to the TestMu cloud.
- Not: ad-hoc browser checks, or when you do not want a TestMu AI account: the README setup asks for TestMu username and access key and cloud-grid examples assume them.

## vs alternatives
- skill-anthropic-webapp-testing: ad-hoc verification, not suite authoring.
- skill-superpowers-tdd: process discipline; pair with a framework skill for idioms.

## Notes
`watch`: vendor-made but low adoption; some skills nudge toward the LambdaTest cloud grid.

## Sources
- https://github.com/LambdaTest/agent-skills (README install section, checked 2026-12-11)
- https://github.com/VoltAgent/awesome-agent-skills
