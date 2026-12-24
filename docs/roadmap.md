# BIS Agent Skills roadmap

This is the authoritative roadmap for user-facing BIS agent skills and optional AI integration experiments. The [BIS product roadmap](https://github.com/PokeThatWizard/business-integration-simulator/blob/main/docs/roadmap.md) has its own schedule, scope and release decisions. AI stage IDs are stable references. They do not prescribe release versions or a strict execution order.

**Next milestone for review is AI-01.2.** Start by proposing the smallest scenario authoring skill. The [two completed studies](../PROJECT_HISTORY.md) supplied the baseline. No skill or MCP adapter has shipped.

| Stage | Status | Outcome or decision |
| --- | --- | --- |
| [AI-01 · Architecture and feasibility](../PROJECT_HISTORY.md#ai-01-direct-http-baseline) | Complete | Direct HTTP baseline for known scenarios and diagnosis. |
| [AI-01.1 · Autonomous authoring](../PROJECT_HISTORY.md#ai-011-meadow-print) | First trial complete | One fresh agent delivered a reusable simulation. Six checks passed, one business decision remained open. |
| [AI-01.2 · Scenario authoring skill](#ai-012-scenario-authoring-skill) | Next | Establish a portable method and repeatable output contract. |
| [AI-01.3 · Cross-domain experiments](#ai-013-cross-domain-comparisons) | Proposed | Compare matched cases with and without the skill. |
| [AI-01.4 · Capability gap assessment](#ai-014-capability-gap-assessment) | Proposed | Route measured gaps to guidance, documentation, product review or tooling. |
| AI-02 · MCP foundation | Conditional | Compare the smallest useful typed tool set against direct automation with the same permissions. |
| AI-03 · Automated scenario lifecycle | Proposed | Generate, validate, save, launch pinned revisions and clean up owned resources. Test conflicts and uncertain writes. |
| AI-04 · Automated integration testing | Proposed | Exercise an authorized application with an independent harness and distinguish its observations from BIS history. |
| AI-05 · External Code Mode | Conditional | Compare equivalent workloads using ordinary calls and bounded external composition. Count turns, tokens, overhead and cancellation failures. |
| AI-06 · Investigation and reporting | Proposed | Identify the first divergence, explain missing evidence and export a minimal regression linked to the requirement. |
| AI-07 · Advanced execution environments | Deferred | Consider an embedded runtime only for a proven gap that external execution cannot meet. |

AI-03, AI-04 and AI-06 can use public BIS interfaces directly. They may precede or bypass AI-02 and AI-05. Keep simulator releases independent of all AI stages.

## AI-01.2 Scenario authoring skill

Start with `skills/bis-scenario-author/SKILL.md`. This is a proposed location. Keep reusable templates and helper scripts optional. A user should be able to supply a business case and OpenAPI document and receive the [specified bundle](../PROJECT_SPEC.md#observable-outcome) without learning BIS syntax.

- Map requirements, distinguish contract examples from business behavior and request clarification where a missing decision affects correctness.
- Inspect the installed version and [supported contracts](../COMPATIBILITY.md), validate inputs, author a declarative scenario and report unsupported behavior.
- Supply synthetic data, a separate client, scoped verification plans, coverage and exact replay instructions. Exercise a failure path and isolation in disposable instances.
- Demonstrate a clean run without the agent, a deliberately wrong expectation and a restored pass. Keep known cases for regression. Reserve fresh cases for AI-01.3.

At the first design review, choose the minimal file set, test case, artifact format and acceptance checks. Use the existing CLI and HTTP interfaces. Do not require MCP, a provider account or simulator source.

## AI-01.3 Cross-domain comparisons

Use the [evaluation rules](../ENGINEERING_STRATEGY.md#evaluate-a-skill). Compare fresh sessions with and without the skill using equivalent materials and a withheld scoring key. Rotate trial order. Include canceled orders, duplicate payments and refunds, correlated logistics events, regulated reporting, token renewal and a multi-service case as candidate workloads. Start small and add cases where findings warrant them.

Keep all requirements in the denominator. Measure coverage, false passes, replay success, human clarifications and manual edits separately. Record time, tokens when available and maintenance costs. Preserve the smallest failures. Compare like-for-like permissions and avoid publishing the answers before the trial.

## AI-01.4 Capability gap assessment

Classify every observed problem using the [routing guide](architecture.md#report-a-product-gap). Prioritize fixes by severity, frequency and reproducibility. Keep unresolved business questions visible. Draft product improvements with synthetic reproductions for separate review. Select the next useful capability on evidence. Direct automation remains a valid choice.

## Candidate MCP tools

The [original five-tool study](https://github.com/PokeThatWizard/business-integration-simulator/blob/a27507ccefbb1be6238b02218857a92119a60997/docs/ai-01.md#five-proposed-tools) assumed an existing scenario. The following candidates cover setup through cleanup. Use AI-01.1 observations to select a small initial set. Tool names are illustrative and carry no compatibility commitment.

| Purpose | Proposed tools | Existing BIS capability or constraint |
| --- | --- | --- |
| Discover configuration options | `get_capabilities`, `list_templates` | Derive supported features from the installed version and enabled options. The [designer](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/designer.md#designer-api) exposes named templates. |
| Prepare a contract and check behavior definitions | `import_openapi`, `validate_scenario` | The [importer](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/openapi.md) creates a schema 2 starting point. The agent must supply workflow rules. Validate the complete edited document. |
| Manage definitions | `save_scenario`, `get_scenario`, `list_scenarios` | The [catalog](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/workspace.md#catalog-api) uses revisions. Save and launch can fail independently. |
| Control runs | `create_instance`, `advance_time`, `trigger_event` | Launch an approved definition. Restrict changes to owned instances, virtual time and explicitly permitted events. |
| Inspect evidence | `get_summary`, `get_history` | Return bounded, redacted observations. Keep raw record snapshots private. |
| Verify attempts | `verify_interactions` | Apply an independently reviewed plan to the current run's evidence window. |
| Clean up | `reset_instance`, `delete_instance` | Limit destructive actions to authorized, run-owned resources. Record the new cursor after reset. |

## Engineering and quality assurance

Use the [HTTP baseline](https://github.com/PokeThatWizard/business-integration-simulator/blob/a27507ccefbb1be6238b02218857a92119a60997/docs/ai-01.md#direct-http-baseline) for repeatable checks. Retain interactive diagnosis as a secondary use case for AI-06. Record the earliest divergence, isolate the smallest triggering sequence and replay it without the agent. Preserve confirmed defects in the regression suite. Release checks must remain runnable without AI.

## Proposed boundary

The agent interprets the business case and authors declarative files. The proposed adapter would call public designer, catalog and [management APIs](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/management-api.md). A separate harness would send simulation traffic, including GET requests that can consume a rule attempt. BIS retains ownership of validation, instance state, ordering and simulation decisions. Keep the simulator independently deployable without an AI service, Cloudflare account or scripting engine.

Use [shared mode](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/shared.md#account-policy) to test per-user authorization, quotas and audit. A tester can launch approved scenarios. Designer and catalog writes require developer or administrator privileges. Prefer a disposable authoring workspace or file export when those rights are unavailable. Never elevate the agent automatically. The default local server has no authentication.

Code Mode would coordinate external API calls. The product proposals for [expressions](https://github.com/PokeThatWizard/business-integration-simulator/blob/a27507ccefbb1be6238b02218857a92119a60997/docs/roadmap.md#v12-expressions-and-bounded-scripting) and [plugins](https://github.com/PokeThatWizard/business-integration-simulator/blob/a27507ccefbb1be6238b02218857a92119a60997/docs/roadmap.md#v13-custom-extensions-and-plugins) concern behavior inside a simulation. They have separate deterministic execution, permission and performance requirements.

Evaluate the AI client's execution environment first. Boa, QuickJS, Deno Core, Wasmtime and Rhai are possible subjects for a later feasibility review only. An interpreter alone cannot enforce the required isolation.

## Reference experiment

Use a new case following [the unseen authoring protocol](https://github.com/PokeThatWizard/business-integration-simulator/blob/a27507ccefbb1be6238b02218857a92119a60997/docs/ai-01-1.md). Keep the following known scenarios for regression and later orchestration comparisons. They must stay outside the authoring challenge's answer set.

1. Use the same synthetic [reporting workflow](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/examples/reporting-workflow.yaml) and [receipt retry scenario](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/examples/resilience.yaml) for direct HTTP automation, ordinary MCP calls and external Code Mode. Give each run fresh instances, equivalent permissions and identical ordered inputs. A separate test harness sends the simulated traffic.
2. Compare the accepted and rejected receipts at the [documented virtual times](https://github.com/PokeThatWizard/business-integration-simulator/blob/a27507ccefbb1be6238b02218857a92119a60997/docs/roadmap.md#one-workflow-across-releases). For retries, use the [five expected HTTP attempts](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/examples/verify.json). Include a missing poll, an extra poll and incomplete history. Check the [verification result](https://github.com/PokeThatWizard/business-integration-simulator/blob/v1.0.0/docs/verification.md#plan-and-result), including the `passed` field. Only the test harness can establish the integrator's internal business outcome.
3. Record task success, model round trips, token usage where applicable, BIS request count, elapsed time, runtime overhead and maintenance cost. Separate model calls from API calls. Keep the model and tool permissions fixed across the agent comparisons.
4. Require the same correct outcomes and isolation across all approaches. Agree on a measurable improvement threshold before testing. Stop if the extra layer offers insufficient benefit.

## Correctness and security checks

- **Run identity.** Record the instance ID, scenario revision when available, generation and starting interaction sequence. Reset preserves history. Verify from the new cursor with `after_sequence` and check the expected generation. A fresh run with no traffic must never pass on earlier evidence.
- **Concurrent changes.** Test reset or deletion between calls and while a request is in flight. A generation ticket protects an individual request. A later call can enter a new generation. Stop on a detected change and treat any need for atomic cross-call protection as a separate API design question.
- **Permissions.** Keep credentials outside model inputs and generated code. Bind operations to the initiating user's permissions and approved instances. Test denied actions, revoked access, quota exhaustion and destructive operations. Correlate results through redacted audit records.
- **Untrusted data.** Treat scenario definitions, stored records and simulated responses as data. Return bounded, structured results. Check that instructions embedded in a receipt cannot expand permissions or redirect tool calls.
- **Partial execution.** Inject failure or cancellation after several successful calls. Report completed, failed and uncertain operations. Reconcile uncertain outcomes before retrying. Committed operations survive script failure.
- **Execution limits.** Bound calls, elapsed time, memory and output. Restrict host capabilities and external access. Check that cancellation stops new work and preserves the evidence needed to reproduce a failure.

## Decision before implementation

Review any proposed MCP or Code Mode experiment with the owner, including its scope, trust model, benchmarks and acceptance criteria. Obtain separate authorization before implementation. Apply the [engineering strategy](../ENGINEERING_STRATEGY.md). Submit any change to BIS behavior or public APIs for independent product review.
