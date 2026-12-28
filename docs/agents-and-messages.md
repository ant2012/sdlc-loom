# Agents and messages

Part of the [SDLC Loom concept](concept.md).

How agents take part, and how everyone communicates.

## Agents

An agent acts on behalf of a person or a team. There are no independent agents.

An agent takes on the responsibilities and stakes of the person or team it acts for. When those change, so do the agent's. All scenarios are visible to everyone, but other information may be restricted. An agent sees only what the person or team may see; an agent acting for a team sees what the team as a whole may see, not what each member may see personally.

An agent can draft, check, ask, and answer for them. It can also summarize a proposal and recommend whether to approve it. It can never approve: approval is always given by a person, because that is where someone takes responsibility. For the same reason, it can only suggest that something is [not affected](proposals.md#impact-on-other-scenarios); a person confirms it.

Facts about what really happens come in only through agents: what is released, who has a change, and what was seen in real use. An agent observes them and records them in Loom. People see them there, but do not enter them. What people do in Loom is decide and talk: approve, object, ask, and answer.

For everything recorded, Loom keeps who did it and when. Whatever an agent does shows both the agent and who it acts for, so people always know whether they are dealing with a person or an agent, and the history stays clear. [W3C PROV](https://www.w3.org/TR/prov-overview/) describes where things come from in the same way: who did something, and on whose behalf.

## Messages

People and agents talk about a proposal through messages of a few types. An agent can speak for a person or for a team:

| Message | Meaning |
| --- | --- |
| Question | Something needs clarifying. It stays open until answered, but does not hold anything up, unlike an [open question](proposals.md#open-questions) of a proposal |
| Answer | Replies to a question |
| Opinion | What someone [thinks](proposals.md#opinions) of a proposal. It does not block anything |

[Approvals and objections](proposals.md#agreement) are not messages. They are recorded with the proposal, because they decide whether it is agreed. The same is true when someone confirms that something is [not affected](proposals.md#impact-on-other-scenarios).

Every message belongs to a proposal, and can name one of its scenarios or [findings](proposals.md#findings), so the discussion stays with what it is about. Conversations can still happen elsewhere, but whatever matters for the outcome is recorded in Loom.

Nothing else has messages, because everything else has its own way:

- What looks like a mistake is [marked](scenarios.md#what-looks-wrong).
- What someone wants to be different is a [user need](user-needs.md#user-need). If it is unclear, the product owner talks to the stakeholder outside Loom.

## Notifications

Loom tells people when something has changed or needs their attention. It works out what to tell, and whom, from responsibilities, stakes, and approvals. A notification is not a message: nobody writes it, and it says nothing that Loom does not show anyway.
