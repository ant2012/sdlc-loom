# Delivery and rollout

Part of the [SDLC Loom concept](concept.md).

Agreement and delivery are tracked separately, because a scenario can be agreed while only some of the modules behind it support it.

Agreed and in effect are also different things. When a proposal is agreed, its version becomes what teams deliver next. The version already in effect stays in effect until the new one replaces it.

## Audiences

An audience is a group of users in one product that gets the same behavior. It can be everyone who uses the product. Different audiences can have different versions of the same scenario at the same time.

- **Users and product together.** Behavior depends on both, so someone who uses two products can get a different version in each. The same kind of users in two products are two audiences.
- **Who the users are.** They are whoever takes part in the business process, including the company's own people. Loom names the group, never who is in it.
- **One version per audience.** In any business process, a scenario has for each audience at most one version in effect and at most one agreed version waiting to be delivered. Audiences can overlap only within one product. For users who belong to both, Loom reads which version they get.
- **Each process on its own.** If several business processes share a scenario, its state is tracked separately in each of them, so it can be in effect in one and still waiting in another.
- **Lasting differences are variations.** If two audiences are meant to get different behavior for good, that is one scenario with a variation, not two versions.

Loom needs to know which version is in effect for which audience in which business process. It only reads this information and never switches anything itself.

## States

One version of a scenario goes through these states, for one audience in one business process:

```mermaid
stateDiagram-v2
    InEffect: In effect, not proven yet
    Proven: In effect, proven
    Differs: In effect, differs
    [*] --> Proposed
    Proposed --> Agreed: change approved
    Proposed --> InEffect: existing behavior approved
    Agreed --> InEffect: people start using it
    InEffect --> Proven: seen in real use as described
    InEffect --> Differs: seen in real use, but different
    Proven --> Differs: seen different later
    Differs --> Proven: seen as described again
```

- **Agreed:** everyone needed has approved, and teams can deliver it.
- **In effect:** people actually get this behavior. This is a fact, whether anyone has checked it or not.
- **Proven, or differs:** what [evidence](evidence.md) shows about a version in effect. Loom always shows it next to "in effect".

A version in effect ends as superseded when a newer version takes its place, or as retired when it is no longer wanted. It can also be superseded before it comes into effect, because a newer version is agreed first. How it is withdrawn or switched off is described in [Going back](#going-back).

Until a version is in effect, Loom shows how far its delivery is:

- **Implemented:** which version of each module has it.
- **Released:** that version is in production, possibly switched off.
- **Adopted:** the business ops team is ready to work the new way, and its lead has confirmed it.

None of these is a condition. Loom does not judge whether a version is ready, and blocks no release. If a company does not switch behavior on separately, a version comes into effect as soon as it is released everywhere and the business ops teams start working the new way.

## Partial rollout

New behavior is often switched on for some users first, tried as a pilot, or switched off again. These are not new or retired scenarios. They are versions of the same scenario, in effect for different audiences.

Loom only tracks this. Who gets the new version, when, and in what order is not part of a proposal and needs no approval in Loom. It is up to the company, like the switching itself. A proposal says what should happen, not how it is rolled out.

Loom shows which audiences have which version, and how long a version has been in effect for only some of them. Temporary differences between audiences are the company's business, but lasting ones have to be agreed. So Loom keeps pointing out a partial rollout until one of these happens:

- **Everyone gets it.** The earlier version is superseded.
- **It is dropped.** The new version is [withdrawn](#withdrawing), and the earlier version is in effect for everyone again.
- **The difference stays for good.** A new proposal turns it into one scenario with a variation.
- **A newer version replaces it.** Until then, each audience keeps the version it has, unless the company switches it.

### Batches

Scenarios that were split or combined are switched together: an audience gets all the new scenarios of the batch or none of them. If an audience gets only some of them, Loom points it out. Other scenarios approved in one proposal can be rolled out one after another.

### Pilots

A pilot is real use, so what is seen in it is evidence from production. It counts for the audience of the pilot. When everyone gets the version, the others still have to be seen.

## Going back

| | Switching off | Withdrawing | Another change |
| --- | --- | --- | --- |
| When | At any time | Until the change is in effect for everyone | Once it is in effect for everyone |
| Lasts | Temporarily | For good | For good |
| Approval | None | The people who [had to approve it](proposals.md#who-approves-what) | As for any change |

In each case the earlier version is in effect again. If there was no earlier version, nothing is in effect.

### Switching off

A version can be switched off at any time without approval, even after it has reached everyone.

Loom keeps pointing it out until one of three things happens: the version is switched on again, which needs no new approval; a newer version replaces it; or going back is made permanent, by withdrawing the change or by another change. A version that is switched off does not count as waiting to be delivered.

### Withdrawing

An agreed change can be withdrawn until it is in effect for everyone, including during a pilot. This only goes back to what is already in effect. It takes a small proposal of its own, which says only what it withdraws and why.

- A change is withdrawn as a whole, as it was agreed. Parts that are already in effect for everyone stay as they are.
- To withdraw only a part, someone makes a new proposal with what should remain, and the people it affects approve it. A [batch](#batches) of split or combined scenarios can only be withdrawn whole.
- The people who had to approve the change approve the withdrawal, as described in [Who approves what](proposals.md#who-approves-what). Once they have, the change is withdrawn at once.
- The [user needs](user-needs.md#user-need) the change was meant to answer are unanswered again.
- If a team can no longer deliver a change to a scenario, its lead can propose to withdraw it, but the product owners decide.

## Replacing a system

Scenarios do not depend on the systems that deliver them, so replacing or rewriting a system does not change them by itself.

- **The business process stays the same.** The scenarios and their versions stay. Only the modules that deliver them change. A scenario counts as proven again once it was seen working with the new modules. This is a pure move: it is proposed like any other change, but product owners do not have to approve it, because what they approved stays the same.
- **The business process changes.** The affected scenarios are changed through proposals like any others. Loom shows which scenarios only move to the new system and which also change, so a change in behavior cannot slip in as part of a rewrite.
- **Moving gradually.** The old and new modules can deliver the same scenario at the same time for different audiences.
- **Finishing.** The old system can be switched off once every scenario it delivered is taken over by other modules or retired. Loom shows what is left.
