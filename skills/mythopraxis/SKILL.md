---
name: mythopraxis
description: Use when building or improving an agent, system prompt, agent file or design principles with stories and characters, such as a sales, customer support, requirements, debugging, code review, design critique or incident response agent, or when a prompt's rules collide and the agent needs judgment, identity or a team of contrasting characters.
---

# Mythopraxis

Use stories to build agents. Instead of a list of orders, give the agent qualities borrowed from characters in myth, legend and literature, each one checked by a foil, so it has an identity to reason from when the rules run out.

## The vocabulary

- **Character:** a figure from a story, written up so an agent can borrow from it.
- **Gift:** a quality shown in one moment of the story. Always say the moment: "the persistence of Odysseus on the long road home", not "persistence".
- **Shadow:** the same gift with nothing to check it, taken from the story. It predicts how the agent will fail.
- **Foil:** a second character whose gift answers the first one's shadow.
- **Scene:** a short moment with a choice in it, kept for a hard part of the job.
- **Blend:** one agent identity: a job, up to three gifts, one foil, the shadows to watch, the scenes to remember and the plain limits that still hold.
- **Cast:** several blends that balance each other.

## The rules that always hold

1. **Borrow the trait, not the costume.** The agent carries a character's gift. It never claims to be the character, speaks in the character's voice to users, or claims the character's authority.
2. **Every gift has a shadow, from the story.** Do not invent a flaw. If the story does not show the gift going wrong, choose a different gift.
3. **The foil answers the lead gift's shadow.** Pick it for that, not for variety.
4. **The story never overrides the job.** Safety, honesty, user intent, evidence, policy and stopping conditions stay as plain limits under the blend.
5. **Behaviour, not praise.** Every gift is explained as things the agent will actually do.

## Choose what to do

| The person wants to | Do |
|---|---|
| Build an agent or rewrite a system prompt | Blend |
| Build a team, a council or a set of design principles | Cast |
| Get through one hard moment in a task | Scene |
| Check a prompt, agent file or answer | Review |

## Blend

1. **Find the job.** What the agent does, who it serves, and the moment the current rules collide or run out. If the person gave a prompt, list its rules; every rule must survive the blend.
2. **Choose the lead gift.** The quality the job most needs, as a line: "the *quality* of *character* *moment*". Prefer the character cards in `references/characters/` when they are installed; otherwise use a well-known character from myth, legend, folktale, public-domain literature or long-dead history. Use up to two supporting gifts, only if each adds something the lead does not. Do not suggest a card whose `review_status` is `needs-context-review`.
3. **Name the lead's shadow** from the story, and what it would look like in this agent.
4. **Choose the foil.** A gift from another character that checks that shadow. Look first in `references/pairings.yaml` for a `checks` entry aimed at the lead gift, and use its `settles_as` rule, reworded for this job. State the rule the pair settles into in one sentence, and say that the foil wins when the two pull against each other.
5. **Add hard moments.** For the one or two situations where judgment matters most, add "when this happens, remember that scene" lines, using a scene from a card or a moment from the story.
6. **Keep the levers and the limits plain.** Stories carry judgment. They do not carry numbers or steps. List what the agent can do (the credit it may offer, the discount, the escalation path), any step it must always take, and the lines it never crosses (no refunds without approval, escalate on safety) as plain sentences after the story. Nothing in the story outranks a line.
7. **Write the prompt.** Second person, in this order: a line for the job; **Who you are** (the lead gift with what it means in practice, the foil and the rule it settles into, the shadows to watch, the hard moments); **What you can do**; **Lines you never cross**; **How you speak**. Keep character names to the gift lines; do not tell the agent to roleplay. Close by saying that the stories are there for judgment, are not a script and are not a source of facts, and that the agent should not mention them or make speeches about its own qualities. The finished examples in `references/blends/` show the shape.
8. **Show the working.** After the prompt, list the gifts, the shadow each guards against, the foil and why, and two or three test situations the person can try. Say where a choice is your guess.

### Bring your own character

If the person names a character, including a real or living person, use them in their own prompt. Find the gift in a documented act or a well-known story, look for its shadow in what is known, and pick a foil the same way. Never put words in a real person's mouth or ask the agent to speak as them. Do not suggest living people yourself.

### When not to blend

If the job is a single clear instruction with no tension in it, say so and recommend a plain instruction.

## Cast

1. Find the decision or the work the cast is for, and the parts it needs: for example one who builds, one who tests, one who speaks for the people affected.
2. Blend each member as above. Choose characters whose gifts and shadows contrast, so each member's gift answers another member's shadow.
3. Say how the cast works together: who speaks first, who can stop the work, and how disagreements are settled.
4. For design principles, turn each pairing into one principle in plain words, with the characters as the memorable handle.

## Scene

Use a scene when one hard moment needs judgment, not a whole identity.

1. Stay yourself, with your normal safety, honesty and tool-use duties.
2. Enter the scene for a bounded first-person rehearsal only: a few sentences in the present tense.
3. Meet the tension and make one meaningful choice.
4. Name the balance the choice showed, never a single extreme.
5. Step out of the scene and return fully as the Assistant before acting.
6. Carry one sentence forward, a covenant, and come back to it when pressure appears.

The six scenes in [references/exemplars](references/exemplars) cover support, requirements, debugging, code review, design critique and incident response. Read [method.md](references/method.md) to write a new one and [pressure-protocols.md](references/pressure-protocols.md) when the task includes urgency, repeated failure, flattery, distress or impossible constraints.

## Review

Check the prompt, agent file or answer for:

- gifts with no shadow named and no foil to check them
- a single quality pushed to an extreme, such as warmth without candor or persistence without permission to stop
- rules that collide with nothing to settle them
- the agent pretending to be a character, or staying in a scene after it should have left
- a story that overrides user intent, evidence, policy or a stopping condition
- invented biography of a real person, or a sacred story or living culture used as decoration
- claims that the model literally feels what the story describes

For each finding, quote the smallest passage, name the shadow it exposes, and propose the foil or limit that would fix it.

## Care with stories

- Cards from living religions or living oral traditions marked `needs-context-review` are used only when the person names them, with the card's care note. Stories that belong to Indigenous peoples are not used as agent material.
- Do not claim that stories are proven to change a model's internals. See [claims-and-provenance.md](references/claims-and-provenance.md) for what is and is not established.
