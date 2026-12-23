# Scenarios

Part of the [SDLC Loom concept](concept.md).

A scenario describes one business situation and what should happen in it, written so that every role reads it the same way. It contains:

- the situation: who, and in what circumstances;
- the expected outcome;
- variations, where the outcome changes;
- open questions.

It is not a requirement, a ticket, or a UI flow. It stays true even if the software is rewritten.

A scenario says what should happen. A decision says why it was settled that way. One decision can shape many scenarios, so a proposal to change it shows which ones to revisit.

## Size

Loom does not restrict the size of a scenario. It can suggest splitting or combining scenarios, but the people who write them decide.

## Visibility

All scenarios are visible to everyone in the company, so anyone, or an agent acting for them, can notice an overlap or a dependency.

## No overlap

Scenarios do not overlap: each expected behavior is described in exactly one scenario. Several business processes and products can share a scenario. A change to it needs approval from every [product owner responsible](business-processes.md#approval) for it.

A scenario that depends on behavior described elsewhere refers to that scenario instead of repeating it. This is the only link between scenarios.

Loom checks every proposal for possible overlap with other scenarios that are agreed or in effect, and with scenarios in other open proposals. The people approving the proposal decide whether an overlap is real. If it is not, that is recorded and Loom does not raise it again. If it is, it has to be resolved before the proposal is agreed, by referring to the other scenario, sharing it, or changing it in the same proposal.

Concurrent proposals to change the same scenario are not an overlap. They are alternatives until one is agreed.

## Sharing

A product or business process joins an existing scenario through a proposal:

- Its product owner approves, because it now expects this behavior. The leads of teams that have to change something for it approve as well.
- The product owners who already share the scenario are notified. Their approval is not needed, because their behavior stays the same.
- New evidence is needed only for the one that joins. Evidence for the others stays valid.

The one that joins is treated as an [audience](delivery.md#partial-rollout) of its own. Once the proposal is agreed, the scenario is waiting to be delivered there, and it comes into effect there when it is. Nothing changes for the others.

If a newer version of the scenario is already agreed but not in effect yet, the product owner who joins approves that version too. From then on, they approve changes to the scenario like the others.

Leaving a shared scenario works in the same way. The scenario stays in effect for the one that leaves until its behavior is switched off or removed there. When the last one leaves, the scenario is [retired](proposals.md#retiring).

## Completeness

Whether evidence is enough is settled by the scenario itself, not judged after delivery. For full evidence to be possible, the scenario must:

- be detailed enough to show, for the expected outcome and every variation, what would prove it and [how that evidence is obtained](evidence.md);
- have its relationships to business processes, products, and modules well identified, so it is clear where each piece of evidence comes from.

Loom checks completeness while the scenario is still a proposal, and points out vague outcomes, missing variations, and missing relationships. The people approving the proposal decide whether each one is a real problem. If it is not, that is recorded and Loom does not raise it again.

A scenario with open questions is not complete and cannot be agreed. A question is closed by answering it in the scenario, by recording that it does not matter, or by moving the unclear part into a separate proposal.

If delivery shows that something was missing, the scenario is corrected through a new proposal, with the same approval process however small the correction is. Meanwhile, the agreed version stands and teams can keep delivering what it covers.
