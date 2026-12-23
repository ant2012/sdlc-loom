# Starting coverage

Part of the [SDLC Loom concept](concept.md).

Loom needs good coverage of existing products and business processes from the start. Otherwise overlaps, dependencies, and impact cannot be found reliably. How to reach that coverage is up to each company.

Scenarios can be written by people or retrieved by agents from what already exists. Starting coverage captures the truth: what the software does today, including behavior nobody is happy with.

Loom shows coverage for each product, business process, system, and module: which scenarios are approved, which are waiting for approval, and which known parts no scenario covers. It never claims that coverage is complete, because it cannot list behavior it does not know about.

## Two kinds of scenario

A proposed scenario is one of two kinds. Both go through the same process, with the same people approving.

| | Existing behavior | Change |
| --- | --- | --- |
| Says | This is how it works today | This is how it should work |
| Once approved | In effect at once | Agreed, then [delivered](delivery.md) and put into effect |

If existing behavior should be different, it is approved as it is, and then changed through a proposal of the other kind.

A scenario for existing behavior keeps a reference to what it was taken from. The approver can check that source, and it counts as the scenario's first evidence.

Existing behavior is not only described at the start. If it is found later without a scenario, it is proposed in the same way.
