# SDLC Loom: concept

Status: draft

## Problem

In a company with many products and teams, the link between what was intended, what was decided, and what was built gets lost. Decisions live in meetings and chats, affected teams find out late, and nobody can reliably tell when the software has drifted from what the business expects.

The problem is sharpest where products share systems. Different products can expect different behavior from the same system, and the conflict often surfaces only during implementation. Loom makes these expectations visible and gets conflicts decided before anyone builds.

## Role

Loom actively helps shape the product; it is not just a record of what people already wrote down.

Loom itself checks and notifies. It:

- points out contradictions between scenarios, decisions, and implementation;
- points out missing variations and decisions that nobody has made yet, and notifies the people who need to make them;
- shows the impact of a proposal before anyone approves it.

People, and agents acting for them, draft and propose. They turn discussions into scenarios, ask questions, and suggest changes. Loom never makes a proposal itself, and nothing is agreed until the people responsible approve it.

## Organization and software

Loom attaches to what a company already has. Companies understand these terms differently, so Loom fixes the relationships between them and lets each company map its own meaning onto them.

| Side | Abstractions |
| --- | --- |
| Organization | Business domain, product, person, team |
| Software | System or service, contract (API or event), repository |
| Work | Initiative, epic, ticket, release |

- Product and system are separate, and the relationship is many-to-many: a product can rely on several systems, and a system can serve several products. Neither contains the other.
- Products can be related directly, not only through shared systems: one can be built on top of another, and products can be sold together.
- Scenarios belong to the product side. They describe what the customer or the business can expect, whichever systems deliver it.
- Delivery belongs to the system side. One scenario may need changes in several systems.
- Tickets deliver scenarios but do not define them. The scenario remains after the ticket is closed.
- Communication goes between people, directly or as a team. Evidence comes from repositories, tests, and releases.

```mermaid
flowchart LR
    D[Decision] -->|shapes| S[Scenario]
    P[Product] -->|expects| S
    P -->|built on| P
    P ---|sold with| P
    S -->|delivered by| Y[System]
    Y -->|exposes| C[Contract]
    K[Ticket] -->|delivers| S
    E[Evidence] -->|supports| S
```

### People and responsibility

A team is just a group of people. The basic link is between a person and anything in the model: a product, a scenario, a decision, a system, a contract, or a part of any of them. A team can hold the same link.

A team's responsibility is the default for its members. Within the team, each person's responsibility can be adjusted: added, narrowed, or removed. Only these differences need to be recorded.

Personal adjustments do not reduce what the team is responsible for. If they leave part of it with no one, Loom shows the team lead a gap inside the team. This does not block proposals, because the team lead can still approve.

When someone joins a team, they get its defaults. When they leave, their defaults and adjustments end, and Loom shows any gap this creates. Approvals they have already given still count; approvals still missing move to whoever takes over. If a team lead leaves, nobody can approve for the team until a new lead is named.

Each link says what kind of responsibility it is:

| Kind | Meaning |
| --- | --- |
| Approves | A proposal cannot be agreed without them |
| Delivers | They make the software do what the scenario says |
| Must be consulted | They are asked before agreement, but cannot block it |

These three are fixed, because Loom's rules depend on them. Companies can add their own kinds, which Loom only displays.

One person can hold different responsibilities for different things. A role is what someone does for a particular thing, not a job title. Product owner and team lead are simply the people who approve for a given product or team, whatever the company calls them.

Approving is the exception to team defaults: when a team's approval is needed, the team lead gives it, not every member.

Team leads and product owners can delegate approval for a particular thing to someone else. That person's approval then counts as theirs. Whoever delegates stays accountable and can take the delegation back at any time.

Loom uses these links to find the people a proposal affects and notifies them, so its author does not have to know whom to ask. If nobody can approve something, Loom shows it as a gap, and a proposal that touches it cannot be agreed until someone is named. If several people approve the same thing, all of them must approve.

```mermaid
flowchart LR
    H[Person] -->|member of| T[Team]
    L[Team lead] -->|approves for| T
    T -->|default responsibility| X[Anything in the model]
    H -->|personal adjustment| X
```

### Agents

An agent acts on behalf of a person or a team. There are no independent agents.

An agent takes on the links of the person or team it acts for. It follows what they are responsible for, and when their responsibility changes, so does the agent's. It sees only what they may see; an agent acting for a team sees what the team as a whole may see, not what each member may see personally.

An agent can draft, check, ask, and answer for them. It can also summarize a proposal and recommend whether to approve it. It can never approve: approval is always given by a person, because that is where someone takes responsibility.

Whatever an agent does shows both the agent and who it acts for, so people always know whether they are dealing with a person or an agent, and the history stays clear.

### Product relationships

| Relationship | Meaning | Direction |
| --- | --- | --- |
| Built on | One product relies on what another one promises | One way: changes in the base product affect the product above it |
| Sold together | Products are offered to the customer as one | Mutual: the customer expects them to work together |

There may be no owner for a combination of products. Each product owner covers their own part, and the owners must align with each other. The same applies when products expect different behavior from a shared system.

How owners reach alignment is specific to each company, and Loom does not prescribe it. Loom shows where alignment is needed, whether it has been reached, and what was agreed. Until then, the matter stays open and visible.

- **Built on** is stated through scenarios. The upper product names the scenarios of the base product it relies on. Before one of them changes, the owner of the upper product is consulted, even if the two products share no system. Their approval is not required.
- **Sold together** is stated through shared scenarios, which describe what the customer expects from the products as one offering.

## Core objects

| Object | Purpose |
| --- | --- |
| Scenario | Describes expected business behavior in language every role understands |
| Proposal | Suggests adding, changing, or retiring scenarios, agreed as a whole |
| Decision | Records the result of a proposal: the choice, its owner, rationale, rejected alternatives, and when to revisit it |
| Relationship | Links people, teams, products, scenarios, decisions, and systems |
| Communication | A typed message between people, teams, or agents: proposal, question, objection, approval, notification, evidence |
| Evidence | Ties a scenario to the code, tests, and releases that support it |

Scenarios are the primary object. Expected behavior and current behavior are recorded separately, because they often differ.

## Scenario

A scenario describes one business situation and what should happen in it, written so that every role reads it the same way. It contains:

- the situation: who, and in what circumstances;
- the expected outcome;
- variations, where the outcome changes;
- open questions.

It is not a requirement, a ticket, or a UI flow. It stays true even if the software is rewritten.

Loom does not restrict the size of a scenario or prescribe when to split one. That is up to the people who write it.

A scenario says what should happen. A decision says why it was settled that way. One decision can shape many scenarios, so a proposal to change it shows which ones to revisit.

### Visibility

All scenarios are visible to everyone in the company, so anyone, or an agent acting for them, can notice an overlap or a dependency.

### No overlap

Scenarios do not overlap: each expected behavior is described in exactly one scenario. Several products can share a scenario. A change to a shared scenario needs approval from the owner of every product that shares it.

A scenario that depends on behavior described elsewhere refers to that scenario instead of repeating it. This is the only link between scenarios. When a scenario changes, the people who approve the scenarios that refer to it are consulted. Their approval is not required.

Loom checks every proposal for possible overlap with other agreed scenarios. The people approving the proposal decide whether an overlap is real. If it is not, that is recorded and Loom does not raise it again. If it is, it has to be resolved before the proposal is agreed, by referring to the existing scenario, sharing it, or changing it in the same proposal.

Concurrent proposals to change the same scenario are not an overlap. They are alternatives until one is agreed.

### Completeness

Whether evidence is enough is settled by the scenario itself, not judged after delivery. For full evidence to be possible, the scenario must:

- be detailed enough to show, for the expected outcome and every variation, what would prove it;
- have its relationships to products and systems well identified, so it is clear where each piece of evidence comes from.

Evidence is full when the expected outcome and every variation are covered in every related product and system.

Loom checks completeness while the scenario is still a proposal, and points out vague outcomes, missing variations, and missing relationships. The people approving the proposal decide whether each one is a real problem. If it is not, that is recorded and Loom does not raise it again.

A scenario with open questions is not complete and cannot be agreed. A question is closed by answering it in the scenario, by recording that it does not matter, or by moving the unclear part into a separate proposal.

If delivery shows that something was missing, the scenario is corrected through a new proposal, with the same approval process however small the correction is. Meanwhile, the agreed version stands and teams can keep delivering what it covers.

### Agreement

A scenario is agreed when everyone whose approval is needed has approved it:

- the product owner approves what should happen;
- the team lead approves that the team will deliver it, and if several teams deliver it, the lead of each one must approve;
- team members approve if the team lead asks them to.

The team lead normally asks the team to make this choice together. Which members must also approve is up to the team lead.

Loom shows who has approved, whose approval is still missing, and who objected and why. It can remind people, but silence never counts as approval.

### Changes

An agreed scenario is changed through a proposal. A scenario can have several proposals open at the same time. Loom shows everyone involved in one of them the others, so nobody approves a proposal without knowing about the alternatives.

Agreed and in effect are different things. When a proposal is agreed, its version becomes what teams deliver next. The version already in effect stays in effect until the new one is delivered and verified in every related system. A scenario has at most one version in effect and at most one agreed version waiting to be delivered.

Each proposal goes through agreement on its own, with its own approvals. When one is agreed, the others for the same scenario stay open but are now compared with the newly agreed version, and approvals already given to them must be confirmed again.

A proposal can cover several scenarios, including scenarios of different products. It is agreed as a whole, once everyone needed has approved. If part of it is ready sooner, its author can split it into separate proposals.

### Splitting and combining

Scenarios can be split or combined. The old and new scenarios form one batch: they are approved together in one proposal, and replaced together. The old scenarios stay in effect until all the new ones are delivered and verified, so expected behavior is never missing or described twice.

### Retiring

A scenario that is no longer wanted is retired through a proposal, with the same approval process. It stays in effect until the behavior is gone from the software, and is then kept as history.

### Lifecycle

Agreement and delivery are tracked separately, because a scenario can be agreed while only some of the systems behind it support it.

Each version of a scenario goes through these states:

```mermaid
stateDiagram-v2
    InEffect: In effect
    [*] --> Proposed
    Proposed --> InEffect: existing behavior approved
    Proposed --> Agreed: change approved
    Proposed --> Withdrawn
    Agreed --> InEffect: delivered and verified
    Agreed --> Superseded: newer version agreed first
    InEffect --> Superseded: newer version in effect
    InEffect --> Retired: behavior removed from the software
    Withdrawn --> [*]
    Retired --> [*]
    Superseded --> [*]
```

Delivery is tracked for each system the scenario needs:

```mermaid
stateDiagram-v2
    [*] --> Planned
    Planned --> Implemented
    Implemented --> Verified: evidence is full
    Verified --> Implemented: evidence no longer matches
    Verified --> [*]
```

## Starting coverage

Loom needs good coverage of existing products from the start. Otherwise overlaps, dependencies, and impact cannot be found reliably. How to reach that coverage is up to each company.

Scenarios can be written by people or retrieved by agents from what already exists. Starting coverage captures the truth: what the software does today, including behavior nobody is happy with.

Loom shows coverage for each product and system: which scenarios are approved, which are waiting for approval, and which known parts no scenario covers. It never claims that coverage is complete, because it cannot list behavior it does not know about.

### Two kinds of scenario

A proposed scenario is one of two kinds. Both go through the same process, with the same people approving.

| | Existing behavior | Change |
| --- | --- | --- |
| Says | This is how it works today | This is how it should work |
| Once approved | In effect at once | Agreed, then in effect when delivered and verified |

If existing behavior should be different, it is approved as it is, and then changed through a proposal of the other kind.

A scenario for existing behavior keeps a reference to what it was taken from. The approver can check that source, and it counts as the scenario's first evidence.

Existing behavior is not only described at the start. If it is found later without a scenario, it is proposed in the same way.

## From proposal to delivery

Impact is worked out before anything is agreed, because the people affected have to approve first.

```mermaid
flowchart TD
    A[Proposal made] --> B[Loom finds affected scenarios, products, systems, and people]
    B --> C{People assess it}
    C -->|Objection| D[Owners and leads align]
    D -->|Revised| B
    D -->|Dropped| W[Proposal withdrawn]
    C -->|Everyone needed has approved| E[Proposal agreed]
    E --> F[Decisions recorded with reasons]
    F --> G[Teams deliver]
    G --> H[Evidence added]
    H --> I[New version in effect]
```

A decision is the recorded result of a proposal: what was chosen, why, and what was rejected. It does not change on its own. Changing a decision takes a new proposal, and the earlier decision is kept as history.

## Boundary with work tracking

Planning stays in the work tracker. Loom does not manage tasks, estimates, priorities, assignees, or dates.

| Loom holds | The work tracker holds |
| --- | --- |
| What should happen | What work is needed |
| Who approved it and why | Who does it and when |
| Whether it is proven | How far the work has progressed |

Once a proposal is agreed, teams plan the work in their own tracker. Tickets refer to the scenarios they deliver.

Loom only reads the tracker: it shows progress from it, but never creates, moves, or closes tickets. A closed ticket does not make a scenario verified. Only evidence does.

Loom shows work that refers to no scenario, but does not block it. The team lead decides whether the work changes expected behavior. If it does, it needs a proposal. If it does not, that is recorded and Loom does not raise it again.

Fixing a bug needs no proposal, because it brings the software back to what the scenario already says. The ticket refers to that scenario.

## Drift

Software can change without anyone proposing a change to a scenario. When the software differs from the version of a scenario that is in effect, the scenario is right by default and the software is wrong. A version that is agreed but not yet delivered does not count as drift.

Evidence belongs to a specific version of a system. When a system changes, Loom knows which scenarios the change affects. For those, renewing the evidence is mandatory. For the others, the evidence stays valid. If Loom cannot tell whether a scenario is affected, it treats it as affected.

This depends on the relationships between scenarios and systems being precise: a scenario is linked to the parts of a system that deliver it, not only to the system as a whole.

If the renewed evidence no longer matches the scenario, the scenario stops being verified. Loom notifies the lead of every team that delivers it and the owner of every product that uses it. They either fix the software, which needs no proposal, or propose a change to the scenario. Until then the scenario stays in effect and the mismatch stays visible.

Loom shows the mismatch but does not block anything. Whether to stop a release is up to the company.

## Production data

Nothing in Loom may expose production data: not scenarios, evidence, decisions, messages, or any other document. When something is learned from production data, Loom records the behavior and where it was observed, never the data itself.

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
