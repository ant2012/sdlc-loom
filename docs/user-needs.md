# User needs

Part of the [SDLC Loom concept](concept.md).

Who has a stake in a business process, how they say what they need, and how Loom helps the product owner to deal with it.

## Stakeholder

A stakeholder is any team that [has a stake](people.md#stakes) in a business process: it depends on it or answers for its result. A director has a stake through the team they lead. This is about a particular process, not a type of team or a job title. A dev team can have a stake in a process too.

Business ops teams have a stake by default in the processes they carry out. Customers are stakeholders too.

- Stakeholders say what they need and whether a scenario describes it correctly.
- A stakeholder outside the business ops teams approves only if a product owner or team lead asks them to.
- When stakeholders need different things, the product owner aligns them.

Customers and stakeholders inside the company go through the same flow, with two differences:

| | Inside the company | Customers |
| --- | --- | --- |
| Use Loom | Yes, they record their own needs and are notified | No, someone in the company does this for them |
| Approve | If a product owner or team lead asks them to; business ops leads also when a scenario changes how their team works | Never |

## User need

A user need is an object of its own. It records what a stakeholder asks for and why, in their own words, before there is any proposal.

- A user need is not a scenario. It can be vague, contradict other user needs, or be declined. A scenario says precisely what should happen and has to be agreed.
- A user need is not a ticket. It says what is wanted, not what work is planned.
- One user need can lead to several proposals, and one proposal can answer several user needs.
- A user need needs no approval. The product owner takes it up in a proposal or declines it, and a reason is recorded for declining.
- A user need concerns one or more business processes. Whoever records it names them, and a product owner can correct them.
- If several product owners are responsible for what the user need concerns, any of them can take it up, but declining it needs all of them.
- A proposal says which of its changes answers which user need. If an existing scenario already answers one, the product owner closes it with a reference to that scenario.
- A user need can have several answers, and is met only once all of them are in effect. Until then, Loom shows how far each one is.
- Once every answer is in effect for everyone, the user need is closed for good. Later changes to the scenario do not reopen it. Loom shows their authors which needs the scenario was meant to answer, and whoever still misses something records a new need.
- Until then, an answer no longer counts if its change is withdrawn, or if a newer change replaces it. If no answer is left, the need is unanswered again.
- Customers do not use Loom, so someone in the company records their needs for them. Such a need never identifies the customer, because nothing in Loom may expose [production data](evidence.md#production-data).

## Support for the product owner

Loom helps the product owner to:

- see all stakeholders of a process, and which of them a proposal affects;
- keep each user need connected to the scenarios that answer it;
- notice when user needs contradict each other or existing scenarios;
- find similar user needs, so they are handled once and it is clear how many people asked;
- remember user needs that nobody has answered, because silence never declines a need;
- show stakeholders what happened to their user needs: proposed, agreed, in effect, or declined and why.

When a scenario comes into effect, Loom notifies everyone whose need it answers, or whoever recorded the need for a customer. If the need has other answers that are not in effect yet, the notification says so. If it is in effect only for some [audiences](delivery.md#audiences), the notification says which. If it did not really solve the need, they record a new one.

Loom only checks and notifies. The product owner, or an agent acting for them, drafts proposals from user needs. Loom does not prioritize user needs: that is up to the product owner, and planning stays in the [work tracker](work-tracking.md).
