# Work tracking

Part of the [SDLC Loom concept](concept.md).

Planning stays in the work tracker. Loom does not manage tasks, estimates, priorities, assignees, or dates.

| Loom holds | The work tracker holds |
| --- | --- |
| What should happen | What work is needed |
| Who approved it and why | Who does it and when |
| Whether it is proven | How far the work has progressed |

Once a proposal is agreed, teams plan the work in their own tracker. Tickets deliver scenarios but do not define them. The scenario remains after the ticket is closed.

## References

Loom is aware of the work tracker. A ticket refers to the agreed change it delivers, or to the scenario if it fixes a bug, and Loom refers to the tickets, so either can be found from the other.

Loom only reads the tracker: it shows progress from it, but never creates, moves, or closes tickets.

## Alignment

Loom checks whether tickets and scenarios are aligned, and points out where they are not. It does not block anything or change the ticket. It looks for:

- an agreed change that no ticket delivers;
- a ticket that describes something different from the change or scenario it refers to;
- an open ticket for a change that was withdrawn or replaced, or for a scenario that was retired, unless it removes leftover code;
- a change whose tickets are all closed but which is not [verified](evidence.md#full-evidence), apart from evidence that is [expected later](delivery.md#evidence-that-comes-after-the-start).

A closed ticket does not make a scenario verified. Only evidence does.

## Work without a scenario

Loom shows work that refers to no scenario or proposal, but does not block it. The team lead decides whether the work changes expected behavior. If it does, it needs a proposal. If it does not, that is recorded and Loom does not raise it again.

Fixing a bug needs no proposal, because it brings the software back to what the scenario already says. The ticket refers to that scenario.

If no scenario describes the behavior yet, the bug can still be fixed. The correct behavior is then proposed as a scenario, so that it is covered from then on.
