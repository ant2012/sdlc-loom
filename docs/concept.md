# SDLC Loom: concept

Status: draft

| Document | Covers |
| --- | --- |
| [Products and systems](products-and-systems.md) | Products, systems, modules, and how they relate |
| [Business processes](business-processes.md) | Processes, dev and business ops teams, stakeholders, and user needs |
| [People and agents](people-and-agents.md) | Teams, responsibility, approval, messages, and agents |
| [Scenarios](scenarios.md) | What a scenario is, overlap, and completeness |
| [Proposals](proposals.md) | How scenarios are proposed, approved, changed, and retired |
| [Delivery and rollout](delivery.md) | States, release, partial rollout, and replacing systems |
| [Evidence and drift](evidence.md) | Proof that software does what scenarios say |
| [Starting coverage](starting-coverage.md) | Describing products and processes that already exist |
| [Work tracking](work-tracking.md) | The boundary with the work tracker |
| [Open questions](open-questions.md) | What is still to be settled |

In these documents, "Proposed, not yet agreed" marks ideas that are still under discussion. Everything else is settled.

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

## Core objects

| Object | Purpose |
| --- | --- |
| Scenario | Describes expected business behavior in language every role understands |
| User need | Records what a stakeholder asks for and why, in their own words |
| Proposal | Suggests adding, changing, or retiring scenarios, moving them to other modules, or changing a contract, agreed as a whole |
| Decision | Records the result of a proposal: the choice, its owner, rationale, rejected alternatives, and optionally [when to revisit it](proposals.md#revisiting-decisions) |
| Relationship | Links people, teams, products, business processes, user needs, scenarios, decisions, systems, and modules |
| Message | A [question, answer, opinion, approval, objection, or notification](people-and-agents.md#messages) about something in the model |
| Evidence | Ties a scenario to the code, tests, and releases that support it |

Scenarios are the primary object. Expected behavior and current behavior are recorded separately, because they often differ.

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
