# Architecture and ownership

## Authoring flow

1. The user supplies a synthetic business case and a local API contract. Optional access to a test application requires explicit scope.
2. The agent identifies requirements and uncertainties, uses versioned BIS documentation, and writes reviewable scenario files, fixtures, plans and a client.
3. A released BIS executable validates and runs the declarative behavior. The client sends synthetic traffic. Management calls control virtual time and read evidence.
4. The reviewer compares delivered observations and ordered attempts against independent expectations. The exported test runs without agent access.

The agent owns the translation into configuration. BIS owns validation, state, matching, clock and ordering. The client owns observations about what was delivered. Only the application or its authorized harness can establish an internal business outcome.

## Repository layout

The project instructions guide contributors maintaining this repository. The planned `skills/bis-scenario-author/SKILL.md` will guide users operating BIS. Add focused references, templates or scripts only when a repeatable task justifies them. Keep new experiments in this repository. Reference historical evidence through [the original studies](../PROJECT_HISTORY.md).

## Report a product gap

First reduce the issue to a synthetic case against an identified release. Record the version, exact commands, inputs, current result, expected contract, smallest workaround and proposed acceptance check. Classify the obstacle before choosing where to address it.

| Observation | Destination |
| --- | --- |
| Missing agent guidance or repeated setup | Skill instructions, example or helper here |
| Documentation ambiguity or missing simulator behavior | Draft a BIS issue for owner review |
| Unclear business policy | Ask the responsible user and mark the affected case blocked |
| Repeated privileged operations or costly orchestration | Evaluate a limited adapter or external execution under the roadmap |

Link any accepted [BIS issue](https://github.com/PokeThatWizard/business-integration-simulator/issues) to the experiment. After the simulator publishes a fix, replay it against the release and update [compatibility](../COMPATIBILITY.md). Avoid coupling builds, synchronizing version numbers or assuming access to the other checkout.
