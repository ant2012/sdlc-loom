# Products and systems

Part of the [SDLC Loom concept](concept.md).

Loom attaches to what a company already has. Companies understand these terms differently, so Loom fixes the relationships between them and lets each company map its own meaning onto them.

| Side | Abstractions |
| --- | --- |
| Organization | Business domain, product, [business process](business-processes.md), person, team |
| Software | System, system module, contract (API or event) |
| Work | Ticket, release |

Products and business processes can be children of a business domain. This is optional: either can exist without a domain. No rules depend on it.

- Product and system are separate, and the relationship is many-to-many: a product can rely on several systems, and a system can serve several products. Neither contains the other.
- Products can be related directly, not only through shared systems: one can be built on top of another, and products can be sold together.
- Scenarios belong to the product side. They describe what the customer or the business can expect, whichever systems deliver it. Products expect them through [business processes](business-processes.md).
- Delivery belongs to the system side. One scenario may need changes in several systems.
- Tickets deliver scenarios but do not define them. The scenario remains after the ticket is closed.

```mermaid
flowchart LR
    D[Decision] -->|shapes| S[Scenario]
    N[Business domain] -.->|optional parent of| P[Product]
    N -.->|optional parent of| B[Business process]
    B -->|serves| P
    B -->|expects| S
    P -->|built on| P
    P ---|sold with| P
    S -->|delivered by| M[System module]
    Y[System] -->|consists of| M
    M -->|exposes| C[Contract]
    M -->|depends on| M
    K[Ticket] -->|delivers| S
    E[Evidence] -->|supports| S
```

## System modules

A system module is a named part of a system. References and dependencies point to modules, so that Loom can tell precisely what a change affects.

- Modules are optional for small systems. A system without modules is treated as a single module.
- In a modular system, every reference and dependency names the module, not only the system.
- Modules can be versioned and delivered independently or as part of their system. This is specific to each company, and even to each system.
- The team responsible for a system defines its modules. Loom can suggest modules from the code, and points out when the code no longer matches the defined ones.

Wherever these documents say module, they mean the whole system if it has no modules.

## Contracts

A contract is what a module promises to the modules that use it. A scenario is a promise to the business; a contract is a promise between teams that makes scenarios possible.

- The team responsible for a module is responsible for its contracts.
- Loom knows which modules use a contract, and through them, which scenarios depend on it. If it cannot tell whether a module is affected by a change, it treats it as affected until the lead of the team responsible for that module confirms that it is not. As with [scenarios](proposals.md#impact-on-other-scenarios), that answer is not evidence.
- If a contract change does not affect the modules that use it, nobody has to approve it.
- If it does, the change needs a proposal, even if no scenario changes. The leads of all affected teams approve it, because their teams have to adapt. Product owners are notified, as with a [pure move](delivery.md#replacing-a-system).
- If a scenario changes too, it is part of the same proposal, with the usual approvals.
- An old and a new version of a contract can exist side by side. Loom shows who still uses the old one, so it can be removed once nobody does.

## Product relationships

| Relationship | Meaning | Direction |
| --- | --- | --- |
| Built on | One product relies on what another one promises | One way: changes in the base product affect the product above it |
| Sold together | Products are offered to the customer as one | Mutual: the customer expects them to work together |

- **Built on** is stated through scenarios. The scenarios of the upper product refer to the scenarios of the base product they rely on, even if the two products share no system. What happens when one of them changes is described in [Proposals](proposals.md#impact-on-other-scenarios).
- **Sold together** is stated through shared scenarios, which describe what the customer expects from the products as one offering.

There may be no owner for a combination of products. Each product owner covers their own part, and the owners must align with each other. The same applies when products expect different behavior from a shared system.

How owners reach alignment is specific to each company, and Loom does not prescribe it. Loom shows where alignment is needed, whether it has been reached, and what was agreed. Until then, the matter stays open and visible.
