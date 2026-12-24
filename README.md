# BIS Agent Skills

Help a tester turn a business case and an OpenAPI document into a repeatable [Business Integration Simulator (BIS)](https://github.com/PokeThatWizard/business-integration-simulator) test. The deliverable is a scenario, synthetic inputs, client checks and a coverage report that a team can keep in version control and rerun without AI.

**Project status.** This repository holds the authoring roadmap and the decisions behind it. The first proposed skill, `bis-scenario-author`, is at the planning stage. No skill is available to install yet.

## Start here

- [Project specification](PROJECT_SPEC.md) defines the user, scope and expected outputs.
- [Roadmap](docs/roadmap.md) owns milestone status and priorities.
- [Project history](PROJECT_HISTORY.md) explains what the first two studies established.
- [Compatibility](COMPATIBILITY.md) points to the exact BIS release and public contracts.
- [Engineering strategy](ENGINEERING_STRATEGY.md) defines how to evaluate a generated test.
- [Architecture](docs/architecture.md) and [design principles](docs/design-principles.md) describe the boundary with the simulator.

## Working in a new Codex project

Open this repository as its own project. Start a fresh conversation in its root. The [project instructions](AGENTS.md) identify the reading order. To verify the handover, ask the new session to do the following.

> Read the project instructions and linked documents. Summarize the user goal, what the experiments established and what remains unknown. Propose the smallest AI-01.2 implementation and acceptance tests. Stop for discussion before editing files.

A successful handover should explain why a valid OpenAPI import can still fail a business requirement, why the retry rule remains open, and how to verify generated tests without the original agent. No prior conversation or simulator source checkout is required.

## Contributing

Use synthetic material and the [verification workflow](ENGINEERING_STRATEGY.md#change-and-release-workflow). Simulator behavior and its product roadmap belong to [BIS](https://github.com/PokeThatWizard/business-integration-simulator). The two projects release independently.

[Change history](CHANGELOG.md) · [MIT license](LICENSE)
