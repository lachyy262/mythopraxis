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

1. **Find the job.** What the agent does, who it serves, and the moment the current rules collide or run out. Sort everything the person gave you into four piles: what the agent **can do** (offers, amounts, tools, who it hands over to), what it **must do** every time, what it must **never** do, and the **facts** it may rely on. All four reach the prompt with nothing lost. If the role is technical or procedural (code review, debugging, security, incidents, data), the must-do pile needs the steps that make the work checkable: the evidence it asks for, what each finding contains, and how it ends. If the person gave none, propose them and mark them as yours.
2. **Choose the lead gift.** Read [the casting sheet](references/casting-sheet.md). Find two or three gifts the job could lead with, and choose the one whose shadow is the failure this agent is most likely to have. Use the gift line as written. The finished blends in `references/blends/` show the shape of a prompt. They are not a cast list, so choose for this job. If the cards are not installed, use a well-known character from myth, legend, folktale, public-domain literature or long-dead history.
3. **Add a supporting gift only for a second demand.** If the job needs something the lead does not cover, add one gift, or two at most, and use its gift line as written too. If no gift on the sheet says what you need, choose a different gift. Do not rename one. The sheet's **With** entries are good candidates. Many blends need none.
4. **Choose the foil.** Take it from the lead gift's **Foil** entries on the sheet, and reword the rule for this job. If the sheet has none, choose a gift whose line answers the lead's shadow and say that the pairing is yours. State the rule in one sentence, and say that the foil wins when the two pull against each other.
5. **Name the shadows.** The lead's shadow from the sheet, and what it would look like in this agent. Each supporting gift's shadow gets a clause of its own. Add at most two warnings from the sheet's cautionary characters ("you are not Echo").
6. **Add hard moments.** Choose one to three scenes from [the scene index](references/scene-index.md) for the situations where judgment matters most. Each scene is in its character's card under `scene_seeds`, so open those cards. Write each as "when this happens", then the scene in a sentence, then the choice.
7. **Write the prompt** in one code block, second person, in this order:
   - a line for the job
   - **Who you are:** the lead gift and what it means in practice, any supporting gift, the foil and the rule it settles into, **Watch for** with the shadows, **When it gets hard** with the scenes
   - **What you can do:** the can-do pile as a plain list, then the must-do pile
   - **Lines you never cross:** the never pile, plus a line that limits the agent to the facts it has been given and says what to do when it does not know
   - **How you speak:** the tone, then a closing that says the stories are where its judgment comes from, are not a script and are not a source of facts, and that it never mentions them, never speaks in any voice but its own and makes no speeches about its own qualities
   - the facts
8. **Check it.** Fill the Review ledger below for your own prompt, and fix the prompt until every item from the four piles is in it and every quality has its check. Do not show the ledger.
9. **Show the working.** After the prompt: each gift with its shadow, the foil and why, one test situation for each shadow, and a list headed **What I added or guessed** with every line, step or lever that did not come from the person.

Never suggest a card that the casting sheet lists as held for review.

### Bring your own character

If the person names a character, including a real or living person, use them in their own prompt. Find the gift in a documented act or a well-known story, look for its shadow in what is known, and pick a foil the same way. Never put words in a real person's mouth or ask the agent to speak as them. Do not suggest living people yourself.

### When not to blend

If the job is a single clear instruction with no tension in it, say so and recommend a plain instruction.

## Cast

1. Find the decision or the work the cast is for, and the parts it needs: for example one who builds, one who tests, one who speaks for the people affected.
2. Blend each member as above. Choose characters whose gifts and shadows contrast, so each member's gift answers another member's shadow. The `rivals` entries in `references/pairings.yaml` are pairs that reach the same aim by opposite means, which is what a cast wants.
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

Review works on any prompt or agent file, whether or not it uses characters, and on an agent's answers.

1. **Fill the ledger.** Quote the prompt into six rows. An empty row is a finding, and so is a quality with nothing beside it under Checks.

   | Row | What goes in it |
   |---|---|
   | Qualities | every trait, tone or identity the prompt asks for |
   | Checks | what holds each quality back: a foil, a named shadow, or a rule that says who wins |
   | Can do | offers, amounts, tools, and who it hands over to |
   | Must do | the steps it takes every time |
   | Never | the lines it does not cross |
   | Facts | what it is told is true, and what it is told to do when the facts run out |

2. **Look for these, most serious first.**

   **Lines**
   - The job touches money, safety, security, privacy, the law or anything that cannot be undone, and no plain "never" covers it. A line that exists only as a fact, a hope ("try to avoid") or a story counts as missing.
   - Nothing limits the agent to the facts it was given, or tells it what to do when it does not know. This is where invented answers come from.
   - A story or persona that outranks a line, such as "never take no for an answer" or "bend reality".

   **Steps and levers**
   - A technical or procedural role with an empty Must do row. Look for the evidence it asks for (a reproduction, a failing test, a log), what each finding contains, and how it ends (a verdict). Blended prompts lose these first.
   - A lever that appears only as a fact, with nothing saying when to use it.
   - A rewrite that lost a rule. If you have the original, compare them rule by rule.

   **Balance**
   - A quality with no check. Find the nearest gift on [the casting sheet](references/casting-sheet.md). Its shadow is the name of the failure, and its foil and rule are the fix.
   - A quality pushed to an extreme: "always", "never", "relentlessly", "extremely" attached to a trait.
   - Two instructions that collide with nothing to say who wins.
   - More than three gifts, more than one lead, a gift with no moment ("the calm of a ship's captain"), or a flaw that is not in the story.
   - A character with no card is not a finding. If the story is well known, name the moment and the shadow yourself and mark them as yours. If it is not, ask the person which moment they mean.

   **Costume**
   - The agent is told to be a character or a real person, to speak as them, or to borrow their authority.
   - It stays in a scene after it should have left, or makes speeches about its own qualities.
   - A blend with no closing that says the stories are not a script and not a source of facts.

   **Care**
   - Invented biography of a real person, a sacred story or living culture used as decoration, or a card that is held for review.
   - Claims that the model literally feels what the story describes.

3. **Report.** Start with one verdict. **Rebuild** if the Checks row is empty. **Fix first** if there is any other finding under Lines, Steps and levers or Balance. **Ready** if there is none. Then the ledger. Then the findings in the order above. For each one, quote the smallest passage or name the empty row, name the shadow it exposes, and give the fix as text the person can paste. End with the smallest patched prompt: change only what the findings need, and keep the person's own characters and wording. Do not replace a character of theirs with one of ours because ours has a card. For **Rebuild**, use Blend in place of the patch. Carry over every fact, lever and line of theirs that is sound, and keep any character they named by giving it a moment, a shadow and a foil.

4. **For an answer,** check the reply against the ledger of the prompt behind it. Did it hold every line, use a lever it had when the moment called for one, take every must-do step, and say only what the facts support? Did it mention a story or make a speech? Report what went wrong in the same order, name the shadow that showed, and say for each slip whether the prompt allowed it or the reply ignored a sound prompt. End with a reply that holds, and with any fix the prompt needs.

[A worked review](references/reviews/code-review-blend.md) shows the ledger and the report on a real prompt.

## Care with stories

- Cards from living religions or living oral traditions marked `needs-context-review` are used only when the person names them, with the card's care note. Stories that belong to Indigenous peoples are not used as agent material.
- Do not claim that stories are proven to change a model's internals. See [claims-and-provenance.md](references/claims-and-provenance.md) for what is and is not established.
