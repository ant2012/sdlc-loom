# Proposals

Part of the [SDLC Loom concept](concept.md).

Impact is worked out before anything is agreed, because the people affected have to approve first.

```mermaid
flowchart TD
    A[Proposal made] --> B[Loom finds affected scenarios, products, modules, and people]
    B --> C{People assess it}
    C -->|Objection| D[Owners and leads align]
    D -->|Revised| B
    D -->|Dropped| W[Proposal withdrawn]
    C -->|Everyone needed has approved| E[Proposal agreed]
    E --> F[Decisions recorded with reasons]
    F --> G[Teams deliver]
```

What follows is described in [Delivery and rollout](delivery.md).

The author can withdraw a proposal that is not agreed yet. A withdrawn proposal is kept with the reason it was withdrawn, so the same idea is not discussed again from the start.

## Who approves what

One rule covers everything that is shared: a product owner approves a change if it changes what their product or business process gets. A team lead approves if their team has to change its software or its work. The others are notified.

| Situation | Approve | Notified |
| --- | --- | --- |
| New, changed, split, combined, or retired scenario | Product owners of the process and of every product that gets something different; leads of every team that has to change its software or its work | Other product owners who share it; other teams that deliver it; stakeholders |
| Existing behavior described as a scenario | Product owners responsible for it; leads of the teams that deliver it | Stakeholders |
| Change to one product's variation of a shared scenario | Product owners of the process and of that product; leads of teams that have to change something | Other product owners who share it |
| [Joining or leaving](scenarios.md#sharing) a shared scenario | Product owners of the process and of the one that joins or leaves; leads of teams that have to change something | Other product owners who share it |
| [Pure move](delivery.md#replacing-a-system) | Leads of the old and new modules, and of business ops teams whose work changes | Product owners |
| [Contract change](products-and-systems.md#contracts) that affects other teams | Leads of all affected teams | Product owners |
| Going beyond an approved [rollout](delivery.md#partial-rollout) | The same people as for the change itself | The same people as for the change itself |
| [Withdrawing](delivery.md#withdrawing) an agreed change | All product owners who had to approve it; for pure moves and contract changes, the team leads who approved it | Team leads and stakeholders |
| [Switching off](delivery.md#switching-off), or on again | Nobody | Product owners and team leads |

If several people are responsible for the same thing, all of them must approve. Approval can be [delegated](people-and-agents.md#approval).

## Agreement

A proposal is agreed when everyone whose approval is needed has approved it.

- Loom shows who has approved, whose approval is still missing, and who objected and why. It can remind people, but silence never counts as approval.
- The team lead normally asks the team to make this choice together.
- A product owner or team lead can ask others to approve as well. Whoever asked can take the request back. The approval is then no longer needed, and an objection from that person no longer holds up the proposal.
- Only someone whose approval is needed can object. An objection holds up the proposal until the person who raised it withdraws it. Anyone else can ask questions or give an [opinion](#opinions).
- If the content of a proposal is revised, approvals already given must be confirmed again.

A decision is the recorded result of a proposal: what was chosen, why, and what was rejected. It does not change on its own. Changing a decision takes a new proposal, and the earlier decision is kept as history.

## Changes

An agreed scenario is changed through a proposal. A scenario can have several proposals open at the same time. Loom shows everyone involved in one of them the others, so nobody approves a proposal without knowing about the alternatives.

Each proposal goes through agreement on its own. When one is agreed, the others for the same scenario stay open but are now compared with the newly agreed version, and approvals already given to them must be confirmed again. Loom also repeats its checks for overlap and impact on them.

If a scenario is in a [partial rollout](delivery.md#partial-rollout), a proposal to change it says what happens to that rollout: it continues until the new version replaces it, or ends when the new version is agreed.

A proposal can cover several scenarios, including scenarios of different products. It is agreed as a whole. If part of it is ready sooner, its author can split it into separate proposals.

If the version a proposal or an agreed change builds on is dropped or withdrawn, approvals already given to it must be confirmed again. An agreed change counts as a proposal until they are.

## Impact on other scenarios

When a scenario is added, changed, or retired, Loom checks the scenarios that refer to it and the scenarios delivered by the same modules. There are two outcomes:

- **Not affected.** The other scenario still holds as written. Nobody is asked anything.
- **Affected.** The other scenario has to change too. It becomes part of the proposal, and the people who approve it must approve the proposal.

So nobody is asked about a change only because they are nearby. Either their scenario changes and their approval is needed, or it does not.

Loom works this out mainly by analyzing the code and the relationships between scenarios and modules. If it cannot tell, the link between the scenarios decides what happens:

- **The other scenario refers to the changed one.** Loom treats it as affected until everyone whose approval would be needed for it confirms that it is not. An agent can analyze and suggest the answer, but a person has to confirm it, because the answer makes their approval unnecessary.
- **They only share a module.** Loom shows the possible impact to the product owners of both, but this does not hold up the proposal. Once the module changes, the evidence of the other scenario has to be [renewed](evidence.md#drift), so a real problem still comes to light.

Not being able to tell can be common, especially before there is any code. It happens when:

- the proposed change has no code yet, and its description leaves the effect open;
- the dependency is not in the code, because it is a business expectation, a manual step, or a system Loom cannot analyze;
- the behavior depends on configuration or data rather than on code.

An answer of "not affected" is a statement, not evidence. Loom records who confirmed it and explicitly marks it as having no evidence, so it is never mistaken for something Loom has established itself.

The answer lets the proposal go ahead, but the mark stays until evidence replaces it. Once the change is implemented, the evidence of the scenario in question has to be renewed. If it still matches, the statement is proven and the mark is removed. If it does not, the two scenarios are in [conflict](evidence.md#conflicts-between-scenarios).

## Opinions

Anyone can give an opinion on a proposal, and a product owner or team lead can ask someone for one. Asking is a choice made for one proposal, not a responsibility:

- the opinion is visible to everyone, but does not count as approval;
- a missing opinion does not block the proposal;
- whoever asked stays responsible for the approval and decides what to do with the opinion.

If the person's agreement is really needed, approval is delegated to them, or they are asked to approve as well.

## Revisiting decisions

A decision can say when to revisit it: on a date, or when a condition is met. This is optional.

When that moment comes, Loom notifies the product owners of the scenarios the decision shaped, or the team leads if it was about a pure move or a contract. Loom watches dates and the conditions it can recognize. Other conditions have to be noticed by people.

They either confirm the decision, with a new date or condition if needed, or open a proposal to change it. Until then the decision stays valid.

## Splitting and combining

Scenarios can be split or combined. The old and new scenarios form one batch: they are approved together in one proposal, and replaced together for each [audience](delivery.md#audiences). The old scenarios stay in effect until all the new ones can replace them, so expected behavior is never missing or described twice.

## Retiring

A scenario that is no longer wanted is retired through a proposal. It stays in effect until the behavior is switched off for everyone or removed from the software, and is then kept as history. If the behavior is only switched off, Loom keeps pointing out the leftover code until it is removed, because it could be switched on again.
