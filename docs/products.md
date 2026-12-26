# Products

Part of the [SDLC Loom concept](concept.md).

What products are part of, how they relate to systems, and how they relate to each other.

Every product belongs to exactly one business domain. Business processes are in a domain only through the products they serve, so a process can be in several. No other rules depend on domains.

- Product and system are separate, and the relationship is many-to-many: a product can rely on several systems, and a system can serve several products. Neither contains the other.
- Products can be related directly, not only through shared systems: one can be built on top of another, and one can be sold with another.
- Scenarios belong to the product side. They describe what the customer or the business can expect, whichever systems deliver it. Products expect them through [business processes](business-processes.md), and each process says which of its products a scenario applies to.

## Internal products

A product is something the company offers, to customers or to its own people. What it offers to its own people is an internal product. Work inside the company serves internal products.

An internal product is a product like any other: it belongs to a business domain, a team owns it, and scenarios apply to it. So the same rules hold for all work.

## Product relationships

| Relationship | Meaning | Direction |
| --- | --- | --- |
| Built on | One product relies on what another one promises | One way: changes in the base product affect the product above it |
| Sold with | A dependent product is offered to the customer together with a parent product | One way: the dependent product is sold with the parent. The customer expects the two to work together |

- **Built on** is not recorded separately. It follows from scenarios: one product is built on another when a scenario that applies to it refers to a scenario that applies to the other product but not to it. The two products may share no system. What happens when one of them changes is described in [Proposals](proposals.md#impact-on-other-scenarios).
- **Sold with** is recorded, and says which product is the parent and which the dependent one. The dependent product can also be sold on its own. The relationship is stated through shared scenarios, which describe what the customer expects from the products as one offering.

There may be no owner for a combination of products. Each product owner covers their own part, and the owners must align with each other. The same applies when products expect different behavior from a shared system.

How owners reach alignment is specific to each company, and Loom does not prescribe it. Loom shows where alignment is needed, whether it has been reached, and what was agreed. Until then, the matter stays open and visible.
