# SDLC Loom: concept

The documents are grouped by topic. If you are new, read this page first, then the documents for [your role](#where-to-start).

| Topic | Document | Covers |
| --- | --- | --- |
| The model | [Products](products.md) | Business domains, products, and how they relate |
| | [Systems](systems.md) | Systems, modules, and contracts |
| | [Business processes](business-processes.md) | How work gets done, for customers and inside the company |
| | [Scenarios](scenarios.md) | What a scenario is, overlap, sharing, and completeness |
| People | [People](people.md) | Teams, product owners, responsibility, and approval |
| | [User needs](user-needs.md) | Stakeholders, what they ask for, and what happens to it |
| | [Agents and messages](agents-and-messages.md) | What agents can do, and how everyone communicates |
| How change happens | [Proposals](proposals.md) | Who approves what, and how scenarios are changed and retired |
| | [Delivery and rollout](delivery.md) | Audiences, states, partial rollout, going back, and replacing systems |
| | [Evidence and drift](evidence.md) | Proof that what scenarios say really happens, drift, and conflicts |
| Working with what exists | [Starting coverage](starting-coverage.md) | Describing products and processes that already exist |
| | [Work tracking](work-tracking.md) | The boundary with the work tracker |
| Reference | [Glossary](glossary.md) | What the terms mean |
| | [Detailed model](model.md) | Every object, relationship, and rule, in diagrams and in DBML |

## Where to start

| If you | Read first |
| --- | --- |
| own a product or a business process | [Scenarios](scenarios.md), [User needs](user-needs.md), [Proposals](proposals.md) |
| lead a dev team | [Systems](systems.md), [Proposals](proposals.md), [Delivery and rollout](delivery.md) |
| lead a business ops team | [Business processes](business-processes.md), [People](people.md), [Delivery and rollout](delivery.md) |
| depend on a business process | [User needs](user-needs.md), [Scenarios](scenarios.md) |
| work with agents | [Agents and messages](agents-and-messages.md), [Scenarios](scenarios.md) |
| bring Loom into a company | [Starting coverage](starting-coverage.md), [People](people.md), [Work tracking](work-tracking.md) |

## Problem

In a company with many products and teams, the link between what was intended, what was decided, and what was built gets lost. Decisions live in meetings and chats, affected teams find out late, and nobody can reliably tell when the software has drifted from what the business expects.

The problem is sharpest where products share systems. Different products can expect different behavior from the same system, and the conflict often surfaces only during implementation. Loom makes these expectations visible and gets conflicts decided before anyone builds.

## Role

Loom actively helps shape products and business processes; it is not just a record of what people already wrote down.

Loom itself checks and notifies. It:

- points out contradictions between scenarios, decisions, and implementation;
- points out missing variations and decisions that nobody has made yet, and notifies the people who need to make them;
- points out anything that nobody is responsible for;
- shows the impact of a proposal before anyone approves it.

People, and agents acting for them, draft and propose. They turn discussions into scenarios, ask questions, and suggest changes. Loom never makes a proposal itself, and nothing is agreed until the people responsible approve it.

## How it works

```mermaid
flowchart LR
    N[User need] --> P[Proposal]
    P --> I[Impact is worked out]
    I --> A[People approve]
    A --> D[Teams deliver]
    D --> E[In effect]
    E --> V[Evidence shows it works]
    V -.->|drift or a new need| P
```

1. Someone records what they [need](user-needs.md#user-need), or goes straight to a proposal.
2. A [proposal](proposals.md) describes what should happen as one or more [scenarios](scenarios.md), and what will prove it. It builds on what is proven today.
3. Loom works out what else the proposal affects and finds the people involved.
4. Everyone [whose approval is needed](proposals.md#who-approves-what) approves. The proposal is agreed, and is kept as the decision.
5. Teams plan the work in their own [tracker](work-tracking.md) and [deliver](delivery.md) it.
6. The new version comes into effect, for everyone at once or for one audience after another.
7. [Evidence](evidence.md) from real use shows that what the scenario says really happens.
8. If something else is seen later, Loom tells the people responsible.

What already exists is [described first](starting-coverage.md) in the same way, so that Loom can find impact from the start.

The terms are explained in the [glossary](glossary.md).

## How everything connects

Loom attaches to what a company already has. Companies understand these terms differently, so Loom fixes the relationships between them and lets each company map its own meaning onto them.

| Side | Abstractions |
| --- | --- |
| Organization | Business domain, product, [business process](business-processes.md), person, team |
| Software | System, system module, contract (API or event) |
| Work | Ticket, release |

```mermaid
flowchart LR
    D[Decision] -->|shapes| S[Scenario]
    N[Business domain] -->|parent of| P[Product]
    B[Business process] -->|serves| P
    B -->|expects| S
    P -->|built on| P
    P -->|sold with| P
    S -->|delivered by| M[System module]
    Y[System] -->|consists of| M
    M -->|exposes| C[Contract]
    M -->|depends on| M
    K[Ticket] -->|delivers| S
    E[Evidence] -->|supports| S
```

## Core objects

| Object | Purpose |
| --- | --- |
| Scenario | Describes expected business behavior in language every role understands |
| User need | Records what a stakeholder asks for and why, in their own words |
| Proposal | Suggests adding, changing, sharing, or retiring scenarios, moving them to other modules, or changing a contract, agreed as a whole |
| Decision | An agreed proposal: the choice, who approved it, why, rejected alternatives, and accepted drawbacks |
| Relationship | Links people, teams, products, business processes, user needs, scenarios, decisions, systems, modules, and contracts |
| Approval | What someone whose approval is needed [answered](proposals.md#agreement): yes, or an objection and why |
| Message | A [question, answer, or opinion](agents-and-messages.md#messages) about a proposal |
| Proof | Says what has to be seen to show that an outcome really happens, and where that will come from |
| Evidence | Says what was seen in real use, when, and where |

Scenarios are the primary object.

## Principles

- Nothing in Loom exposes production data.
- All scenarios are visible across the company.
- Versioned records are the source of truth. LLMs help discover, draft, and analyze.
- The version of a scenario in effect is right by default. If the software differs, the software is wrong.
- Only the people responsible can approve. Agents never can.
- Owners must align where their products meet. Loom makes the need and the result visible; the company decides how it happens.
- Agents act on behalf of people and teams, never on their own.
- Loom shows problems but does not block work or releases.
- Evidence comes from real use. If it cannot, Loom shows where it came from and why.
- A proposal builds on what was seen, never on what is assumed.
- Loom does not plan work. Planning stays in the work tracker.
- Loom does not plan or approve rollouts. It only tracks who gets which version.
- Chat, issue trackers, and code hosting are channels and integration points, not where knowledge lives.
