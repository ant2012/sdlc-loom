# Products

Part of the [SDLC Loom concept](concept.md).

What products are part of, how they relate to systems, and how they relate to each other.

Products can be children of a business domain. This is optional: a product can exist without one. Business processes are in a domain only through the products they serve, so a process can be in several. No rules depend on it.

- Product and system are separate, and the relationship is many-to-many: a product can rely on several systems, and a system can serve several products. Neither contains the other.
- Products can be related directly, not only through shared systems: one can be built on top of another, and products can be sold together.
- Scenarios belong to the product side. They describe what the customer or the business can expect, whichever systems deliver it. Products expect them through [business processes](business-processes.md).

## Product relationships

| Relationship | Meaning | Direction |
| --- | --- | --- |
| Built on | One product relies on what another one promises | One way: changes in the base product affect the product above it |
| Sold together | Products are offered to the customer as one | Mutual: the customer expects them to work together |

- **Built on** is stated through scenarios. The scenarios of the upper product refer to the scenarios of the base product they rely on, even if the two products share no system. What happens when one of them changes is described in [Proposals](proposals.md#impact-on-other-scenarios).
- **Sold together** is stated through shared scenarios, which describe what the customer expects from the products as one offering.

There may be no owner for a combination of products. Each product owner covers their own part, and the owners must align with each other. The same applies when products expect different behavior from a shared system.

How owners reach alignment is specific to each company, and Loom does not prescribe it. Loom shows where alignment is needed, whether it has been reached, and what was agreed. Until then, the matter stays open and visible.
