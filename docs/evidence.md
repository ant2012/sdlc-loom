# Evidence and drift

Part of the [SDLC Loom concept](concept.md).

## Full evidence

Evidence is full when the expected outcome and every variation are covered in every related business process, product, and module. What would prove each of them is settled in the [scenario](scenarios.md#completeness). A scenario is verified when its evidence is full, for software and manual steps alike. If it is in effect for different [audiences](delivery.md#partial-rollout), this is judged for each of them.

A change proposal must describe how each piece of evidence will be obtained. Without that, the proposal is incomplete and cannot be agreed.

## Manual steps

Manual steps are proven in the same way as anything else. Actions that people take in a system can always be tracked, so the proposal names the trace that shows the step was done. If a step happens outside any system, the proposal says where its result is recorded, or adds a place to record it.

The traces exist only once people work the new way, so this evidence [comes after the start](delivery.md#evidence-that-comes-after-the-start).

People can slowly stop following a step without any module changing. For manual steps, the scenario therefore also says how often the traces are checked again.

Loom records that the trace exists, never the [production data](#production-data) in it.

A trace can be missing only for [existing behavior](starting-coverage.md#two-kinds-of-scenario). It is described as it is, so it may include a manual step that leaves no trace. The scenario can still be approved, but the step is explicitly marked as having no evidence until a change proposal adds a trace.

## Drift

Software can change without anyone proposing a change to a scenario. When the software differs from the version of a scenario that is in effect, the scenario is right by default and the software is wrong, unless two scenarios are in [conflict](#conflicts-between-scenarios). A version that is agreed but not yet in effect does not count as drift. If different versions are in effect for different [audiences](delivery.md#partial-rollout), each audience is compared with its own version.

Evidence belongs to a specific version of a module, or of the whole system if its modules are delivered together. When a module changes, Loom knows which scenarios the change affects. For those, renewing the evidence is mandatory. For the others, the evidence stays valid. If Loom cannot tell whether a scenario is affected, it treats it as affected.

This depends on precise relationships: a scenario is linked to the modules that deliver it, not only to the system.

Evidence for [manual steps](#manual-steps) is also renewed regularly, as the scenario says.

If the renewed evidence no longer matches the scenario, the scenario stops being verified. Loom notifies the lead of every team that delivers it and every product owner responsible for it. They either fix the software, which needs no proposal, or propose a change to the scenario. If a manual step no longer matches, Loom also notifies the business ops lead, who can correct how the work is done. Until then the scenario is still what should happen, and the mismatch stays visible.

Loom shows the mismatch but does not block anything. Whether to stop a release is up to the company.

## Conflicts between scenarios

Sometimes the software does what one scenario says and because of that breaks another. This is not drift: the software is not wrong, the scenarios contradict each other. It can come to light when an answer of ["not affected"](proposals.md#impact-on-other-scenarios) turns out to be wrong, or in any other way.

Loom shows it as a conflict and notifies the product owners and team leads of both scenarios. They settle it with a proposal that changes one or both, or by [withdrawing](proposals.md#withdrawing-an-agreed-change) a change that is not yet in effect for everyone. Until then, both scenarios are shown as in conflict. Loom does not pick a side or block anything.

## Production data

Nothing in Loom may expose production data: not scenarios, evidence, decisions, messages, or any other document. When something is learned from production data, Loom records the behavior and where it was observed, never the data itself.
