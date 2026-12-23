# Evidence and drift

Part of the [SDLC Loom concept](concept.md).

## Full evidence

Evidence is full when the expected outcome and every variation are covered in every related business process, product, and module. What would prove each of them is settled in the [scenario](scenarios.md#completeness).

A change proposal must describe how each piece of evidence will be obtained. Without that, the proposal is incomplete and cannot be agreed.

## Manual steps

Manual steps are proven in the same way as anything else. Actions that people take in a system can always be tracked, so the proposal names the trace that shows the step was done. If a step happens outside any system, the proposal says where its result is recorded, or adds a place to record it.

Loom records that the trace exists, never the [production data](#production-data) in it.

The only exception is [existing behavior](starting-coverage.md#two-kinds-of-scenario). It is described as it is, so it may include a manual step that leaves no trace. The scenario can still be approved, but the step is explicitly marked as having no evidence until a change proposal adds a trace.

## Drift

Software can change without anyone proposing a change to a scenario. When the software differs from the version of a scenario that is in effect, the scenario is right by default and the software is wrong. A version that is agreed but not yet in effect does not count as drift. If different versions are in effect for different [audiences](delivery.md#partial-rollout), each audience is compared with its own version.

Evidence belongs to a specific version of a module, or of the whole system if its modules are delivered together. When a module changes, Loom knows which scenarios the change affects. For those, renewing the evidence is mandatory. For the others, the evidence stays valid. If Loom cannot tell whether a scenario is affected, it treats it as affected.

This depends on precise relationships: a scenario is linked to the modules that deliver it, not only to the system.

If the renewed evidence no longer matches the scenario, the scenario stops being verified. Loom notifies the lead of every team that delivers it and every product owner responsible for it. They either fix the software, which needs no proposal, or propose a change to the scenario. Until then the scenario stays in effect and the mismatch stays visible.

Loom shows the mismatch but does not block anything. Whether to stop a release is up to the company.

## Production data

Nothing in Loom may expose production data: not scenarios, evidence, decisions, messages, or any other document. When something is learned from production data, Loom records the behavior and where it was observed, never the data itself.
