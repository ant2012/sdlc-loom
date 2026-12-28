# Evidence and drift

Part of the [SDLC Loom concept](concept.md).

## Proof and evidence

| | Proof | Evidence |
| --- | --- | --- |
| Says | What has to be seen, and where that will come from | What was seen, when, and where it really came from |
| Belongs to | One outcome of a scenario | One proof |
| Comes in | In the proposal, before anyone approves | Once the behavior is in real use |
| Changes | Only with a new version of the scenario | Never. A newer observation is added |

Every outcome has at least one proof, for a change and for [existing behavior](scenarios.md#two-kinds-of-scenario) alike. Without it, the proposal is incomplete and cannot be agreed.

Loom observes and never blocks a release. It does not connect to the software itself. [Agents](agents-and-messages.md#agents) look at its logs and reports, and record in Loom what they saw.

### What is no evidence

Something must really have happened in the real software, or in the work of people. So these are no evidence:

- **Code that someone read.** It is a [source](scenarios.md#two-kinds-of-scenario) of the description.
- **A test in which something made up plays a system.** It shows what the author of the test believes about that system.
- **A closed ticket, or someone saying that it works.**

A team's own tests before a release are its own business. Loom neither asks for them nor collects them.

## Where evidence comes from

Evidence comes from production. In rare cases that is not possible, for example because a failure is too rare or too harmful to wait for. Then it can come from a testing environment, such as an end-to-end test of the real software.

- The author says in the proof why it cannot come from production.
- Loom shows the source and the reason to everyone who has to approve, so they can suggest a better source.
- When a later proposal builds on that outcome, its approvers see both too.
- Loom always shows the source next to the result: proven in production, or proven in a testing environment.
- If the two disagree, production counts.

Evidence can turn out to come from a testing environment although the proof expected production. Then whoever records it gives the reason.

Evidence names its source exactly enough that someone else can look at the same thing:

| Source | What it names |
| --- | --- |
| Production | The system and its version, the time, and the report or log |
| Testing environment | The same, and the test in its exact version |

## Proven

An outcome is proven when each of its proofs was seen as described. A scenario is proven when all its outcomes are, and something of it was seen in every related business process, product, and module. Not every combination of them has to be seen. Until then Loom shows how many outcomes are proven, such as 3 of 5.

- **Only what is in effect can be proven.** Evidence from a testing environment can exist earlier. It is kept, and counts once the version is in effect.
- **The latest observation counts.** Loom shows when an outcome was last seen and in which version of the software. Evidence does not run out. If the behavior changes, a newer observation shows it.
- **Each audience on its own.** If different [audiences](delivery.md#audiences) have different versions, this is judged for each of them. Evidence for everyone who uses a product also counts for smaller audiences of it that get the same outcome.
- **What stays the same stays proven.** If a new version leaves an outcome as it was, the evidence for it still counts, for the audiences it was collected for.

This follows the idea of an assurance case, as in [SACM](https://www.omg.org/spec/SACM) and [GSN](https://scsc.uk/gsn): an outcome is a claim, and evidence supports it.

## Work done by people

Often an outcome also depends on work that people do. Loom does not list the steps of that work, because how it is done belongs in the team's own instructions. It only needs to know that the outcome really happens.

Such an outcome is proven in the same way as any other. Actions that people take in a system can always be tracked, so the proof names the trace that shows the work was done. If it is done outside any system, the proof says where its result is recorded. If existing work leaves no trace, the first step is a change that adds one.

People can slowly stop doing something without any software changing, so it matters here how long ago the trace was last seen.

Loom records that the trace exists, never the [production data](#production-data) in it.

## Drift

Software can change without anyone proposing a change to a scenario. When what is seen differs from the version of a scenario that is in effect, the scenario is right by default and the software is wrong, unless two scenarios are in [conflict](#conflicts-between-scenarios). A version that is agreed but not yet in effect does not count as drift. If different versions are in effect for different [audiences](delivery.md#audiences), each audience is compared with its own version.

Evidence that differs says what happened instead. The scenario is then no longer proven. Loom notifies the lead of every team that delivers it and every product owner responsible for it. They either fix the software, which needs no proposal, or propose a new version of the scenario: a change, or a [correction](scenarios.md#correcting-a-description) if the description was wrong from the start. If it is the work done by people that differs, the business ops team corrects it. Until then the scenario is still what should happen, and the difference stays visible. It is over once a newer observation is as described.

Loom shows the difference but does not block anything.

## Conflicts between scenarios

Sometimes the software does what one scenario says and because of that breaks another. This is not drift: the software is not wrong, the scenarios contradict each other. Loom looks for [contradictions](proposals.md#contradictions) before a proposal is agreed, but some show only once the software runs. This can happen when an answer of ["not affected"](proposals.md#impact-on-other-scenarios) turns out to be wrong, or in any other way. The evidence that differs then names the scenario it conflicts with.

Loom shows it as a conflict and notifies the product owners and team leads of both scenarios. They settle it with a proposal that changes one or both, or by [withdrawing](delivery.md#withdrawing) a change that is not yet in effect for everyone. Until newer evidence is as described, both scenarios are shown as in conflict. Loom does not pick a side or block anything.

## Production data

Nothing in Loom may expose production data: not scenarios, evidence, decisions, messages, or any other document. When something is learned from production data, Loom records the behavior and where it was observed, never the data itself.
