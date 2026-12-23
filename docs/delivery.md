# Delivery and rollout

Part of the [SDLC Loom concept](concept.md).

Agreement and delivery are tracked separately, because a scenario can be agreed while only some of the modules behind it support it.

Agreed and in effect are also different things. When a proposal is agreed, its version becomes what teams deliver next. The version already in effect stays in effect until the new one replaces it.

## Audiences

An audience is a group that gets the same behavior. It can be everyone. Different audiences can have different versions of the same scenario at the same time.

- **One version per audience.** For any audience, a scenario has at most one version in effect and at most one agreed version waiting to be delivered. If audiences overlap, the proposal says which version applies to people who belong to both.
- **Lasting differences are variations.** If two audiences are meant to get different behavior for good, that is one scenario with a variation, not two versions.

Loom needs to know which version is in effect for which audience. It only reads this information and never switches anything itself.

## States

- **Verified:** the evidence shows that the software does what the scenario says.
- **Released:** that software is in production, possibly switched off.
- **Adopted:** the business ops team is ready to work the new way, and its lead has confirmed it.
- **Ready:** every module needed is both verified and released, and every business ops team whose work changes has adopted the new way.
- **In effect:** people actually get this behavior, whether it is verified or not.

Verified and released are tracked for each module. They are independent: a module can be verified before it is released, or released switched off and verified in production.

```mermaid
flowchart LR
    P[Planned] --> I[Implemented]
    I -->|evidence is full| V[Verified]
    I -->|in production| R[Released]
    V --> D[Module is ready]
    R --> D
    V -.->|evidence no longer matches| I
```

The next diagram shows one version of a scenario for one audience.

```mermaid
stateDiagram-v2
    InEffect: In effect
    [*] --> Proposed
    Proposed --> Agreed: change approved
    Proposed --> InEffect: existing behavior approved
    Agreed --> Ready: verified, released, adopted
    Ready --> InEffect: switched on
    InEffect --> Superseded: newer version in effect
    InEffect --> Retired: no longer wanted
    Superseded --> [*]
    Retired --> [*]
```

The diagram shows the normal path. A version can also leave it:

- It is withdrawn or switched off, as described in [Going back](#going-back).
- It is superseded before it comes into effect, because a newer version is agreed first.
- It is no longer ready, because the evidence no longer matches.
- It comes into effect before it is ready. A version should be verified first, but Loom does not block releases, so this is not guaranteed. Loom points it out as a problem, unless the missing evidence is [expected later](#evidence-that-comes-after-the-start).

If a company does not switch behavior on separately, a version comes into effect as soon as it is released everywhere and the business ops teams start working the new way.

## Partial rollout

New behavior is often switched on for some users first, tried as a pilot, or switched off again. These are not new or retired scenarios. They are versions of the same scenario, in effect for different audiences.

The rollout is approved as part of the proposal. It says which audiences get the new version, in what order, and whether this is a pilot. Switching the version on and off within the approved rollout needs no new approval. Going beyond it does. Who does the switching is up to the company.

Loom compares what is switched on with the approved rollout and points out any difference.

Every partial rollout must end. The proposal says what ends it, such as a date or a result to reach. There are four outcomes:

- **Everyone gets it.** The earlier version is superseded.
- **It is dropped.** The new version is [withdrawn](#withdrawing), and the earlier version is in effect for everyone again.
- **The difference stays for good.** A new proposal turns it into one scenario with a variation.
- **A newer version overtakes it.** The proposal for the newer version says whether the rollout continues until the newer version replaces it, or ends at once. If it ends at once, the earlier version is in effect for that audience until the newer one arrives. The overtaken version is superseded.

If the end point passes without an outcome, Loom keeps pointing it out. Extending the rollout goes beyond what was approved, so it needs approval.

### Batches

Scenarios that were split or combined are switched together: an audience gets all the new scenarios of the batch or none of them. Other scenarios approved in one proposal can be rolled out one after another, if the approved rollout says so.

### Evidence that comes after the start

Some evidence can only be collected once the version is in effect. The scenario says which evidence this is and when it is expected. Until then, Loom shows it as expected, not as a problem. There are two cases:

- **Pilots.** Evidence that needs real users is collected during the pilot. All evidence should be full before the version goes to everyone.
- **[Manual steps](evidence.md#manual-steps).** Their traces exist only once people work the new way.

Everything else should be verified before the version is switched on. If expected evidence does not arrive in time, Loom points it out.

## Going back

| | Switching off | Withdrawing | New proposal |
| --- | --- | --- | --- |
| When | At any time | Until the change is in effect for everyone | Once it is in effect for everyone |
| Lasts | Temporarily | For good | For good |
| Approval | None | The people who [had to approve it](proposals.md#who-approves-what) | As for any change |

In each case the earlier version is in effect again. If there was no earlier version, nothing is in effect.

### Switching off

A version can be switched off at any time without approval, even after it has reached everyone.

Loom keeps pointing it out until one of three things happens: the version is switched on again, which needs no new approval; a newer version replaces it; or going back is made permanent by withdrawing the change or through a proposal. A version that is switched off does not count as waiting to be delivered.

### Withdrawing

An agreed change can be withdrawn until it is in effect for everyone, including during a pilot. This only goes back to what is already in effect, so it needs no new proposal.

- A change is withdrawn as a whole, as it was agreed. Parts that are already in effect for everyone stay as they are.
- To withdraw only a part, someone makes a new proposal with what should remain, and the people it affects approve it. A [batch](#batches) of split or combined scenarios can only be withdrawn whole.
- The reason is recorded with the decision.
- The [user needs](business-processes.md#user-need) the change was meant to answer are unanswered again.
- A team lead cannot withdraw a change to a scenario. If the team can no longer deliver, the lead raises it with the product owner.

## Replacing a system

Scenarios do not depend on the systems that deliver them, so replacing or rewriting a system does not change them by itself.

- **The business process stays the same.** The scenarios and their versions stay. Only the modules that deliver them change, and each new module needs its own evidence for every scenario it takes over. This is a pure move: it is proposed like any other change, but product owners do not have to approve it, because what they approved stays the same.
- **The business process changes.** The affected scenarios are changed through proposals like any others. Loom shows which scenarios only move to the new system and which also change, so a change in behavior cannot slip in as part of a rewrite.
- **Moving gradually.** The old and new modules can deliver the same scenario at the same time for different audiences.
- **Finishing.** The old system can be switched off once every scenario it delivered is taken over by other modules or retired. Loom shows what is left.
