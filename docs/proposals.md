# Proposals

Part of the [SDLC Loom concept](concept.md).

Impact is worked out before anything is agreed, because the people affected have to approve first.

```mermaid
flowchart TD
    R[Draft] -->|Published| A[Proposal open]
    A --> B[Loom finds affected scenarios, products, modules, and people]
    B --> C{People assess it}
    C -->|Objection| D[Owners and leads align]
    D -->|Revised| B
    D -->|Dropped| W[Proposal withdrawn]
    C -->|Everyone needed has approved| E[Proposal agreed]
    E --> F[Proposal kept as the decision]
    F --> G[Teams deliver]
```

What follows is described in [Delivery and rollout](delivery.md).

## What a proposal says

- **What changes.** One or more changes to scenarios or contracts, or an agreed proposal that it [withdraws](delivery.md#withdrawing).
- **How it is proven.** Every outcome says what has to be seen, and [where that will come from](evidence.md#where-evidence-comes-from).
- **What it builds on.** The behavior today that it changes or relies on, as described [below](#what-a-proposal-builds-on).
- **Why.** The people who approve need to know the reason, so a proposal cannot be published without it.
- **What was rejected.** The alternatives that were considered, if any.
- **Which drawbacks are accepted.** The known downsides of the change, if any, so the people who approve accept them knowingly.
- **Which modules deliver it.** For a new or changed scenario, for joining one, and for a move to other modules. For retiring one, the modules that delivered it until then. Loom uses this to work out the [impact](#impact-on-other-scenarios).

## What a proposal builds on

A proposal never assumes how things work today. Its author looks first, also at systems that stay as they are.

- **The first change builds on proven behavior.** Every outcome in effect that it changes or relies on has to be [proven](evidence.md#proven). If nobody has seen one yet, someone looks at the running software before the proposal is agreed.
- **What nobody could look at is an [open question](#open-questions).** The people who approve decide what to do about it.
- **Something entirely new builds on nothing,** so there is nothing to look at.
- **In a chain of changes, a later one can build on the one before,** although that is not in effect yet. If the earlier one turns out different, the approvals of the later ones have to be [confirmed again](#changes).

The people who approve see for each of these outcomes where its evidence came from. If it came from a testing environment, they see the reason too.

## Drafts

A proposal starts as a draft. Only its author, and an agent acting for them, can see it. Loom already runs its checks on a draft, but shows the results only to the author. A draft can be deleted, and nothing is kept of it.

When the author publishes it, the proposal is open:

- everyone can see it, including the scenarios in it;
- Loom works out what it affects and who has to approve it, and notifies them;
- other proposals are checked against it.

An open proposal cannot become a draft again. It can be revised, or withdrawn.

The author can withdraw a proposal that is not agreed yet, without anyone's approval. A withdrawn proposal is kept with the reason it was withdrawn, so the same idea is not discussed again from the start.

## Who approves what

One rule covers everything that is shared: a product owner approves a change if it changes what their product or business process gets. A team lead approves if their team has to change its software or its work. The others are notified.

| Situation | Approve | Notified |
| --- | --- | --- |
| New, changed, split, combined, or retired scenario | Product owners of the process and of every product that gets something different; leads of every team that has to change its software or its work | Other product owners who share it; other teams that deliver it; stakeholders |
| Existing behavior described as a scenario, or such a description corrected | Product owners responsible for it; leads of the teams that deliver it | Stakeholders |
| Change to one product's variation of a shared scenario | Product owners of the process and of that product; leads of teams that have to change something | Other product owners who share it |
| [Joining or leaving](scenarios.md#sharing) a shared scenario | Product owners of the process and of the one that joins or leaves; leads of teams that have to change something | Other product owners who share it |
| [Pure move](delivery.md#replacing-a-system) | Leads of the old and new modules, and of business ops teams whose work changes | Product owners |
| [Contract change](systems.md#contracts) that affects other teams | Leads of all affected teams | Product owners |
| [Withdrawing](delivery.md#withdrawing) an agreed change | All product owners who had to approve it; for pure moves and contract changes, the team leads who approved it | Team leads and stakeholders |
| [Switching off](delivery.md#switching-off), or on again | Nobody | Product owners and team leads |

If several people are responsible for the same thing, all of them must approve. Approval can be [delegated](people.md#approval).

## Findings

Loom checks every proposal for [overlap](scenarios.md#no-overlap), [contradictions](#contradictions), and [completeness](scenarios.md#completeness). What it finds is recorded with the proposal, so that people can discuss it. People, and agents acting for them, add [open questions](#open-questions). A finding is open until one of two things happens:

- **Resolved.** The proposal is changed, and the problem is gone or the question is answered in it.
- **Dismissed.** Someone whose approval is needed decides that it is not a problem or does not matter, and says why. Loom does not raise it again, unless the proposal is revised and the scenario it is about changes.

A proposal with an open finding cannot be agreed. Since people can dismiss any finding, the decision is always theirs.

### Open questions

An open question is something that has to be answered before the proposal is agreed. It is about one of its scenarios, or about the proposal as a whole. If the unclear part is moved into a separate proposal, the question is dismissed with that as the reason.

A question that does not have to hold up the proposal is asked in a [message](agents-and-messages.md#messages).

### Contradictions

Two scenarios contradict each other if they ask for opposite things in the same situation. Loom compares a proposed scenario with those that are agreed or in effect, and with those in other open proposals. A real contradiction is resolved in one of three ways:

- the proposed scenario is changed;
- the other scenario is changed in the same proposal;
- the other scenario is retired in the same proposal.

If the other scenario becomes part of the proposal, the people responsible for it have to approve too. So nobody can change or retire a scenario of someone else on their own.

Some contradictions cannot be seen in the text, and show only in the running software. They are [conflicts](evidence.md#conflicts-between-scenarios).

## Agreement

A proposal is agreed when everyone whose approval is needed has approved it and no [finding](#findings) is open.

- Loom shows who has approved, whose approval is still missing, and who objected and why. It can remind people, but silence never counts as approval.
- The team lead normally asks the team to make this choice together.
- A product owner or team lead can ask others to approve as well. Whoever asked can take the request back. The approval is then no longer needed, and an objection from that person no longer holds up the proposal.
- Only someone whose approval is needed can object. An objection holds up the proposal until the person who raised it withdraws it. Anyone else can ask questions or give an [opinion](#opinions).
- If the content of a proposal is revised, approvals already given must be confirmed again, and so must every answer that something is [not affected](#impact-on-other-scenarios).

A decision is an agreed proposal. It says what was chosen, why, what was rejected, and which drawbacks were accepted, exactly as it was approved, much like a decision record in [MADR](https://adr.github.io/madr/). A proposal is agreed as a whole, so it is one decision. If parts of a proposal need separate reasons, Loom can suggest splitting it, but the author decides. A decision does not change on its own. Changing it takes a new proposal, and the earlier decision is kept as history. It still stands for everything the new proposal does not change. Loom knows which earlier decisions a proposal changes from the versions it builds on.

## Changes

An agreed scenario is changed through a proposal. A scenario can have several proposals open at the same time. Loom shows everyone involved in one of them the others, so nobody approves a proposal without knowing about the alternatives.

Each proposal goes through agreement on its own. When one is agreed, the others for the same scenario stay open but are now compared with the newly agreed version, and approvals already given to them must be confirmed again. Loom also repeats its checks for overlap and impact on them.

A proposal does not say how a change is rolled out. If the scenario is in a [partial rollout](delivery.md#partial-rollout), each audience keeps the version it has until the new one replaces it.

A proposal can cover several scenarios, including scenarios of different products. It is agreed as a whole.

If people agree about one part sooner, the author can split the proposal. Nobody loses their say by that:

- An objection holds for every part that this person has to approve, until they take it back there.
- Someone who was asked to approve as well is asked for every part.

If the version a proposal or an agreed change builds on is dropped, withdrawn, or [corrected](scenarios.md#correcting-a-description), approvals already given to it must be confirmed again. The same goes if it is a change, and is seen to [differ](evidence.md#drift) once it is in effect. An agreed change counts as a proposal until they are.

## Impact on other scenarios

When a scenario is added, changed, or retired, Loom checks the scenarios that refer to it and the scenarios delivered by the same modules. These links do not show everything, so it also reads the change itself and looks for other scenarios it could affect.

An affected scenario can be in any business process, product, or module. The list can never be sure to be complete, and Loom says so to the people who approve.

There are two outcomes for each scenario:

- **Not affected.** The other scenario still holds as written. Nobody is asked anything.
- **Affected.** The other scenario has to change too, because something it says is no longer true, or because its situation gets a new case that it does not describe. It becomes part of the proposal, and the people who approve it must approve the proposal.

Loom gives a reason for every answer, so that people can judge it before they confirm it.

Nobody is asked about a change only because they are nearby. Either their scenario changes and their approval is needed, or it does not.

Loom works this out mainly by analyzing the code and the relationships between scenarios and modules. If it cannot tell, the link between the scenarios decides what happens:

- **The other scenario refers to the changed one.** Loom treats it as affected until everyone whose approval would be needed for it confirms that it is not. An agent can analyze and suggest the answer, but a person has to confirm it, because the answer makes their approval unnecessary.
- **It does not refer to it.** They share a module, or Loom found it by reading the change. Loom shows the possible impact to the product owners of both, but this does not hold up the proposal. If there is a real problem, it comes to light once the other scenario is [seen to differ](evidence.md#drift).

Not being able to tell can be common, especially before there is any code. It happens when:

- the proposed change has no code yet, and its description leaves the effect open;
- the dependency is not in the code, because it is a business expectation, work done by people, or a system Loom cannot analyze;
- the behavior depends on configuration or data rather than on code.

An answer of "not affected" is a statement, not evidence. Loom records who confirmed it and explicitly marks it as having no evidence, so it is never mistaken for something Loom has established itself.

The answer lets the proposal go ahead, but the mark stays until evidence replaces it: until the other scenario is seen as described after the change is in effect. If it is seen to differ because of the change, the two scenarios are in [conflict](evidence.md#conflicts-between-scenarios).

A proposal that only [corrects a description](scenarios.md#correcting-a-description) leaves no mark, because the software stays the same.

## Opinions

Anyone can give an opinion on a proposal, and a product owner or team lead can ask someone for one. Asking is a choice made for one proposal, not a responsibility:

- the opinion is visible to everyone, but does not count as approval;
- a missing opinion does not block the proposal;
- whoever asked stays responsible for the approval and decides what to do with the opinion.

If the person's agreement is really needed, approval is delegated to them, or they are asked to approve as well.

## Splitting and combining

Scenarios can be split or combined. The old and new scenarios form one batch: they are approved together in one proposal, and replaced together for each [audience](delivery.md#audiences). The old scenarios stay in effect until all the new ones can replace them, so expected behavior is never missing or described twice.

## Retiring

A scenario that is no longer wanted is retired through a proposal. It stays in effect until the behavior is switched off for everyone or removed from the software, and is then kept as history. If the behavior is only switched off, Loom keeps pointing out the leftover code, because it could be switched on again. It stops once every module that delivered the scenario has a released version without that code.
