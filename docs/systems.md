# Systems

Part of the [SDLC Loom concept](concept.md).

What a system consists of, and what its parts promise each other.

Delivery belongs to the system side. One scenario may need changes in several systems.

## System modules

A system module is a named part of a system. References and dependencies point to modules, so that Loom can tell precisely what a change affects.

- Modules are optional for small systems. A system without modules is treated as a single module.
- In a modular system, every reference and dependency names the module, not only the system.
- Modules can be versioned and delivered independently or as part of their system. This is specific to each company, and even to each system.
- What a module depends on, and which contract versions it uses, is known for each version of the module, because it can change with every release. Loom reads it from the code where it can. Where it cannot, a new version starts with what was known about the previous one, until someone corrects it.
- A dependency without a contract points to the other module, not to one of its versions, because it relies on whichever version is running.
- The teams responsible for the modules of a system define them, and agree among themselves if there are several. Loom can suggest modules from the code, and points out when the code no longer matches the defined ones.

Wherever these documents say module, they mean the whole system if it has no modules.

## Contracts

A contract is what a module promises to the modules that use it. A scenario is a promise to the business; a contract is a promise between teams that makes scenarios possible.

- The team responsible for a module is responsible for its contracts.
- Loom knows which modules use a contract, and through them, which scenarios depend on it. If it cannot tell whether a module is affected by a change, it treats it as affected until the lead of the team responsible for that module confirms that it is not. As with [scenarios](proposals.md#impact-on-other-scenarios), that answer is not evidence.
- A module can depend on another one without a contract. Loom records such a dependency and points it out, so the teams can decide whether to agree on a contract. Where a contract covers the dependency, it follows from the use of that contract.
- If a contract change does not affect the modules that use it, nobody has to approve it.
- If it does, the change needs a proposal, even if no scenario changes. The leads of all affected teams [approve](proposals.md#who-approves-what) it, because their teams have to adapt.
- If a scenario changes too, it is part of the same proposal, with the usual approvals.
- An old and a new version of a contract can exist side by side. Loom shows which module versions in production still use the old one, so it can be removed once none does. It knows which module version added a contract version and which one dropped it. If a contract version is no longer offered in production but is still used there, Loom points it out.
