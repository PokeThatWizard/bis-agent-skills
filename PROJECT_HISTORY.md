# Project history

## Why this repository exists

The early proposal explored whether MCP tools or externally composed calls could help an agent operate BIS. Our first baseline examined a known reporting workflow. The intended user has an earlier problem. They have business requirements and an OpenAPI document and need someone to set up a realistic provider and test it.

The two original studies stay in the [BIS project at the reviewed revision](https://github.com/PokeThatWizard/business-integration-simulator/tree/a27507ccefbb1be6238b02218857a92119a60997). Links below preserve the evidence even as the product evolves.

## AI-01 Direct HTTP baseline

[Study](https://github.com/PokeThatWizard/business-integration-simulator/blob/a27507ccefbb1be6238b02218857a92119a60997/docs/ai-01.md) · [Runner](https://github.com/PokeThatWizard/business-integration-simulator/blob/a27507ccefbb1be6238b02218857a92119a60997/scripts/ai01_baseline.py)

Five cases ran five times each against BIS v1.0.0. All 25 runs passed with 315 total HTTP attempts. They covered reporting, resets and isolation, retry diagnosis, incomplete history and access controls.

Reset preserved previous submissions. An unscoped assertion passed despite no new traffic. Using the new generation and sequence cursor exposed the missing requests. A mismatch can arrive with HTTP 200. Always check the verification verdict. This was a script baseline. No model or adapter advantage was measured.

## AI-01.1 Meadow Print

[Protocol](https://github.com/PokeThatWizard/business-integration-simulator/blob/a27507ccefbb1be6238b02218857a92119a60997/docs/ai-01-1.md) · [Report](https://github.com/PokeThatWizard/business-integration-simulator/blob/a27507ccefbb1be6238b02218857a92119a60997/experiments/ai-01-1/README.md) · [Author output](https://github.com/PokeThatWizard/business-integration-simulator/blob/a27507ccefbb1be6238b02218857a92119a60997/experiments/ai-01-1/output/README.md) · [Independent check](https://github.com/PokeThatWizard/business-integration-simulator/blob/a27507ccefbb1be6238b02218857a92119a60997/experiments/ai-01-1/review.py)

A fresh author received an unfamiliar print-shop brief, an OpenAPI file, the released executable and public guides. The reviewer withheld the scoring key. The agents operated in separate directories with procedural separation. The original OpenAPI import returned job 1 for distinct orders. The authored configuration supplied per-job state, timing and exceptions.

Six of seven requirements passed independent checks. The retry policy lacked an identity rule. The agent requested clarification and kept that case blocked. There were no human edits to the scenario or author tests. The 69-call client replay and 46-call independent check passed. A changed expectation caused the intended failure and restoring it restored success.

This was one Windows trial using synthetic data, with no external application or installed authoring skill. It demonstrated feasibility. It did not measure the added value of a skill, MCP or Code Mode. The case and answer key are public, so treat them as regression evidence only.

## Direction after the studies

Prioritize portable authoring guidance, compare it against direct use across domains, then classify capability gaps. Preserve the successful experiments in BIS. This repository owns the [forward roadmap](docs/roadmap.md) and its [decision record](docs/decisions/0001-repository-boundary.md). Product work can proceed independently.
