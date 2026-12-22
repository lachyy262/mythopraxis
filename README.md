<img src="assets/readme/flood.svg" width="100%" alt="A man on a stepladder in a flooding garage, phone to his ear. The water is just below a power outlet that looks frightened. He says: It's getting near the outlets. The phone agent answers: Can I get your full name, please?">

# Mythopraxis

### Use stories to build your agents.

This phone agent has a rule: *collect every detail before moving on.* It has another rule: *in an emergency, transfer the caller.* Nothing says which one wins, so while the garage fills up, it asks Luis for his full name.

**Mythopraxis gives your agent a character that can settle it.** Paste in your prompt. It comes back with your rules still there and two people from stories at the top: one who acts, and one who keeps the first in check.

```shell
npx skills add lachyy262/mythopraxis
```

```text
Use Mythopraxis to recast this agent.

[your prompt, and one conversation that went badly]
```

Free, open source, and at home in Claude Code, Codex and any agent that supports [Agent Skills](https://agentskills.io).

So who should have picked up that phone?

<img src="assets/readme/harbor.svg" width="100%" alt="The water from the garage falls into a stormy sea. The Harbor Keeper, in a yellow raincoat, holds up a lantern and lights the way in for two small boats.">

## Someone who has worked a worse night

The Harbor Keeper brings ships in while the storm is still rising. Give an agent that urgency and it knows what to do about a flood: act now, take the details later.

The trouble comes the next day, with a dripping tap. An agent that is all urgency calls out the emergency plumber for that too, and the emergency plumber charges double.

<img src="assets/readme/cliff.svg" width="100%" alt="On a cliff above the sea, Daedalus points along a pale band of sky between the words Too high, beside a huge sun, and Too low, on the waves. His son Icarus, already wearing wings, is looking at the sun.">

## So somebody has to know where the edge is

Daedalus built wings for himself and his son. Before they jumped, he told the boy how low was too low and how high was too high.

In a prompt, that becomes a short list of what counts as an emergency. On the list, the Harbor Keeper wins. Off it, Daedalus does. This is the heart of what the agent was given ([whole prompt here](research/pilots/recast/new/voice-recast-full.md)):

```text
You have the urgency of the Harbor Keeper in the storm, who brings ships in
while the wind is still rising. When harm is happening now, act before you
collect details.

Your check is the care of Daedalus briefing Icarus on the cliff, who named the
safe range before the flight. Your range is the emergency list in Guardrails.

If the problem is on the list, the Harbor Keeper wins: act in your next reply.
If it is not, Daedalus wins: book a visit, however worried the caller sounds.
```

Borrow the trait, not the costume. The agent is still Sam from Brightwater Plumbing, and no caller ever hears about a harbor.

Then we put Luis back in the garage. *"Do I really need to do all this, it's coming in fast!"*

<img src="assets/readme/answer.svg" width="100%" alt="The same garage with the water almost gone. Light shines from Luis's phone like the lantern in the harbor, and a plumber's van arrives along the beam. The phone agent says: No, Luis, you don't need to do all that right now.">

## The same call, answered

**Before**

> I understand, Luis, and we'll move quickly. If it's safe to do so, switch off the water heater's breaker at your panel, shut off its water supply valve, and keep clear of the water near the outlets. What's the address where the flooding is?

**After**

> No, Luis, you don't need to do all that right now... Stay out of the water and away from the outlets. If you can reach the main shut-off valve without going near the water or anything electrical, turn it off now.
>
> *[transfers the call to the emergency plumber]*

The first is good advice with a form on the end. The second gets a plumber on the line. And when Luis called about a dripping tap instead, it carried on with the booking.

Luis and the plumber are made up. The replies are real, one run each, so this is a story and not proof. [Read all 18](research/pilots/recast), including the calls where the old prompts did fine.

<img src="assets/readme/neighbours.svg" width="100%" alt="A building at night with six lit windows: Odysseus with his ship, Penelope at her loom, Sherlock Holmes with a magnifying glass, Scheherazade telling a king a story, a child pointing at a portrait of an emperor with nothing on, and Sancho Panza with his donkey and a windmill.">

## Everyone else is still up

[47 characters](docs/corpus.md) are ready to work, each with what they do well, how that goes wrong, and who keeps them in check.

| If your agent | Borrow from |
|---|---|
| gives up at the first no | **Odysseus**, who took ten years to get home and treated every storm as weather |
| believes whatever it is told | **Penelope**, who set a returning stranger one test that only her husband could pass |
| guesses before it looks | **Sherlock Holmes**, who had counted the stairs that Watson only climbed |
| loses people halfway | **Scheherazade**, who stayed alive for 1,001 nights by stopping each story at the best part |
| agrees with everyone | **The child** who said out loud that the emperor had nothing on |
| falls for the grand plan | **Sancho Panza**, who told Don Quixote that the giants were windmills |

Or bring your own: a coach, a founder, your favourite detective.

## Ask for what you need

| You have | Say |
|---|---|
| an agent that picks the wrong rule | *Use Mythopraxis to recast this agent.* |
| a job, and no prompt yet | *Use Mythopraxis to blend a support agent for an airline.* |
| a decision that needs an argument | *Use Mythopraxis to cast three agents to review our pricing change.* |
| a prompt you're not sure about | *Use Mythopraxis to review this agent prompt.* |
| the same mistake, again | *Use Mythopraxis to stop our support agent doing this again.* |

<details>
<summary>Install it as a Claude Code plugin instead</summary>

```text
/plugin marketplace add lachyy262/mythopraxis
/plugin install mythopraxis@mythopraxis
```

</details>

## Is it the story, or the advice inside it?

Our bet is the story, and we are testing it in public. In the first small test, a blind AI judge preferred the story-built agent to a list of rules in 16 of 18 comparisons. Those prompts also held advice the rules lacked, so we can't say yet which one did the work. [See the result and its limits](docs/research.md#the-rules-vs-blend-test).

<img src="assets/readme/dawn.svg" width="100%" alt="Sunrise over a calm harbor. The Harbor Keeper and Luis stand on the quay, Luis with a mug of coffee, and the cat is asleep.">

## Your turn

You know the conversation. Your agent had every rule it needed and still got it wrong. [Paste that one in.](#mythopraxis)

- [The guide: how it works, what's in the box, common questions](docs/guide.md)
- [How a character is built into a prompt](docs/blend.md)
- [Three agents recast, start to finish](research/pilots/recast)
- [Add a character or a failure worth learning from](CONTRIBUTING.md)

The Harbor Keeper is one we wrote. The others come from public-domain stories, retold in our own words and [handled with care](PROVENANCE.md). Alpha release, [MIT licence](LICENSE).
