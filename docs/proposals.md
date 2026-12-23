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

A decision is the recorded result of a proposal: what was chosen, why, and what was rejected. It does not change on its own. Changing a decision takes a new proposal, and the earlier decision is kept as history.

## Agreement

A scenario is agreed when everyone whose approval is needed has approved it:

- the product owner, who approves what should happen; if there are [several](business-processes.md#approval), because of shared products or a shared process, each one must approve;
- the lead of every team that has to change its software or its work to deliver it, whether it is a [dev or a business ops team](business-processes.md#dev-and-business-ops-teams);
- anyone the product owner or team lead asks to approve as well.

The team lead normally asks the team to make this choice together. Which members must also approve is up to the team lead. A product owner can ask others to approve in the same way.

Two kinds of proposal leave scenarios unchanged and need approval only from the leads of the teams affected: a [pure move](delivery.md#replacing-a-system), where only the modules that deliver the scenarios change, and a [contract change](products-and-systems.md#contracts) that affects other teams.

Loom shows who has approved, whose approval is still missing, and who objected and why. It can remind people, but silence never counts as approval.

If the content of a proposal is revised, approvals already given must be confirmed again. Only someone whose approval is needed can object. An objection holds up the proposal until the person who raised it withdraws it. Anyone else can ask questions or give an [opinion](#opinions).

[Joining or leaving a shared scenario](scenarios.md#sharing) does not need approval from the product owners who already share it.

## Changes

An agreed scenario is changed through a proposal. A scenario can have several proposals open at the same time. Loom shows everyone involved in one of them the others, so nobody approves a proposal without knowing about the alternatives.

Each proposal goes through agreement on its own, with its own approvals. When one is agreed, the others for the same scenario stay open but are now compared with the newly agreed version, and approvals already given to them must be confirmed again. Loom also repeats its checks for overlap and impact on them.

If a scenario is in a [partial rollout](delivery.md#partial-rollout), a proposal to change it says what happens to that rollout: it continues until the new version replaces it, or ends when the new version is agreed. If the version a proposal builds on is dropped, approvals already given to the proposal must be confirmed again.

A proposal can cover several scenarios, including scenarios of different products. It is agreed as a whole, once everyone needed has approved. If part of it is ready sooner, its author can split it into separate proposals.

## Impact on other scenarios

When a scenario changes, Loom checks the scenarios that refer to it, and there are two outcomes:

- **Not affected.** The referring scenario still holds as written. Nobody is asked anything.
- **Affected.** The referring scenario has to change too. It becomes part of the proposal, and the people who approve it must approve the proposal.

So nobody is asked about a change only because they are nearby. Either their scenario changes and their approval is needed, or it does not.

Loom works this out mainly by analyzing the code and the relationships between scenarios and modules. If it cannot tell, it treats the scenario as affected until everyone whose approval would be needed for that scenario confirms that it is not. An agent can analyze and suggest the answer, but a person has to confirm it, because the answer makes their approval unnecessary.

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

If the person's agreement is really needed, approval is [delegated](people-and-agents.md#approval) to them, or they are asked to approve as well.

## Revisiting decisions

A decision can say when to revisit it: on a date, or when a condition is met. This is optional.

When that moment comes, Loom notifies the product owners of the scenarios the decision shaped, or the team leads if it was about a pure move or a contract. Loom watches dates and the conditions it can recognize. Other conditions have to be noticed by people.

They either confirm the decision, with a new date or condition if needed, or open a proposal to change it. Until then the decision stays valid.

## Splitting and combining

Scenarios can be split or combined. The old and new scenarios form one batch: they are approved together in one proposal, and replaced together for each [audience](delivery.md#batches). The old scenarios stay in effect until all the new ones can replace them, so expected behavior is never missing or described twice.

## Withdrawing an agreed change

An agreed change can be withdrawn until it is in effect for everyone, including during a pilot. This only goes back to what is already in effect, so it needs no new proposal:

- A change is withdrawn as a whole, as it was agreed. All product owners who had to approve it must agree. Pure moves and contract changes are withdrawn by the team leads who approved them.
- To withdraw only a part, someone makes a new proposal with what should remain, and the people it affects approve it. A [batch](#splitting-and-combining) of split or combined scenarios can only be withdrawn whole.
- Parts that are already in effect for everyone stay as they are.
- The reason is recorded with the decision.
- The team leads and stakeholders are notified, and the [user needs](business-processes.md#user-need) the change was meant to answer are unanswered again.
- A team lead cannot withdraw a change to a scenario alone. If the team can no longer deliver, the lead raises it with the product owner.
- If other agreed changes build on it, approvals given to them must be confirmed again.

Whenever approvals of an agreed change must be confirmed again, it counts as a proposal until they are.

Once a version is in effect for everyone, going back for good is a change like any other and needs a proposal. It can still be [switched off](delivery.md#switching-off) at any time.

## Retiring

A scenario that is no longer wanted is retired through a proposal, with the same approval process. It stays in effect until the behavior is switched off for everyone or removed from the software, and is then kept as history. If the behavior is only switched off, Loom keeps pointing out the leftover code until it is removed, because it could be switched on again.
