# Evidence and drift

Part of the [SDLC Loom concept](concept.md).

## Full evidence

Evidence is full when the expected outcome and every variation are covered, and every related business process, product, and module is covered at least once. Not every combination of them needs evidence of its own. What would prove each of them is settled in the [scenario](scenarios.md#completeness).

A scenario is verified when its evidence is full, for software and work done by people alike. If it is in effect for different [audiences](delivery.md#audiences), this is judged for each of them. Evidence for everyone who uses a product also counts for smaller audiences of it that get the same outcome, so what is tested before a pilot does not have to be tested again for the pilot.

This follows the idea of an assurance case, as in [SACM](https://www.omg.org/spec/SACM) and [GSN](https://scsc.uk/gsn): an outcome is a claim, and it is only verified while evidence supports it.

If a new version leaves an outcome as it was, the evidence for it still counts, for the audiences it was collected for. If a module that delivers it changes, the evidence is [renewed](#drift) as usual.

A change proposal must describe how the evidence for every outcome it adds or rewords will be obtained. Without that, the proposal is incomplete and cannot be agreed.

Outcomes that a change keeps from [existing behavior](scenarios.md#two-kinds-of-scenario) may have no proof yet. A small change does not have to add one to each of them. They do not keep the change from being verified, but stay marked as having no evidence.

## Work done by people

Often an outcome also depends on work that people do. Loom does not list the steps of that work, because how it is done belongs in the team's own instructions. It only needs to know that the outcome really happens.

Such an outcome is proven in the same way as any other. Actions that people take in a system can always be tracked, so the proposal names the trace that shows the work was done. If it is done outside any system, the proposal says where its result is recorded, or adds a place to record it.

The traces exist only once people work the new way, so this evidence [comes after the start](delivery.md#evidence-that-comes-after-the-start).

People can slowly stop doing something without any module changing. If an outcome depends on work done by people, the scenario therefore also says how often the traces are checked again.

Loom records that the trace exists, never the [production data](#production-data) in it.

A trace can be missing only for [existing behavior](scenarios.md#two-kinds-of-scenario). It is described as it is, so an outcome may depend on work that leaves no trace. The scenario can still be approved, but the outcome is explicitly marked as having no evidence until a proposal says how it is proven. If the work leaves no trace, that takes a change that adds one.

## Drift

Software can change without anyone proposing a change to a scenario. When the software differs from the version of a scenario that is in effect, the scenario is right by default and the software is wrong, unless two scenarios are in [conflict](#conflicts-between-scenarios). A version that is agreed but not yet in effect does not count as drift. If different versions are in effect for different [audiences](delivery.md#audiences), each audience is compared with its own version.

Evidence belongs to a specific version of a module, or of the whole system if its modules are delivered together. When a module changes, Loom knows which scenarios the change affects. For those, renewing the evidence is mandatory, and they do not count as verified until it is renewed. For the others, the evidence stays valid. If Loom cannot tell whether a scenario is affected, it treats it as affected.

This depends on precise relationships: a scenario is linked to the modules that deliver it, not only to the system.

Evidence for [work done by people](#work-done-by-people) is also renewed regularly, as the scenario says.

Evidence that does not match says what happened instead. If the renewed evidence no longer matches the scenario, the scenario stops being verified. Loom notifies the lead of every team that delivers it and every product owner responsible for it. They either fix the software, which needs no proposal, or propose a new version of the scenario: a change, or a [correction](scenarios.md#correcting-a-description) if the description was wrong from the start. If it is the work done by people that no longer matches, the business ops team corrects it. Until then the scenario is still what should happen, and the mismatch stays visible.

Loom shows the mismatch but does not block anything. Whether to stop a release is up to the company.

## Conflicts between scenarios

Sometimes the software does what one scenario says and because of that breaks another. This is not drift: the software is not wrong, the scenarios contradict each other. Loom looks for [contradictions](proposals.md#contradictions) before a proposal is agreed, but some show only once the software runs. This can happen when an answer of ["not affected"](proposals.md#impact-on-other-scenarios) turns out to be wrong, or in any other way. The evidence that does not match then names the scenario it conflicts with.

Loom shows it as a conflict and notifies the product owners and team leads of both scenarios. They settle it with a proposal that changes one or both, or by [withdrawing](delivery.md#withdrawing) a change that is not yet in effect for everyone. Until newer evidence matches, both scenarios are shown as in conflict. Loom does not pick a side or block anything.

## Production data

Nothing in Loom may expose production data: not scenarios, evidence, decisions, messages, or any other document. When something is learned from production data, Loom records the behavior and where it was observed, never the data itself.
