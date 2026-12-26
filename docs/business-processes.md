# Business processes

Part of the [SDLC Loom concept](concept.md).

Some systems are used by customers, others by the company itself. Both are described in the same way: through business processes, the people who have a stake in them, and the scenarios they consist of. For internal systems, the product owner stands between the stakeholders and the dev teams, and Loom supports the product owner in that work.

## Business process

A business process is how a certain kind of work gets done, from start to finish. It can involve several systems, several groups of people, and work done by hand.

- A business process has no [business domain](products.md) of its own. It is in the domains of the products it serves, which can be several.
- A business process can use several systems, and a system can support several business processes.
- A business process can serve several products, and it can differ from product to product. What is the same for all products is described once, in scenarios they share. Where a product differs, the difference is a variation of the shared scenario. If little is left in common, the product has its own scenario.
- A business process serves at least one product, directly or through its [subprocesses](#subprocesses). Each of its scenarios says which of the products it applies to. It can be all of them or only some.
- Loom shows which products a process serves and where it differs between them, so a change made for one product does not silently change the others.
- A business process lists its scenarios in order, so people can read it from start to finish. The order is only for reading. If it matters for behavior, a scenario says so.
- Loom shows how a process flows, from what its scenarios say [comes next](scenarios.md#what-comes-next). The flow between subprocesses follows from their scenarios.

Loom does not restrict the size of a business process or how many product owners it has. It can suggest splitting a process, but the product owners decide. See [Product owners](people.md#product-owners).

### Subprocesses

A business process can be part of another one, to any depth. A subprocess is a process like any other, and is part of at most one other process. Processes that need the same behavior share scenarios instead.

| | Along the tree |
| --- | --- |
| Responsibility | Passes down. A subprocess is owned and delivered by the same teams as the process above it, until it has teams of its own. Owning and delivering are separate, so it can have its own team for one of them only |
| Stakes | Pass down. A team with a stake in a process has one in all its parts |
| Products | Pass up. A process serves every product that its subprocesses serve |
| Scenarios | Do not pass. Each belongs to the process that expects it, so a scenario that spans several subprocesses belongs to the process above them |

Rearranging subprocesses needs no proposal, because no behavior changes. It can change who is responsible. Approvals still missing then move to whoever takes over, and approvals already given still count.

Subprocesses have an order too, and like the order of scenarios it is only for reading.

### One model for internal and external systems

- Scenarios are always expected by a business process, whether customers or the company's own people take part in it. Products expect scenarios through the processes that serve them.
- A scenario can be part of several business processes.
- The only difference is who takes part: customers in an external process, business ops teams in an internal one. Many processes have both.
- Work inside the company serves an [internal product](products.md#internal-products), so every process serves a product.
