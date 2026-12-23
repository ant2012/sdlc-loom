# Delivery and rollout

Part of the [SDLC Loom concept](concept.md).

Agreement and delivery are tracked separately, because a scenario can be agreed while only some of the modules behind it support it.

Agreed and in effect are also different things. When a proposal is agreed, its version becomes what teams deliver next. The version already in effect stays in effect until the new one replaces it.

## States

Verified, released, adopted, and in effect are separate things.

- **Verified:** the evidence shows that the software does what the scenario says.
- **Released:** that software is in production, possibly switched off.
- **Adopted:** the business ops team is ready to work the new way, and its lead has confirmed it.
- **In effect:** customers or the business actually get this behavior, whether it is verified or not.

A version should be verified before it comes into effect. Loom does not block releases, so this is not guaranteed. If a version is in effect but not verified, Loom points it out as a problem, unless the missing evidence is [expected later](#evidence-that-comes-after-the-start).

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

Each version of a scenario goes through these states. It is ready for an [audience](#partial-rollout) once every module needed for that audience is both verified and released, and every business ops team whose work it changes there has adopted it. [Evidence that comes after the start](#evidence-that-comes-after-the-start) is not needed for this. If a company does not switch behavior on separately, a version comes into effect as soon as it is released everywhere and the business ops teams start working the new way.

```mermaid
stateDiagram-v2
    InEffect: In effect
    [*] --> Proposed
    Proposed --> InEffect: existing behavior approved
    Proposed --> Agreed: change approved
    Proposed --> Withdrawn
    Agreed --> Ready: modules ready, business ops teams have adopted it
    Agreed --> Superseded: newer version agreed first
    Ready --> InEffect: switched on for someone
    Agreed --> InEffect: switched on before it is ready
    InEffect --> Ready: switched off, still ready
    InEffect --> Agreed: switched off, not ready
    Agreed --> Proposed: approvals must be confirmed again
    Ready --> Proposed: approvals must be confirmed again
    Ready --> Agreed: evidence no longer matches
    Agreed --> Withdrawn: cancelled
    Ready --> Withdrawn: cancelled
    InEffect --> Withdrawn: pilot dropped
    Ready --> Superseded: newer version agreed first
    InEffect --> Superseded: replaced by a newer version
    InEffect --> Retired: retirement approved, behavior switched off or removed
    Superseded --> InEffect: newer version switched off
    Withdrawn --> [*]
    Retired --> [*]
    Superseded --> [*]
```

## Partial rollout

New behavior is often switched on for some users first, tried as a pilot, or switched off again. These are not new or retired scenarios. They are versions of the same scenario, in effect for different audiences.

An audience is a group that gets the same behavior. It can be everyone.

- **One version per audience.** For any audience, a scenario has at most one version in effect and at most one agreed version waiting to be delivered. Different audiences can have different versions at the same time. If audiences overlap, the proposal says which version applies to people who belong to both.
- **Lasting differences are variations.** If two audiences are meant to get different behavior for good, that is one scenario with a variation, not two versions.

Loom needs to know which version is switched on for which audience. It only reads this information and never switches anything itself.

The rollout is approved as part of the proposal. It says which audiences get the new version, in what order, and whether this is a pilot. Switching the version on and off within the approved rollout needs no new approval. Going beyond it does, except for [switching off](#switching-off). Who does the switching is up to the company.

Loom compares what is switched on with the approved rollout and points out any difference, but does not block it.

Every partial rollout must end. The proposal says what ends it, such as a date or a result to reach. There are four outcomes:

- **Everyone gets it.** The earlier version is superseded.
- **It is dropped.** The product owner [withdraws](proposals.md#withdrawing-an-agreed-change) the new version, and the earlier version is in effect for everyone again.
- **The difference stays for good.** A new proposal turns it into one scenario with a variation.
- **A newer version overtakes it.** The proposal for the newer version says whether the rollout continues until the newer version replaces it, or ends at once. If it ends at once, the earlier version is in effect for that audience until the newer one arrives. The overtaken version is superseded.

If the end point passes without an outcome, Loom keeps pointing it out. Extending the rollout goes beyond what was approved, so it needs approval.

### Switching off

A version can be switched off at any time without approval, even after it has reached everyone. The earlier version is then in effect again, because that is what people get.

This is temporary. Loom keeps pointing it out until one of two things happens: the version is switched on again, which needs no new approval, or a proposal makes the return to the earlier version permanent.

### Batches

Scenarios that were split or combined are switched together: an audience gets all the new scenarios of the batch or none of them. Other scenarios approved in one proposal can be rolled out one after another, if the approved rollout says so.

### Evidence that comes after the start

Some evidence can only be collected once the version is in effect. The scenario says which evidence this is and when it is expected. Until then, Loom shows it as expected, not as a problem. There are two cases:

- **Pilots.** Evidence that needs real users is collected during the pilot. All evidence should be full before the version goes to everyone.
- **[Manual steps](evidence.md#manual-steps).** Their traces exist only once people work the new way.

Everything else should be verified before the version is switched on. If expected evidence does not arrive in time, Loom points it out.

## Replacing a system

Scenarios do not depend on the systems that deliver them, so replacing or rewriting a system does not change them by itself.

- **The business process stays the same.** The scenarios and their versions stay. Only the modules that deliver them change, and each new module needs its own evidence for every scenario it takes over.
- **The business process changes.** The affected scenarios are changed through proposals like any others. Loom shows which scenarios only move to the new system and which also change, so a change in behavior cannot slip in as part of a rewrite.
- **Moving gradually.** The old and new modules can deliver the same scenario at the same time for different audiences.
- **Finishing.** The old system can be switched off once every scenario it delivered is taken over by other modules or retired. Loom shows what is left.

Moving scenarios to other modules without changing them is a pure move. It is proposed like any other change, but only the leads of the teams involved approve it: for the old and the new modules, and for any business ops team whose work changes with the new system. Product owners are notified. Their approval is not needed, because what they approved stays the same.
