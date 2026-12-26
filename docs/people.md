# People

Part of the [SDLC Loom concept](concept.md).

Who is who, what they are responsible for, and who can approve.

## Teams and responsibility

A team is a group of people. Teams that deliver something are of one of two types, [dev or business ops](#dev-and-business-ops-teams).

Teams form a [tree](#company-structure) that describes the company, and everyone in Loom belongs to at least one of them.

Responsibility always belongs to a team, never to a single person. A team [owns or delivers](#kinds-of-responsibility) products, business processes, and system modules. What a person does for them follows from their role in the team:

| Role | How many in a team | Approves for |
| --- | --- | --- |
| Product owner | Any number | What the team owns |
| Team lead | At most one | What the team delivers |
| Any other role | Any number | Nothing |

The company defines the roles and what they are called, and says for each one whether it approves for what a team owns, for what it delivers, or for nothing. Loom's rules depend only on that, not on the name. In these documents, product owner and team lead stand for the roles that approve.

```mermaid
flowchart LR
    H[Person] -->|has a role in| T[Team]
    T -->|owns| X[Product or process]
    T -->|delivers| Y[Process or module]
    O[Product owner] -->|approves for| X
    L[Team lead] -->|approves for| Y
```

One person can have several roles in a team, and different roles in different teams. A role is what someone does in that team, which can differ from their job title. Who does what inside a team is up to the team, and Loom does not record it.

When someone joins a team, its responsibility becomes theirs too. When they leave, it ends for them, but stays with the team. Approvals they have already given still count; approvals still missing and objections still open move to whoever takes over.

If a team lead or product owner leaves or gives up the role, their delegations end too. A delegation also ends when the team gives up the responsibility it covers. If nobody else in the team has that role, nobody can approve in their place until a successor is named. Approvals already given by a delegate still count. If a delegate leaves, approval returns to whoever delegated it.

## Company structure

A team can be part of another team, up to the company as a whole. A director leads a team of their own, and the teams that report to them are below it.

The tree gives nobody extra power:

- A team does not own or deliver what the teams below it do.
- The lead of a team does not approve for the teams below it. If their approval is wanted, they are asked for it, or their team owns what changes.
- A stake of a team concerns its own members, not the teams below it.
- Gaps do pass upwards. Loom shows a gap in a team to the lead of the nearest team above it that has one, because they can name someone.

Only teams that own, deliver, or have a stake in something need to be in Loom, and the teams that connect them.

## Dev and business ops teams

Every team that delivers something is of one of two types:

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

Several teams can deliver one process together. If they carry out different parts of it, each part can be a [subprocess](business-processes.md#subprocesses) with its own team, so that only the lead of that team approves changes to it.

Everything else about teams applies to both types: roles, responsibility, delegation, and gaps.

## Product owners

- Every business process has at least one product owner. They are the product owners of the teams that own it. There can be several, however many products it serves.
- If a team has several product owners, all of them approve for what it owns.
- Several teams can own a process together, but they do not divide its scenarios between them. If they decide on different parts, each part can be a [subprocess](business-processes.md#subprocesses) with its own owner.
- A product owner is always in a team. Someone who works with several teams can be the product owner in each of them.
- The owner of a product that the process serves is responsible only for the scenarios that apply to that product.

Which of them approve a change is described in [Who approves what](proposals.md#who-approves-what).

## Kinds of responsibility

| Kind | Of what | Meaning |
| --- | --- | --- |
| Owns | Product, business process | The team decides what should happen in it. A proposal that changes that cannot be agreed without its product owners |
| Delivers | Business process, module | The team makes what the scenario says happen: dev teams through software, business ops teams through their work |

One team can own a business process while others deliver it. Both pass down to its [subprocesses](business-processes.md#subprocesses) until those have teams of their own.

Responsibility for a scenario is not recorded, because it follows from the rest. It is owned by the teams that own the processes that expect it and the products it applies to. It is delivered by the teams that deliver those processes and the modules behind it.

Whoever delivers a module is also responsible for its [contracts](systems.md#contracts). Nobody is responsible for a system as such: the teams that deliver its modules are, and every system has at least one module. Decisions need no team of their own, because they are agreed proposals.

## Stakes

A team has a stake in a business process if it depends on it or answers for its result. Its members are notified and can record user needs, but do not approve because of it. See [Stakeholder](user-needs.md#stakeholder).

Being asked for an opinion creates neither a responsibility nor a stake. See [Opinions](proposals.md#opinions).

## Approval

Only proposals are approved, never a product, a process, or anything else in the model. Who must approve a proposal follows from which teams own or deliver what it changes, and from the roles in those teams. Withdrawing an agreed change takes a proposal too.

For what a team owns, its product owners approve. For what it delivers, the team lead does, not every member. A team has at most one lead, so it is always clear whose approval counts. A team without a lead is a [gap](#gaps). One person can lead several teams.

Anyone whose role approves can delegate that approval to someone else, for one of the team's responsibilities or for everything the role approves for in that team. Only the approval is delegated: the team stays responsible. That person's approval then counts as theirs. Whoever delegates stays accountable and can take the delegation back at any time.

Which approvals a proposal needs is described in [Who approves what](proposals.md#who-approves-what).

Loom uses responsibilities and stakes to find the people a proposal affects and notifies them, so its author does not have to know whom to ask.

## Gaps

Loom points out every product, business process, or module that nobody is responsible for, including work done by people that no team carries out. Having a stake in something does not count as being responsible for it.

- If nobody can approve for something, a proposal that touches it cannot be agreed until someone is named.
- A team that owns something but has no product owner is a gap, and so is a team without a lead. Loom shows it [further up](#company-structure) in the company.
