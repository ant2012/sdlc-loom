# Delivery and rollout

Part of the [SDLC Loom concept](concept.md).

Agreement and delivery are tracked separately, because a scenario can be agreed while only some of the modules behind it support it.

Agreed and in effect are also different things. When a proposal is agreed, its version becomes what teams deliver next. The version already in effect stays in effect until the new one replaces it.

## States

Verified, released, and in effect are three separate things.

- **Verified:** the evidence shows that the software does what the scenario says.
- **Released:** that software is in production, possibly switched off.
- **In effect:** it is switched on, and customers or the business actually get this behavior.

Verified and released are tracked for each module the scenario needs. They are independent: a module can be verified before it is released, or released switched off and verified in production.

```mermaid
flowchart LR
    P[Planned] --> I[Implemented]
    I -->|evidence is full| V[Verified]
    I -->|in production| R[Released]
    V --> D[Module is ready]
    R --> D
    V -.->|evidence no longer matches| I
```

Each version of a scenario goes through these states. It is ready once every module it needs is both verified and released, apart from [evidence collected during a pilot](#evidence-collected-during-a-pilot). If a company does not switch behavior on separately, a version that becomes ready is in effect at once.

```mermaid
stateDiagram-v2
    InEffect: In effect
    [*] --> Proposed
    Proposed --> InEffect: existing behavior approved
    Proposed --> Agreed: change approved
    Proposed --> Withdrawn
    Agreed --> Ready: verified and released everywhere
    Agreed --> Superseded: newer version agreed first
    Ready --> InEffect: switched on for someone
    InEffect --> Ready: switched off for everyone
    Ready --> Withdrawn: dropped after a trial
    InEffect --> Superseded: replaced for everyone
    InEffect --> Retired: retirement approved, behavior switched off or removed
    Withdrawn --> [*]
    Retired --> [*]
    Superseded --> [*]
```

## Partial rollout

New behavior is often switched on for some users first, tried as a pilot, or switched off again. These are not new or retired scenarios. They are versions of the same scenario, in effect for different audiences.

An audience is a group that gets the same behavior. It can be everyone.

- **One version per audience.** For any audience, a scenario has at most one version in effect and at most one agreed version waiting to be delivered. Different audiences can have different versions at the same time.
- **Lasting differences are variations.** If two audiences are meant to get different behavior for good, that is one scenario with a variation, not two versions.

Loom needs to know which version is switched on for which audience. It only reads this information and never switches anything itself.

The rollout is approved as part of the proposal. It says which audiences get the new version, in what order, and whether this is a pilot. Switching the version on and off within the approved rollout needs no new approval. Going beyond it does. Who does the switching is up to the company.

Loom compares what is switched on with the approved rollout and points out any difference, but does not block it.

Every partial rollout must end. The proposal says what ends it, such as a date or a result to reach. There are three outcomes:

- **Everyone gets it.** The earlier version is superseded.
- **It is dropped.** The new version is withdrawn, the reason is recorded, and the earlier version is in effect for everyone again.
- **The difference stays for good.** A new proposal turns it into one scenario with a variation.

If the end point passes without an outcome, Loom keeps pointing it out. Extending the rollout goes beyond what was approved, so it needs approval.

### Batches

Scenarios that were split or combined are switched together: an audience gets all the new scenarios of the batch or none of them. Other scenarios approved in one proposal can be rolled out one after another, if the approved rollout says so.

### Evidence collected during a pilot

Some evidence can only be collected once real users get the new behavior. A scenario can say that certain evidence is collected during the pilot. Everything else must be verified before the version is switched on for the pilot audience, and the version cannot go to everyone until its evidence is full.

## Replacing a system

Scenarios do not depend on the systems that deliver them, so replacing or rewriting a system does not change them by itself.

- **The business process stays the same.** The scenarios and their versions stay. Only the modules that deliver them change, and each new module needs its own evidence for every scenario it takes over.
- **The business process changes.** The affected scenarios are changed through proposals like any others. Loom shows which scenarios only move to the new system and which also change, so a change in behavior cannot slip in as part of a rewrite.
- **Moving gradually.** The old and new modules can deliver the same scenario at the same time for different audiences.
- **Finishing.** The old system can be switched off once every scenario it delivered is taken over by other modules or retired. Loom shows what is left.

Moving scenarios to other modules without changing them is a pure move. It is proposed like any other change, but only the leads of the teams involved approve it, for both the old and the new modules. Product owners are notified. Their approval is not needed, because what they approved stays the same.
