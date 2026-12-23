# SDLC Loom: concept

Status: draft

## Problem

In a company with many products and teams, the link between what was intended, what was decided, and what was built gets lost. Decisions live in meetings and chats, affected teams find out late, and nobody can reliably tell when the software has drifted from what the business expects.

## Role

Loom actively helps shape the product; it is not just a record of what people already wrote down. It:

- drafts scenarios from discussions and asks about missing variations;
- points out contradictions between scenarios, decisions, and implementation;
- raises decisions that nobody has made yet and brings in the people who need to make them;
- proposes changes and shows their impact before anyone commits to them.

Loom proposes, people decide. Anything it drafts is marked as a proposal until an authorized person accepts it.

## Core objects

| Object | Purpose |
| --- | --- |
| Scenario | Describes expected business behavior in language every role understands |
| Decision | Records a choice, its owner, rationale, rejected alternatives, and when to revisit it |
| Relationship | Links scenarios, decisions, products, teams, projects, and services |
| Communication | A typed message between teams or agents: proposal, question, objection, commitment, decision, notification, evidence, escalation |
| Evidence | Ties a scenario to the code, tests, and releases that support it |

Scenarios are the primary object. Expected behavior and current behavior are recorded separately, because they often differ.

## Scenario lifecycle

```mermaid
stateDiagram-v2
    [*] --> Proposed
    Proposed --> Discussed
    Discussed --> Agreed
    Agreed --> Accepted: accepted for implementation
    Accepted --> Implemented
    Implemented --> Verified
    Verified --> Superseded
    Superseded --> [*]
```

## Decision propagation

A changed decision starts a process that ends only when every affected team has resolved its part.

```mermaid
flowchart TD
    A[Decision changed] --> B[Find affected scenarios]
    B --> C[Trace dependent teams and services]
    C --> D[Send impact requests]
    D --> E{Team assessment}
    E -->|No impact| G[Resolved]
    E -->|Change needed| F[Commit, implement, and add evidence]
    E -->|Conflict| H[Escalate to decision owner]
    H --> A
    F --> G
```

## Principles

- Versioned records are the source of truth. LLMs help discover, draft, and analyze.
- Only an authorized person can accept a decision.
- Each agent represents one area of responsibility and sees only what its team may see.
- Slack, Jira, and GitLab are channels and integration points, not where knowledge lives.

## Open questions

- What does the first version include, and who uses it?
- Where are records stored: files in Git, or a database?
