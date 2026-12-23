# People and agents

Part of the [SDLC Loom concept](concept.md).

## Teams and responsibility

A team is just a group of people. There are two types of team, dev and business ops, described in [Business processes](business-processes.md#dev-and-business-ops-teams). The basic link is between a person and anything in the model: a product, a business process, a scenario, a decision, a system, a module, or a contract. A team can hold the same link.

A team's responsibility is the default for its members. Within the team, each person's responsibility can be adjusted: added, narrowed, or removed. Only these differences need to be recorded.

```mermaid
flowchart LR
    H[Person] -->|member of| T[Team]
    L[Team lead] -->|approves for| T
    T -->|default responsibility| X[Anything in the model]
    H -->|personal adjustment| X
```

When someone joins a team, they get its defaults. When they leave, their defaults and adjustments end. Approvals they have already given still count; approvals still missing and objections still open move to whoever takes over.

If a team lead or product owner leaves, their delegations end too, and nobody can approve in their place until a successor is named. Approvals already given by a delegate still count. If a delegate leaves, approval returns to whoever delegated it.

One person can hold different responsibilities for different things. A role is what someone does for a particular thing, not a job title. Product owner and team lead are simply the people who approve for a given product, business process, or team, whatever the company calls them.

## Kinds of links

Each link says what kind it is:

| Kind | Meaning |
| --- | --- |
| Approves | A proposal cannot be agreed without them |
| Delivers | They make what the scenario says happen: dev teams through software, business ops teams through their work |
| Has a stake | They depend on a business process or answer for its result. They are notified and can record user needs, but do not approve because of this link. See [Stakeholder](business-processes.md#stakeholder) |

These are fixed, because Loom's rules depend on them. Companies can add their own kinds, which Loom only displays.

Being asked for an opinion does not create a link. See [Opinions](proposals.md#opinions).

## Approval

Approving is the exception to team defaults: when a team's approval is needed, the team lead gives it, not every member.

Team leads and product owners can delegate approval for a particular thing to someone else. That person's approval then counts as theirs. Whoever delegates stays accountable and can take the delegation back at any time.

Which approvals a proposal needs is described in [Who approves what](proposals.md#who-approves-what).

Loom uses these links to find the people a proposal affects and notifies them, so its author does not have to know whom to ask.

## Gaps

Loom points out every product, business process, system, module, scenario, or anything else in the model that nobody is responsible for, including manual steps that nobody carries out. Having a stake in something does not count as being responsible for it.

- If nobody can approve something, a proposal that touches it cannot be agreed until someone is named.
- Personal adjustments do not reduce what the team is responsible for. If they leave part of it with no one, Loom shows the team lead a gap inside the team. This does not block proposals, because the team lead can still approve.

## Messages

People, teams, agents, and Loom communicate through messages of a few types:

| Message | Meaning |
| --- | --- |
| Question | Something needs clarifying. It stays open until answered |
| Answer | Replies to a question, or states that something is [not affected](proposals.md#impact-on-other-scenarios) |
| Opinion | What someone [thinks](proposals.md#opinions) of a proposal. It does not block anything |
| Approval | Someone whose approval is needed agrees |
| Objection | Someone whose approval is needed does not agree, and why. It holds up the proposal |
| Notification | Something has changed or needs attention. Sent by Loom |

Every message belongs to something in the model, such as a proposal, a scenario, or a user need, so the discussion stays with what it is about. Conversations can still happen elsewhere, but whatever matters for the outcome is recorded in Loom.

## Agents

An agent acts on behalf of a person or a team. There are no independent agents.

An agent takes on the links of the person or team it acts for. It follows what they are responsible for, and when their responsibility changes, so does the agent's. All scenarios are visible to everyone, but other information may be restricted. An agent sees only what the person or team may see; an agent acting for a team sees what the team as a whole may see, not what each member may see personally.

An agent can draft, check, ask, and answer for them. It can also summarize a proposal and recommend whether to approve it. It can never approve: approval is always given by a person, because that is where someone takes responsibility. For the same reason, it can only suggest that something is [not affected](proposals.md#impact-on-other-scenarios); a person confirms it.

Whatever an agent does shows both the agent and who it acts for, so people always know whether they are dealing with a person or an agent, and the history stays clear.
