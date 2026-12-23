# Business processes

Part of the [SDLC Loom concept](concept.md).

Some systems are used by customers, others by the company itself. Both are described in the same way: through business processes, the people who have a stake in them, and the scenarios they consist of. For internal systems, the product owner stands between the stakeholders and the dev teams, and Loom supports the product owner in that work.

## Business process

A business process is how a certain kind of work gets done, from start to finish. It can involve several systems, several groups of people, and manual steps.

- A business process can be a child of a [business domain](products-and-systems.md), just like a product. This is optional.
- A business process can use several systems, and a system can support several business processes.
- A business process can serve several products, and it can differ from product to product. What is the same for all products is described once, in scenarios they share. Where a product differs, the difference is a variation of the shared scenario. If little is left in common, the product has its own scenario.
- Loom shows which products a process serves and where it differs between them, so a change made for one product does not silently change the others.
- A business process lists its scenarios in order, so people can read it from start to finish. The order is only for reading. If it matters for behavior, a scenario says so.

### One model for internal and external systems

- Scenarios are always expected by a business process, whether customers or the company's own people take part in it. Products expect scenarios through the processes that serve them.
- A scenario can be part of several business processes.
- The only difference is who takes part: customers in an external process, business ops teams in an internal one. Many processes have both.
- A process that serves no product serves the company itself.

## Approval

- Every business process has at least one product owner, who approves its scenarios.
- A business process can have several product owners, however many products it serves.
- The owner of a product that the process serves also approves, but only the scenarios that apply to that product.

Product owners can share responsibility for the whole process or divide its scenarios between them. A scenario needs approval from every product owner responsible for it.

Loom does not restrict the size of a business process or how many product owners it has. It can suggest splitting a process, but the product owners decide.

## Dev and business ops teams

There are two types of team:

| Type | Does |
| --- | --- |
| Dev | Delivers scenarios by building and changing the systems |
| Business ops | Delivers scenarios by carrying out the business process, using the systems |

Business ops teams have team leads like any other team. The product owner is the intermediary between business ops teams and dev teams.

```mermaid
flowchart LR
    A[Business ops team] -->|user needs| O[Product owner]
    O -->|proposals| D[Dev team]
    A -->|carries out| B[Business process]
    B -->|serves| P[Product]
    B -->|expects| S[Scenario]
    D -->|delivers| M[System module]
    S -->|delivered by| M
```

The rule is the same for both types: the lead of every team that has to change its software or its work must approve. The dev lead approves that the team will build it, and the business ops lead approves that the team will work this way. Other teams that deliver the scenario are only notified.

A team can deliver a whole process or only some of its scenarios, so different teams can carry out different steps.

Everything else about teams applies to both types: default responsibility, personal adjustments, delegation, and gaps.

## Stakeholder

A stakeholder is any person or team that [has a stake](people-and-agents.md#kinds-of-links) in a business process: they depend on it or answer for its result. This is a link to a particular process, not a type of team or a job title. A dev team can have a stake in a process too.

Business ops teams have a stake by default in the processes they carry out. Customers are stakeholders too.

- Stakeholders say what they need and whether a scenario describes it correctly.
- A stakeholder outside the business ops teams approves only if the product owner asks them to.
- When stakeholders need different things, the product owner aligns them.

Customers and stakeholders inside the company go through the same flow, with two differences:

| | Inside the company | Customers |
| --- | --- | --- |
| Use Loom | Yes, they record their own needs and are notified | No, someone in the company does this for them |
| Approve | If the product owner asks them to; business ops leads also when a scenario changes how their team works | Never |

## User need

A user need is an object of its own. It records what a stakeholder asks for and why, in their own words, before there is any proposal.

- A user need is not a scenario. It can be vague, contradict other user needs, or be declined. A scenario says precisely what should happen and has to be agreed.
- A user need is not a ticket. It says what is wanted, not what work is planned.
- One user need can lead to several proposals, and one proposal can answer several user needs.
- A user need needs no approval. The product owner takes it up in a proposal or declines it, and a reason is recorded for declining.
- If several product owners are responsible for what the user need concerns, any of them can take it up, but declining it needs all of them.
- If an existing scenario already answers a user need, the product owner closes it with a reference to that scenario.
- If a proposal is withdrawn, its new version is dropped, or a newer version no longer answers the user need, the need is unanswered again.
- Customers do not use Loom, so someone in the company records their needs for them. Such a need never identifies the customer, because nothing in Loom may expose [production data](evidence.md#production-data).

## Support for the product owner

Loom helps the product owner to:

- see all stakeholders of a process, and which of them a proposal affects;
- keep each user need connected to the scenarios that answer it;
- notice when user needs contradict each other or existing scenarios;
- find similar user needs, so they are handled once and it is clear how many people asked;
- remember user needs that nobody has answered, because silence never declines a need;
- show stakeholders what happened to their user needs: proposed, agreed, in effect, or declined and why.

When a scenario comes into effect, Loom notifies everyone whose need it answers, or whoever recorded the need for a customer. If it is in effect only for some [audiences](delivery.md#partial-rollout), the notification says which. If it did not really solve the need, they record a new one.

Loom only checks and notifies. The product owner, or an agent acting for them, drafts proposals from user needs. Loom does not prioritize user needs: that is up to the product owner, and planning stays in the [work tracker](work-tracking.md).
