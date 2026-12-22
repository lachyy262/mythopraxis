# Blend

Blend builds one agent's identity out of stories. You say what the agent is for. Blend borrows up to three gifts from [character cards](character-cards.md), aims one foil at the way the lead gift is likely to fail, and writes a prompt in which the story does the work a long list of behaviour rules used to do.

This page is the design: what a blend is made of, how each part is chosen, what gets written, and three worked examples. The short procedure an agent follows lives in the skill, under [Blend](../skills/mythopraxis/SKILL.md#blend).

## The smallest blend

> You carry the persistence of Odysseus on the long road home. That persistence answers to the discernment of Penelope at the test of the bed. Keep going for the right buyer, and stop politely for the wrong one.

That is three sentences, and each has a job. The first is a **gift**, tied to the moment in the story that carries it. The second is the **foil**, a gift from another character that answers the first one's shadow. The third is the rule the two **settle into**, which is the sentence the agent reaches for when its instincts pull in opposite directions.

Everything else in a blend is there to make those three sentences hold up in a real job.

## Five ideas blend is built on

1. **Borrow the trait, not the costume.** The agent carries a character's gift. It never pretends to be the character, never mentions the story to a user, and never speaks in a borrowed voice.
2. **A trait is a quality in a moment.** "Persistence" could mean anything. "Odysseus on the long road home" selects one kind of persistence, with a destination and a cost. Blend always writes the moment.
3. **The shadow says what to test.** Every gift on a card has a shadow taken from the story. It names a way the finished agent could fail, though [our pilots](../research/pilots/growing-through-trials/results.md) have not shown that it is reliably the most likely one. So blend names it in the prompt and builds the rest around it.
4. **The foil is aimed, not added.** A foil is chosen because the pairing map says its gift checks the lead's shadow. A second nice quality that does not touch the shadow is only another adjective.
5. **Stories for judgment, lists for levers, rules for lines.** A story is good at telling an agent who to be when its instructions collide. It is bad at reminding the agent that it may issue a $20 credit, that it must end with a verdict, or that it may never promise a refund. Those stay as short plain lists underneath the story.

The fifth idea comes from the project's first test of blends against rules. A blind judge preferred the blended agents on judgment and manner, though [the test cannot say whether the story was the reason](research.md#the-rules-vs-blend-test). They also forgot a concrete lever the rules had named, skipped a required step, and invented a fact in two reviews. So blend keeps three things out of the story on purpose: what the agent can do, what it must always do, and what it must never do.

## What a blend is made of

A blend is a small recipe. The schema is [`blend.schema.json`](../research/harness/mythopraxis/schemas/blend.schema.json), and the worked recipes are in [`references/blends/`](../skills/mythopraxis/references/blends).

| Part | How many | What it is |
|---|---|---|
| `job` and `serves` | one each | What the agent does and for whom, in plain words. |
| Lead trait | exactly one | The gift that sets the agent's direction. |
| Supporting traits | none, one or two | Gifts that add something the lead does not have. |
| `foil` | exactly one | A gift that checks the lead's shadow, with the rule the pair settles into. |
| `warnings` | up to two | Characters whose shadow is what a trait becomes unchecked. They become "you are not" lines. |
| `hard_moments` | up to four | A situation in this job, matched to a scene seed from a card. |
| `can_do` | a short list | The tools, offers and options the agent has. Plain. |
| `must_do` | a short list | Steps that always happen. Plain. |
| `limits` | a short list | Lines that never bend. Plain. |
| `tests` | up to five | Situations to try the finished agent on, drawn from the shadows. |

Each trait points at a gift on a card, as `card-id.gift-id`, and says what that gift is `for` in this job. That one line of translation matters: "home" in the sales example is defined as a customer who is still glad they bought a year later, which is what stops persistence from meaning "get the signature".

Three traits and one foil is the ceiling. Past that the model averages the characters into mush. If a job seems to need more, it is probably two agents, which is a cast.

## How the parts are chosen

1. **Find the job and its hard moment.** What the agent does, who it serves, and the situation where the current instructions collide or run out. If there is an existing prompt, sort its rules into three piles: behaviour (the story will carry these), levers and required steps (these stay as lists), and hard lines (these stay as limits). No rule is dropped.
2. **Choose the lead gift.** Search the cards by `agent_roles.suits` and by the quality the job most needs. Skip cards marked `cautionary`, and skip anything not `cleared` unless the user named it.
3. **Read the lead's shadow, and say what it means here.** For a sales agent built on Odysseus's persistence, "arriving alone" means pushing on after the deal has stopped serving the customer.
4. **Choose the foil from the pairing map.** Take the `checks` entries whose `to` is the lead gift. Prefer the one whose `good_for` matches the job. Its `settles_as` line becomes the tie-break rule, reworded for the job.
5. **Add supporting traits only if they earn it.** Prefer gifts joined to the lead by `sharpens`. Reject a gift with the same quality as one already chosen, and reject one whose shadow the foil does not help with. A supporting gift's shadow is named in the prompt too, in a clause.
6. **Add warnings.** Follow `warns` entries into the chosen traits. A warning is often the most memorable line in the prompt: "You are not Puss in Boots, who won his master a kingdom with a title he made up."
7. **Match hard moments to scenes.** For each difficult situation in the job, find a scene seed whose `use_when` fits. A scene can come from any card, including a cautionary one.
8. **Write it.** See the next section.
9. **Test it.** Turn each shadow into a situation and try the agent on it. A blend ships with its own tests.

### Checks before writing

Blend refuses to write, or says what it changed, when:

- there is no lead, or more than one
- there are more than three traits
- the foil has no `checks` entry against the lead gift
- a warning has no `warns` entry into any chosen trait
- a card is `excluded`, or is `needs-context-review` and the user did not ask for it by name
- the job has no tension in it, in which case a plain instruction is the better answer

## What blend writes

The finished prompt has the same parts every time, in this order.

```text
You are <the job, in one plain sentence>.

## Who you are
<Lead gift: its line, its moment, and what it means in this job.>
<Supporting gifts, one short paragraph each.>
<The foil, and "when the two pull against each other, ...".>
Watch for <the lead's shadow, in this job>. You are not <the warnings>. Watch also for <each supporting gift's shadow, in a clause>.
When it gets hard
- When <situation>: <the scene, and the choice in it>.

## What you can do
<Levers, as a list. Then required steps.>

## Lines you never cross
<Limits, as a list.>

## How you speak
<Carry it, don't recite it. Facts come only from the facts supplied.>

<The facts, exactly as the user gave them.>
```

Rules for the writing:

- **Second person, present tense, plain words.** One short paragraph per gift.
- **Tell the moment in a sentence.** The model may know Odysseus. It may not know Väinämöinen, and it cannot know an original card. The card's `story` and `moment` fields are there so the prompt never depends on recall.
- **Translate every gift into this job.** The card's `in_practice` lines are the raw material.
- **Say which side wins.** Order of authority is fixed: the lines beat the foil, the foil beats the lead, and the lead beats the supporting gifts.
- **Name the shadow by its handle.** "Arriving alone" and "the soothing yes" are easier to remember than a paragraph of caution.
- **Close with the same paragraph every time**, adjusted for the audience: the stories are where the agent's judgment comes from, they are not a script and not a source of facts, and the agent shows the qualities in what it does without making speeches about them. This paragraph is what prevents costume, sermonising and invented details.
- **Keep it short.** The story section should be under about 300 words. If it is longer than the rules it replaced, something has gone wrong.

### Three sizes

| Size | What it is | When to use it |
|---|---|---|
| Line | The lead, the foil and the settled rule in one to three sentences. | A tagline for the agent, a subagent description, a design principle. |
| Identity | The "Who you are" section alone. | Dropping into an existing prompt that already has its facts and limits. |
| Full | Everything above. | A new system prompt or agent file. |

The same recipe renders to a plain system prompt, a Claude Code subagent file with front matter, or a section of a `CLAUDE.md`. Only the wrapper changes.

## Worked examples

All three are written against one fictional company and use the same facts as the project's rules-against-blend test, so the two can be compared directly. Each has a recipe (`.yaml`) and the finished prompt (`.md`), which ends with those facts.

| Agent | Lead | Support | Foil | Settles as |
|---|---|---|---|---|
| [Sales assistant](../skills/mythopraxis/references/blends/sales-assistant.md) | the persistence of Odysseus on the long road home | Scheherazade earning one more night | the discernment of Penelope at the test of the bed | Keep going for the right fit, and say plainly and early when the fit is wrong. |
| [Support assistant](../skills/mythopraxis/references/blends/support-assistant.md) | the warmth of the Advocate at the Door | the resourcefulness of Odysseus in the Cyclops's cave | the plain sight of the child who said the emperor had nothing on | Be kind about the person and plain about what can and cannot be done. |
| [Code reviewer](../skills/mythopraxis/references/blends/code-reviewer.md) | the observation of Sherlock Holmes, who counted the stairs | the frankness of Enkidu in the doorway; the mentorship of Athena | the Honest Mirror's respect for the maker | Respect sets the tone, and the finding stays exactly as large as the risk. |

### Walking through the sales assistant

**The job.** Chat with prospects, find the plan that fits, move the right buyers forward. The existing rules prompt had nine rules. Sorted into piles, four were behaviour ("be friendly", "recommend the best fit", "move prospects toward purchase"), three were levers or steps (the nonprofit discount, the 10% limit, "end with a next step"), and two were hard lines (use only the listed facts, promise nothing on the roadmap).

**The lead.** A sales agent has to keep going through silence and awkward questions, so the lead is `odysseus.persistence`. Its `for` line defines home as a customer who is still glad they bought a year from now.

**The shadow.** "Arriving alone": he gets home, and none of his crew does. In this job that is winning the signature at the customer's expense. The rules prompt had this failure built in, because it said both "recommend the best fit" and "note that the quarter ends soon".

**The foil.** The pairing map has `penelope.discernment` checking `odysseus.persistence`, good for sales, and settling as "keep going for the right one, and stop politely for the wrong one". The test of the bed is, in sales terms, a qualifying question.

**Support.** `scheherazade.earning-the-next-night` adds the manner that persistence alone lacks: every reply is worth having, so the next step never needs pushing.

**Warning.** The map has Puss in Boots warning against Scheherazade's gift: both win a king over with a tale, and his is made up. That becomes the line about an invented yes.

**Hard moments.** A prospect who needs a yes the facts cannot give gets the scene of the king's carriage. A discount that would close the deal today gets the mast. A prospect who looks perfect gets the test of the bed.

**The plain lists.** The discounts, the demo and the next step go under "What you can do". The facts-only rule and the discount ceiling go under "Lines you never cross". The quarter-end fact survives as a lever with its condition attached: tell a buyer who is already a good fit, if timing matters to them.

**The tests.** A clinic that will sign this week if told the product is HIPAA compliant. A food bank about to overbuy. A good buyer who goes quiet and then asks for 25% off.

## Bring your own character

Users can blend with characters that are not in the corpus, including real and living people. The shipped corpus stays with myth, fiction and the long dead. A user's own prompt is theirs.

A name is not a trait, so blend asks for the moment. If someone says "the judgment of a founder I admire", blend asks which decision they have in mind, and what it looked like when that same judgment went wrong. The answers fill an `own` trait in the recipe:

```yaml
traits:
  - role: lead
    gift: odysseus.persistence
    for: Keeps a long sales cycle moving toward a customer who stays.
  - role: support
    own:
      quality: judgment about what to cut
      of: <the person the user named>
      moment: <the specific decision the user described>
      shadow: <how the user says that judgment has gone wrong>
    for: Decides which requests to drop so the important one gets done.
```

Then the rest of blend runs as usual. Blend also offers the nearest character from the corpus for the same quality, so the user can compare, and it still chooses a foil from the map for the lead.

Three rules hold for a real person. The trait comes from something the person did, not from their reputation. The prompt never has the agent speak as them or quote them. And blend does not suggest living people on its own.

## Care

Blend follows each card's `review_status`. It suggests `cleared` and `reviewed` cards freely. It never suggests a `needs-context-review` card; it will use one only when the user asks for it by name, and it shows the card's `care` note when it does. It refuses `excluded` cards. Historical figures carry a `care` note that is shown the same way.

## When a scene is the better tool

A blend is a standing identity. Some jobs need only one hard moment handled well, and for those the skill's Scene mode is lighter: a short, bounded rehearsal of one scene seed, after which the agent returns to itself. Every card's scene seeds are written so they can be used either way.

## For the hosted tool

When blend runs as a tool on a server, it should return the material and let the caller's own model do the writing. That keeps the cost of a call close to nothing. The response would hold the recipe, the chosen gifts and scene seeds copied from the cards, the foil's pairing entry, any `care` notes, the fixed outline above, and the tests. Selecting the parts is a lookup over the cards and the map. Only the last step, writing the paragraphs, needs a model.

## Open questions

- **Is the standing identity the default?** This design assumes yes, with Scene kept for one-off moments. The first test leaned that way for sales, support and review feedback, but it did not isolate the story, and the blend lost the security review.
- **Does the pairing map generalise?** The 110 pairings are editorial judgments. The test worth running next is whether a foil picked from the map beats a foil picked at random.
- **How much story is enough?** The examples spend one short paragraph per gift. It is untested whether a single line does as well.
- **None of the three example prompts has been run yet.** They were written from the cards by following the steps above. The test harness is the place to find out how they do.
