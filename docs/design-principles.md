# Design principles

**Every AI-generated simulation must be understandable, executable, version-controlled and reproducible without the agent that created it.**

1. Keep the dependency one-way. Authoring guidance consumes released BIS interfaces. A normal BIS installation and its CI remain usable without the skill.
2. Keep behavior authoritative in BIS. Link to versioned documentation and test the public interface. Maintain an independent changelog and compatibility record here.
3. Use business requirements for behavior and the contract for interface constraints. Treat examples as illustrations. Escalate unresolved conflicts and avoid inventing rules.
4. Keep decisions explicit. Generate declarative scenarios. BIS owns state and deterministic execution. A separate client checks delivered responses.
5. Base verdicts on independent expectations. Preserve evidence of failed, blocked, unsupported and untested requirements. Keep those requirements in coverage totals.
6. Prefer portable instructions and ordinary scripts. Introduce AI infrastructure only when an equivalent comparison demonstrates measurable benefit over documentation, skills or direct automation.
7. Minimize permissions and data exposure. Use approved disposable resources, bound effects and keep secrets and private material outside the work.

See [the ownership decision](decisions/0001-repository-boundary.md) and [acceptance methodology](../ENGINEERING_STRATEGY.md).
