# SDLC Loom: concept

| Document | Covers |
| --- | --- |
| [Products and systems](products-and-systems.md) | Products, systems, modules, and how they relate |
| [Business processes](business-processes.md) | Processes, dev and business ops teams, stakeholders, and user needs |
| [People and agents](people-and-agents.md) | Teams, responsibility, approval, messages, and agents |
| [Scenarios](scenarios.md) | What a scenario is, overlap, sharing, and completeness |
| [Proposals](proposals.md) | Who approves what, and how scenarios are changed and retired |
| [Delivery and rollout](delivery.md) | Audiences, states, partial rollout, going back, and replacing systems |
| [Evidence and drift](evidence.md) | Proof that what scenarios say really happens, drift, and conflicts |
| [Starting coverage](starting-coverage.md) | Describing products and processes that already exist |
| [Work tracking](work-tracking.md) | The boundary with the work tracker |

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
    D --> V[Evidence shows it works]
    V --> E[In effect]
    E -.->|drift or a new need| P
```

1. Someone records what they [need](business-processes.md#user-need), or goes straight to a proposal.
2. A [proposal](proposals.md) describes what should happen as one or more [scenarios](scenarios.md).
3. Loom works out what else the proposal affects and finds the people involved.
4. Everyone [whose approval is needed](proposals.md#who-approves-what) approves. The proposal is agreed, and the decision is recorded.
5. Teams plan the work in their own [tracker](work-tracking.md) and [deliver](delivery.md) it.
6. [Evidence](evidence.md) shows that what the scenario says really happens.
7. The new version comes into effect, for everyone at once or for one audience after another.
8. Loom keeps watching. If the software or the work drifts away from the scenario, it tells the people responsible.

What already exists is [described first](starting-coverage.md) in the same way, so that Loom can find impact from the start.

| Term | Meaning |
| --- | --- |
| Version | One state of a scenario. Every agreed change creates a new one |
| Audience | A group that gets the same behavior |
| Agreed | Everyone whose approval is needed has approved |
| Verified | The evidence is full |
| In effect | People actually get this behavior |
| Drift | What really happens no longer matches the version in effect |

## Core objects

| Object | Purpose |
| --- | --- |
| Scenario | Describes expected business behavior in language every role understands |
| User need | Records what a stakeholder asks for and why, in their own words |
| Proposal | Suggests adding, changing, sharing, or retiring scenarios, moving them to other modules, or changing a contract, agreed as a whole |
| Decision | Records the result of a proposal: the choice, who approved it, rationale, rejected alternatives, and optionally [when to revisit it](proposals.md#revisiting-decisions) |
| Relationship | Links people, teams, products, business processes, user needs, scenarios, decisions, systems, modules, and contracts |
| Message | A [question, answer, opinion, approval, objection, or notification](people-and-agents.md#messages) about something in the model |
| Evidence | Shows that the software, and the people using it, do what a scenario says |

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
- Loom does not plan work. Planning stays in the work tracker.
- Chat, issue trackers, and code hosting are channels and integration points, not where knowledge lives.
