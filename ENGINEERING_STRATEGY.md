# Engineering strategy

Prioritize correctness, predictability, simplicity and measured improvements. Apply the [design principles](docs/design-principles.md) to instructions, generated artifacts and any helper scripts.

## Test a generated scenario

1. **Define the observable contract.** Extract numbered requirements from the business case and API specification. Identify state ownership, correlation, deadlines, ordered inputs and expected failures. An independent reviewer sets the expected observations before authoring.
2. **Control the environment.** Use a trusted released executable, synthetic inputs, a disposable workspace and an approved loopback endpoint. Keep credentials and real client material out of prompts and files. Restrict external effects. Stop only processes and resources owned by the run.
3. **Build and inspect.** Use the [versioned BIS interfaces](COMPATIBILITY.md). Check import warnings, configuration validation, actual response bodies and the effective runtime flags. An example in an API document does not establish a workflow.
4. **Exercise behavior.** Use a client separate from the simulator. Check transitions immediately before and at their deadlines, an exception, fresh state and isolation. Record ordered inputs, clock advances, instance identity, revision when available, generation and exclusive starting cursor. A reset can preserve old evidence.
5. **Verify independently.** Check both HTTP status and the verification verdict. Incomplete evidence cannot pass. Compare delivered results with expected observations. Distinguish application state, simulator commits and transport failure.
6. **Replay and challenge.** From a clean directory, run the bundle using only its documented dependencies. In a disposable copy change one expected outcome. Require a nonzero exit at that discrepancy. Restore it and require success. Preserve minimized failures as regressions.

Report passed, failed, blocked, unsupported and untested counts with every requirement included. Record external dependencies and sources of nondeterminism. A generated scenario and a generated test can share the same misunderstanding.

## Evaluate a skill

Use the [study design](docs/roadmap.md#ai-013-cross-domain-comparisons). Freeze the answer key and scoring criteria before the author sees the task. Reuse published cases for regression only. Track user clarifications separately from manual fixes. Report unavailable measurements explicitly. A correct escalation still leaves an unspecified behavior blocked.

For tooling comparisons hold model, permissions, inputs and environment constant. Count model turns, tool calls and BIS requests separately. Record elapsed time, operator effort, setup, failures, retries and maintenance. Agree on a measurable benefit before running a comparison. Reject false passes, unsafe access, silent loss of contract constraints and irreproducible outputs.

## Change and release workflow

- Start from an up-to-date main branch. Review local changes first. Use a short-lived branch and focused commits. Add tests, examples and a changelog entry for changes in behavior.
- Validate links and handover instructions. Run `python tests/check_docs.py` from the repository root with Python 3.11 or later. This checks documentation only. Add behavior checks with the first skill.
- Use a pull request describing the observable outcome, evidence, limitations and compatibility. Verify the reviewed revision before squash merging. Keep a clean main branch.
- Publish a skill version only after authorization, independent replay and a compatibility entry. Include versioned release notes, upgrade instructions and known limits. Keep release checks runnable without an AI service.
- Preserve documentation and decisions alongside the work. Test proposed changes against the same criteria as the previous approach.
