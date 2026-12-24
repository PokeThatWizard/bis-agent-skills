# BIS Agent Skills project specification

## Purpose

A developer, tester or analyst should be able to describe an integration in business language, supply its OpenAPI document and receive a working BIS simulation and tests. The user should not need to learn the simulator's configuration syntax. With a separately authorized application under test, a harness can also assess the application's observable behavior.

## Product boundary

This repository owns agent guidance, authoring methodology, test artifact standards, future evaluations and the [AI roadmap](docs/roadmap.md). The [simulator repository](https://github.com/PokeThatWizard/business-integration-simulator) owns the executable, configuration semantics, APIs, public reference material, product roadmap and original feasibility studies. The simulator must build, run and release independently of this project.

The first deliverable is a portable scenario authoring skill. Keep the method usable across compatible agents. Provider-specific installations and tooling belong in optional instructions. MCP, Code Mode, an embedded interpreter and changes to BIS are outside the first deliverable.

## Observable outcome

For each case, deliver the following as a reviewable bundle.

| Artifact | Acceptance criterion |
| --- | --- |
| Requirements map | Link every rule to a source. Identify ambiguities, assumptions, missing decisions and constraints BIS cannot express. |
| Scenario and contract | Include validated configuration, original synthetic contract or pinned reference, runtime flags and exact BIS version. |
| Test data and client | Exercise the required flows and at least one failure. Check what the client receives and preserve relevant ordering and timing. |
| Verification plan | Check the intended run's interactions. Handle mismatch, insufficient history, reset and incomplete execution explicitly. |
| Replay guide | Give commands, prerequisites, exit codes, resource ownership and cleanup steps. Reproduce in a clean environment without AI. |
| Evidence report | Record expected versus observed results, limitations, manual intervention and a verdict for every requirement. |

If a missing business decision changes a verdict, request clarification. Continue unrelated work. For example, two identical orders may be separate purchases. Before collapsing retries, establish the identifier, scope, retention and behavior for changed details.

## Working agreement

Use the [engineering strategy](ENGINEERING_STRATEGY.md) for checks and the [roadmap](docs/roadmap.md) for sequencing. Product improvements follow a separate review in BIS. Document what the agent actually accomplished and how a second operator can verify it.
