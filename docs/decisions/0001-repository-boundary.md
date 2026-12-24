# Decision 0001 · Separate user-facing skills from BIS development

**Accepted.** This repository owns the AI roadmap and future user-facing skills. The simulator retains its product roadmap, Rust Engineer instructions, supported contracts and historical studies.

The two projects have different users and release schedules. A new authoring method can improve results without a simulator release. Running against a released executable also exposes gaps that an author with source access might work around.

The cost is potential drift. Pin public references in [COMPATIBILITY.md](../../COMPATIBILITY.md), replay on supported releases and submit product gaps with [a minimal reproduction](../architecture.md#report-a-product-gap). Keep one active AI roadmap here. Cross-link the repositories without copying the simulator's reference manual.

Start with scenario authoring. Keep MCP and Code Mode conditional. Revisit this decision if public interfaces cannot support the intended workflow and a separate product review identifies a specific missing capability.
