# Detailed model

Part of the [SDLC Loom concept](concept.md).

Every object of the concept, how the objects relate, and how many of each there can be. The diagrams show the structure, one topic at a time. The rules that a diagram cannot show are in the [full model](model.dbml).

## Views

| View | Shows |
| --- | --- |
| [Products and business processes](#products-and-business-processes) | Domains, products, the tree of business processes, which scenarios apply to which product, and which known parts have none. |
| [Scenarios](#scenarios) | Versions of a scenario, their outcomes, sources, and proofs, what looks wrong, and dependencies between scenarios. |
| [Systems](#systems) | Systems, their modules, the contracts between modules, and versions of both. |
| [People](#people) | Teams, roles, responsibility, stakes, delegated approval, and agents. |
| [User needs](#user-needs) | What someone asks for, the processes it is about, and how it is answered or declined. |
| [Proposals and decisions](#proposals-and-decisions) | A proposal, its changes, and the modules they affect. |
| [Approval and impact](#approval-and-impact) | Who approves a proposal, what else it affects, and what has to be settled before it is agreed. |
| [Delivery and rollout](#delivery-and-rollout) | Which version is in effect for whom, which modules deliver it, and which teams have adopted it. |
| [Evidence and drift](#evidence-and-drift) | What was observed, what it proves, and what it conflicts with. |
| [Messages and work items](#messages-and-work-items) | What people and agents say about a proposal, and tickets in the work tracker. |

## How to read the diagrams

- A blue table belongs to the topic. A gray one belongs to another topic and is shown because the topic refers to it.
- **Bold** marks what identifies a row.
- `NN` means the concept requires a value. Everything else is optional.
- `*` and `1` at the ends of a line mean many and one. If the attribute that refers to the other table is optional, there can also be none.
- A table that is identified only by references to other tables connects them, many to many.
- A reference to a table that is not in the diagram has no line, but the attribute is there. Most of them are to a person.

Select a diagram to see it in full size.

## Products and business processes

[![Products and business processes: diagram of the tables and their relationships](views/products-and-processes.svg)](views/products-and-processes.svg)

Explained in [Products](products.md) and [Business processes](business-processes.md). Source: [products-and-processes.dbml](views/products-and-processes.dbml). [Back to the views](#views)

## Scenarios

[![Scenarios: diagram of the tables and their relationships](views/scenarios.svg)](views/scenarios.svg)

Explained in [Scenarios](scenarios.md). Source: [scenarios.dbml](views/scenarios.dbml). [Back to the views](#views)

## Systems

[![Systems: diagram of the tables and their relationships](views/systems.svg)](views/systems.svg)

Explained in [Systems](systems.md). Source: [systems.dbml](views/systems.dbml). [Back to the views](#views)

## People

[![People: diagram of the tables and their relationships](views/people.svg)](views/people.svg)

Explained in [People](people.md) and [Agents and messages](agents-and-messages.md). Source: [people.dbml](views/people.dbml). [Back to the views](#views)

## User needs

[![User needs: diagram of the tables and their relationships](views/user-needs.svg)](views/user-needs.svg)

Explained in [User needs](user-needs.md). Source: [user-needs.dbml](views/user-needs.dbml). [Back to the views](#views)

## Proposals and decisions

[![Proposals and decisions: diagram of the tables and their relationships](views/proposals.svg)](views/proposals.svg)

Explained in [Proposals](proposals.md). Source: [proposals.dbml](views/proposals.dbml). [Back to the views](#views)

## Approval and impact

[![Approval and impact: diagram of the tables and their relationships](views/approval-and-impact.svg)](views/approval-and-impact.svg)

Explained in [Proposals](proposals.md). Source: [approval-and-impact.dbml](views/approval-and-impact.dbml). [Back to the views](#views)

## Delivery and rollout

[![Delivery and rollout: diagram of the tables and their relationships](views/delivery.svg)](views/delivery.svg)

Explained in [Delivery and rollout](delivery.md). Source: [delivery.dbml](views/delivery.dbml). [Back to the views](#views)

## Evidence and drift

[![Evidence and drift: diagram of the tables and their relationships](views/evidence.svg)](views/evidence.svg)

Explained in [Evidence and drift](evidence.md). Source: [evidence.dbml](views/evidence.dbml). [Back to the views](#views)

## Messages and work items

[![Messages and work items: diagram of the tables and their relationships](views/messages-and-work.svg)](views/messages-and-work.svg)

Explained in [Agents and messages](agents-and-messages.md) and [Work tracking](work-tracking.md). Source: [messages-and-work.dbml](views/messages-and-work.dbml). [Back to the views](#views)
