# Scenarios

Part of the [SDLC Loom concept](concept.md).

A scenario describes one business situation and what should happen in it, written so that every role reads it the same way. It contains:

- a name;
- the situation: who, and in what circumstances;
- the expected outcome;
- variations, where the outcome changes.

This is close to a use case with a basic flow and alternative flows, as in [Use-Case 2.0](https://queue.acm.org/detail.cfm?id=2912151), but a scenario describes outcomes, not steps.

It is not a requirement, a ticket, or a UI flow. It stays true even if the software is rewritten.

A scenario says what should happen. A decision says why it was settled that way. One decision can shape many scenarios, so a proposal to change it shows which ones to revisit.

## Versions

Every agreed change to what a scenario says, or to its name, creates a new version. Joining, leaving, moving to other modules, and retiring do not, because the scenario still says the same.

A new version keeps the outcomes that do not change: the expected outcome, or any variation. They count as the same in both versions, so their [evidence](evidence.md#proven) still counts. An outcome is only the same if the situation, the products it applies to, what would prove it, and whether the scenario [ends there](#sequence) are the same too.

## Two kinds of scenario

A proposed scenario is one of two kinds. Both go through the same process, and [the same kinds of people](proposals.md#who-approves-what) approve them.

| | Existing behavior | Change |
| --- | --- | --- |
| Says | This is how it works today | This is how it should work |
| Once approved | In effect at once | Agreed, then [delivered](delivery.md) and put into effect |

Both need a [proof](evidence.md#proof-and-evidence) for every outcome before they are approved. For existing behavior, the evidence can be collected at any time, because the software is there already.

If existing behavior should be different, it is approved as it is, and then changed through a proposal of the other kind.

Every outcome of existing behavior keeps references to what it was taken from, so the approver can check those sources. A source in the software also says which version of the module was read. Once a newer one is released, Loom shows that the source is outdated, which is only a hint to look again. A source is not [evidence](evidence.md): it shows what someone read, not that it really happens.

### Correcting a description

A description of existing behavior can turn out to be wrong although the software never changed. It is corrected with a new version of the same kind, approved by the same people. Nothing has to be delivered, so the correction takes the place of the wrong version as soon as it is approved, wherever that version is in effect.

A new name alone is agreed in the same way, and takes effect as soon as it is approved. All outcomes stay the same.

If an agreed change builds on the wrong version and is not in effect yet, its approvals must be [confirmed again](proposals.md#changes), because it may repeat the mistake.

Existing behavior is not only described at the start. If it is found later without a scenario, it is proposed in the same way.

### What looks wrong

Existing behavior is described as it is, even if it looks like a mistake. Anyone, or an agent acting for them, can mark an outcome as looking wrong and say why. The same goes for any outcome that is already in effect.

- The mark does not hold up an approval. People approve that the description is right, not that the behavior is good.
- It stays until the outcome is changed, or until a product owner responsible for the scenario says that it is meant to be like this, and why. An agent cannot do that.
- It is not a [user need](user-needs.md#user-need), because nobody has asked for anything yet, and not [drift](evidence.md#drift), because the software does what the scenario says.

## Size

Loom does not restrict the size of a scenario. It can suggest splitting or combining scenarios, but the people who write them decide. A suggestion is not a [finding](proposals.md#findings): it holds nothing up, and nobody has to dismiss it.

## Visibility

All scenarios are visible to everyone in the company, except those in a [draft](proposals.md#drafts), so anyone, or an agent acting for them, can notice an overlap or a dependency.

## Sequence

A scenario starts with its situation and normally leads to the expected outcome. Each variation is a point where it can go another way, and says two things about that:

- **Where it leaves the normal way.** Variations are in order, and several can leave at the same point. One that can happen at any time has no place in the order.
- **Whether the scenario ends there.** If it does, the expected outcome no longer happens. If it does not, the expected outcome still happens, together with that of the variation.

The second is the difference between interrupting and non-interrupting events in [BPMN](https://www.omg.org/spec/BPMN).

From this, Loom shows the scenario as a diagram. It does not describe steps in between, because how the software or the people get there can change while the scenario stays true. If it matters who passes what to whom, an outcome says so.

## What comes next

A scenario can say which scenarios can come next: after its expected outcome, or after one of its variations. From this, Loom shows how a [business process](business-processes.md#business-process) flows and where it branches.

- An outcome can lead to several scenarios. The situation of each one says when it applies, so the link does not repeat it. If that is not clear, the situation has to be more exact.
- What comes next is part of the version, so it is agreed with it. If only this changes, the outcomes and their evidence stay the same.
- It only shows the flow. It is not a dependency, so it is no reason to look for [impact](proposals.md#impact-on-other-scenarios).
- If several processes share a scenario, each shows only what comes next among the scenarios it expects itself.

A scenario that can happen at any time needs no such link.

## No overlap

Scenarios do not overlap: each expected behavior is described in exactly one scenario. Several business processes and products can share a scenario.

A scenario that depends on behavior described elsewhere refers to that scenario instead of repeating it.

Loom checks every proposal for possible overlap with other scenarios that are agreed or in effect, and with scenarios in other open proposals. The people approving the proposal decide whether an overlap is real. If it is not, any of them can [dismiss it](proposals.md#findings). If it is, it has to be resolved before the proposal is agreed, by referring to the other scenario, sharing it, or changing it in the same proposal.

Concurrent proposals to change the same scenario are not an overlap. They are alternatives until one is agreed.

## Sharing

A product or business process joins an existing scenario through a proposal. The product owners who already share it are only [notified](proposals.md#who-approves-what), because their behavior stays the same. New evidence is needed only for the one that joins. Evidence for the others stays valid.

Where a product needs something different, it has a variation of the shared scenario. Changing only that variation does not need approval from the other product owners either.

Delivery is [tracked separately](delivery.md#audiences) for the one that joins. Once the proposal is agreed, the scenario is waiting to be delivered there, and it comes into effect there when it is. If the one that joins already behaves as the scenario says, the scenario is in effect there as soon as the proposal is agreed. Nothing changes for the others.

If a newer version of the scenario is already agreed but not in effect yet, the product owner who joins approves that version too. Which one of the two is delivered there first is up to the company. From then on, they approve changes to the scenario like the others.

Leaving a shared scenario works in the same way. The scenario stays in effect for the one that leaves until its behavior is switched off or removed there. If it never applied there, because the description was wrong, it ends as soon as the proposal is agreed. When the last one leaves, the scenario is [retired](proposals.md#retiring).

## Completeness

What is enough to call a scenario [proven](evidence.md#proven) is settled by the scenario itself, not judged after delivery. For that, it must:

- say for the expected outcome and every variation what has to be seen, and [where that will come from](evidence.md#where-evidence-comes-from);
- have its relationships to business processes, products, and modules well identified, so it is clear where each piece of evidence comes from.

Loom checks completeness while the scenario is still a proposal, and points out vague outcomes, missing variations, and missing relationships.

An outcome is vague unless it:

- has one meaning, so that everyone who reads it understands the same;
- says one thing, so that it cannot be partly true;
- can be proven, so that evidence either matches it or does not.

These are three of the characteristics of a good requirement in [ISO/IEC/IEEE 29148](https://www.iso.org/standard/72089.html): unambiguous, singular, and verifiable.

To find missing variations, Loom asks of each scenario what happens if something:

- is refused or fails;
- is repeated;
- comes too early or too late;
- happens in the wrong order;
- is only partly done;
- is more or less than expected;
- is replaced by something else;
- depends on who does it or on a setting;
- is changed afterwards.

Most of these cases follow the guide words of HAZOP ([IEC 61882](https://webstore.iec.ch/en/publication/24321)), a method for finding what can go wrong.

The people approving the proposal decide whether each thing Loom points out is a real problem. If it is not, any of them can [dismiss it](proposals.md#findings).

What is still unclear is recorded as an [open question](proposals.md#open-questions) of the proposal, which cannot be agreed until the question is settled.

If delivery shows that something was missing in a change, the scenario is changed through a new proposal, with the same approval process however small the correction is. Meanwhile, the agreed version stands and teams can keep delivering what it covers.
