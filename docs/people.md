# People

Part of the [SDLC Loom concept](concept.md).

Who is who, what they are responsible for, and who can approve.

## Teams and responsibility

A team is just a group of people. There are two types of team, [dev and business ops](#dev-and-business-ops-teams). The basic link is between a person and anything in the model: a product, a business process, a scenario, a decision, a system, a module, or a contract. A team can hold the same link.

A team's responsibility is the default for its members. Within the team, each person's responsibility can be adjusted: added, narrowed, or removed. Only these differences need to be recorded.

```mermaid
flowchart LR
    H[Person] -->|member of| T[Team]
    L[Team lead] -->|approves for| T
    T -->|default responsibility| X[Anything in the model]
    H -->|personal adjustment| X
```

When someone joins a team, they get its defaults. When they leave, their defaults and adjustments end. Approvals they have already given still count; approvals still missing and objections still open move to whoever takes over.

If a team lead or product owner leaves, their delegations end too, and nobody can approve in their place until a successor is named. Approvals already given by a delegate still count. If a delegate leaves, approval returns to whoever delegated it.

One person can hold different responsibilities for different things. A role is what someone does for a particular thing, not a job title. Product owner and team lead are simply the people who approve for a given product, business process, or team, whatever the company calls them.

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

The approval rule is the same for both types. The dev lead approves that the team will build a change, and the business ops lead approves that the team will work this way.

A team can deliver a whole process or only some of its scenarios, so different teams can carry out different steps.

Everything else about teams applies to both types: default responsibility, personal adjustments, delegation, and gaps.

## Product owners

- Every business process has at least one product owner. It can have several, however many products it serves.
- Product owners can share responsibility for the whole process or divide its scenarios between them.
- The owner of a product that the process serves is responsible only for the scenarios that apply to that product.

Which of them approve a change is described in [Who approves what](proposals.md#who-approves-what).

## Kinds of links

Each link says what kind it is:

| Kind | Meaning |
| --- | --- |
| Approves | A proposal cannot be agreed without them |
| Delivers | They make what the scenario says happen: dev teams through software, business ops teams through their work |
| Has a stake | They depend on a business process or answer for its result. They are notified and can record user needs, but do not approve because of this link. See [Stakeholder](user-needs.md#stakeholder) |

These are fixed, because Loom's rules depend on them. Companies can add their own kinds, which Loom only displays.

Being asked for an opinion does not create a link. See [Opinions](proposals.md#opinions).

## Approval

Approving is the exception to team defaults: when a team's approval is needed, the team lead gives it, not every member.

Team leads and product owners can delegate approval for a particular thing to someone else. That person's approval then counts as theirs. Whoever delegates stays accountable and can take the delegation back at any time.

Which approvals a proposal needs is described in [Who approves what](proposals.md#who-approves-what).

Loom uses these links to find the people a proposal affects and notifies them, so its author does not have to know whom to ask.

## Gaps

Loom points out every product, business process, system, module, scenario, or anything else in the model that nobody is responsible for, including manual steps that nobody carries out. Having a stake in something does not count as being responsible for it.

- If nobody can approve something, a proposal that touches it cannot be agreed until someone is named.
- Personal adjustments do not reduce what the team is responsible for. If they leave part of it with no one, Loom shows the team lead a gap inside the team. This does not block proposals, because the team lead can still approve.
