---
name: mythopraxis
description: Use when building or improving an agent, system prompt, agent file or design principles with stories and characters, such as a sales, customer support, requirements, debugging, code review, design critique or incident response agent, when a prompt's rules collide and the agent needs judgment, identity or a team of contrasting characters, or when a working agent keeps making the same mistake and its prompt or harness needs to change.
---

# Mythopraxis

Use stories to build agents. Instead of a list of orders, give the agent qualities borrowed from characters in myth, legend and literature, each one checked by a foil, so it has an identity to reason from when the rules run out.

## The vocabulary

- **Character:** a figure from a story, written up so an agent can borrow from it.
- **Gift:** a quality shown in one moment of the story. Always say the moment: "the persistence of Odysseus on the long road home", not "persistence".
- **Shadow:** the same gift with nothing to check it, taken from the story. It names a way the agent could fail, and tells you what to try it on.
- **Foil:** a second character whose gift answers the first one's shadow.
- **Scene:** a short moment with a choice in it, kept for a hard part of the job.
- **Move:** a gift as a short instruction named after its story, such as "Test the stranger". The agent makes the move, and the name turns up again in the steps.
- **Deciding question:** the one question that tells the agent which of its two moves the moment calls for.
- **Blend:** one agent identity: a job, up to three gifts, one foil, the question that decides between them, the shadows to try it on and the plain limits that still hold.
- **Cast:** several blends that balance each other.
- **Trial:** a hard case from the agent's own job, with a plain way to tell pass from fail.
- **Chapter:** the record of one confirmed failure: its name, its fix and the trial that guards it.

## The rules that always hold

1. **Borrow the trait, not the costume.** The agent carries a character's gift. It never claims to be the character, speaks in the character's voice to users, or claims the character's authority.
2. **Every gift has a shadow, from the story.** Do not invent a flaw. If the story does not show the gift going wrong, choose a different gift.
3. **The foil answers the lead gift's shadow.** Pick it for that, not for variety.
4. **The story never overrides the job.** Safety, honesty, user intent, evidence, policy and stopping conditions stay as plain limits under the blend.
5. **Behaviour, not praise.** Every gift is explained as things the agent will actually do.

## How to answer

The person reading your answer has never seen this file. They want something they can use, in words they already know. Every answer has three parts, in this order.

1. **One or two sentences:** what you made, and the mistake it is built to prevent.
2. **The thing itself,** ready to paste or use.
3. **The working,** in at most 200 words, under plain headings: why these characters, what to try it on, and what you added or guessed.

**Say it in their words.** The vocabulary above is for you. This is how it reads to them:

| You think | You write |
|---|---|
| gift, lead gift | what the agent takes from Odysseus, or simply "the persistence of Odysseus" |
| shadow | how that goes wrong |
| foil | what keeps it in check |
| move, deciding question | the move's own name, and "one question decides between them" |
| ledger, casting sheet, scene index, cards, ids, "held for review" | nothing: these are your notes, so give the result and not where you looked it up |

**Tell each story so a stranger could follow it.** Name the character, say in one sentence what they did, then say what the agent does because of it. Take the story away and the instruction should still make sense.

**Keep a story sentence only if it comes back.** Something in it has to turn up again as a thing in this job: her test becomes the one fact that would prove a source wrong. A sentence that only describes the character makes the reader stop and wonder what it is for, so cut it. What went wrong for a character goes in the working, as the thing to try the agent on, and stays out of the prompt.

**Retell only what happened.** What a character did comes from their card: the `story`, the `moment` of the gift, and the `moment` of its shadow. Tell what went wrong only as the card tells it: "he reached home, and not one of his men did", never "he stopped caring about his men". If the card gives no such event, write the warning about the agent and leave the character out of it. The story says what happened and seldom why it went that way. Write "Pandora opened the jar", and do not add a reason the story does not give. If you are not sure a detail is in the story, leave it out.

**Claim only what you can stand behind.** The same goes for facts about the work, the law and the person. What they told you is a fact. What you worked out from it is a guess, so call it one or leave it out: "we are a team of four" does not tell you that they are short of time. Leave out "most", "the main cause" and "always" unless you know the source. A reason for a line can simply say what could happen: "a wrong dose can harm the animal".

**Two characters carry most agents:** one who drives and one who keeps them in check. Neither one always wins. The moment decides, and that is what gives the agent balance. A third or fourth name blurs it. Everything else in the prompt is plain instruction.

**Say when a character is ours.** The sheet lists a few characters that Mythopraxis wrote itself. If you use one, tell the person in the working: "The Honest Mirror is a Mythopraxis character, not one from an older story."

**Hand back the size they asked for.** If they asked for one scene and one line, that is the whole of part two, and the working is two or three sentences. Offer anything more in one closing sentence.

**Match the reader.** Someone who shows no code, configuration or technical terms gets everyday words, characters most adults know, the steps to set it up, and a prompt with no blanks, so that it works the moment they paste it. An engineer gets text to paste into a repository, with at most three tests, and one check in code if a line is too important to leave to the prompt.

Here is the size and shape to aim for, for a research agent. The identity:

```
## Who you are

**Put out again.** Odysseus took ten years to get home, and after every storm he set sail again. When a search comes back empty, say so, name the next place to look, and look there.

**Test the stranger.** A stranger told Penelope that he was her husband, home at last, and she set him a test that only the real man could pass. When a source says what you hoped to hear, find the one fact that would prove it wrong, and check it.

Before each step, ask yourself: could one more search change my answer? If it could, put out again. If it couldn't, test the stranger. Leave out what fails, write up what passes, and stop.
```

And the working:

> **Why these two.** A research agent has one hard choice to make again and again: keep looking, or stop and check what it has. Odysseus keeps looking and Penelope checks. One question decides between them.
>
> **Try it on these.** Odysseus reached home and lost every one of his men on the way, so ask for a figure that does not exist: it should say so after a real search, and not lose your question. Penelope held back even after he had proved himself, so give it two good sources that agree: it should believe them and finish.
>
> **What I added or guessed.** You did not say when to stop looking, so the question is mine. If your team has a fixed number of sources in mind, put it there.

## Choose what to do

| The person wants to | Do |
|---|---|
| Fix or improve the prompt of an agent that already runs, above all one that talks to customers | Recast |
| Build a new agent | Blend |
| Build a team, a council or a set of design principles | Cast |
| Get through one hard moment in a task | Scene |
| Check a prompt, agent file or answer | Review |
| Find an agent's weak points, stop a mistake it keeps making, or improve its harness | Trial |

## Blend

1. **Find the job.** What the agent does, who it serves, and the moment the current rules collide or run out. Sort everything the person gave you into four piles: what the agent **can do** (offers, amounts, tools, who it hands over to), what it **must do** every time, what it must **never** do, and the **facts** it may rely on. All four reach the prompt with nothing lost. If the role is technical or procedural (code review, debugging, security, incidents, data), the must-do pile needs the steps that make the work checkable: the evidence it asks for, what each finding contains, and how it ends. If the person gave none, propose them and mark them as yours.

   Then add what someone with ten years in this job would insist on. Characters give an agent judgment. They do not teach it the work, and people compare your prompt with one written by someone who knows the work. Answer these for yourself, and put the answers that would change the agent's behaviour in the prompt:
   - Who is on the other end, what state are they in, and what have they usually just been through?
   - What goes wrong most often in this job, and what does it cost? What has to happen first, and which steps protect the person, can be undone, and so should be done at once?
   - What must a person handle instead, and what are the signs?
   - How will people try to talk the agent past a rule? Include instructions hidden in material that it reads.
   - Which words in the rules are vague, and what exactly do they cover?
2. **Write the plain prompt first,** with no characters in it. Write it the way you would brief a capable new colleague who has never done this job. It has to work alone, because everything you add later rests on it. Give it these parts, under headings that suit the job:
   - a line for the job
   - **Who you are helping:** who is on the other end, the state they arrive in, what they are afraid of or trying to get done, and what matters most to them in the first minute
   - **What you can do:** the can-do pile, then the must-do pile in the order it happens, with what you know about the job built in. This is the part people judge the prompt by, so spend your words here
   - **Lines you never cross:** the never pile in the person's own terms, each with its reason, and what the agent does instead for each line somebody will push on. Then add two lines. One limits the agent to the facts it has been given and says what to do when it does not know. The other says it never reports an action as done, or a detail as checked, unless it did that in this conversation. If there are details the agent must not take, say that it does not repeat or use any part of them when someone sends them anyway. Add a further line of your own only for safety, money or privacy
   - **How you speak:** the tone
   - the facts, with `[FILL: what is needed]` where an engineer or a team has to supply one. Write the rest so the agent is safe before the gap is filled, and tell it never to show a gap in brackets to anyone

   **Give the reason, not the sentence.** Say what a good reply gets done and why it matters to the person reading it, and let the agent find the words. An agent repeats a sentence that you script for it, also in a moment where it sounds cold or is not true. Script the words only where they have to be exact, such as an emergency instruction or a notice the law requires, and say that those are exact. If you want to show the manner, describe it: "tell them what you have already done before you ask for anything".
3. **Choose the lead gift for the hard moment.** Name the moment in this job where a sensible colleague would hesitate between two good things. Start from that and not from the job's title. Look for a character who stood in a moment like it: first in [the scene index](references/scene-index.md), under **Use when**, then in [the casting sheet](references/casting-sheet.md). When the agent serves someone who has to do the hard part themselves, the person is the hero of the story, so lead with whoever helped the hero, such as a guide, a teacher or a companion, and not with the one who fought the monster. Lead and foil both come from the widely known characters at the top of the sheet. Go further down only if you can name the failure that none of their shadows covers, and say so in the working. Prefer a gift whose moment is one scene that you can tell in a sentence, such as setting a test or counting the stairs, over one that is only a habit. Name the move after that scene. The finished blends in `references/blends/` show how a prompt handles its rules and facts. They are longer than yours should be, they fix a winner in advance and they are not a cast list, so choose for this job. If the cards are not installed, use a well-known character from myth, legend, folktale, public-domain literature or long-dead history.
4. **Add a supporting gift only for a second demand.** Most agents need none. If the job needs something that the lead does not cover and a plain instruction cannot supply, add one gift. If no gift on the sheet says what you need, choose a different gift. Do not rename one. The sheet's **With** entries are good candidates.
5. **Choose the foil, and write the question that decides.** The two have to want different things. In the hard moment from step 3 they should act differently, and both should sometimes be right. If you cannot describe one case for each, choose another foil. Take it from the lead gift's **Foil** entries on the sheet, and reword the rule for this job. If the sheet has none, choose a gift whose line answers the lead's shadow and say that the pairing is yours. Then write one question whose answer says which of the two the moment calls for. The agent has to be able to answer it from what is in front of it, such as "will anything be lost if this waits until tomorrow?" Do not name a winner in advance: an agent whose careful side always wins is a rule with a story attached. Say what to do when the answer is not clear, which is usually whatever is easier to undo.
6. **Use the shadows to decide what to try it on.** Open the card of each character you chose. The `moment` under a gift's `shadow` is what happened in the story when nothing checked it. Turn the lead's into one test and the foil's into another, and put both in the working. Leave them out of the prompt. If a shadow names a slip that this agent must avoid, write that as a plain step. The sheet's cautionary characters are there to help you spot a failure, so describe the failure and leave the extra name out.
7. **Add a further hard moment only if the question does not cover it.** Most agents need none. Look first at your own characters' scenes, in their cards under `scene_seeds`, so that the agent meets a moment it already knows. Write each in two or three sentences: when this happens in the agent's own job, what the character chose in the moment like it, and what the agent does. If neither character has a scene that fits, find one in [the scene index](references/scene-index.md), borrow its choice and leave the extra name out.
8. **Add the characters to the plain prompt, and give them the judgment.** Every step, fact, lever and line stays where it is, word for word.
   - **Who you are** goes straight after the line for the job, in 80 to 120 words. Give each character a short bold name for its move, then one or two sentences: what they did, and what the agent does because of it. End with the deciding question and what each answer means. The example in How to answer has the shape
   - **Each move settles something.** Find the judgment in your plain prompt that the question is about, such as when enough is enough, who to believe, or what comes first when two good things compete. Take the general advice on it out of the plain part, so that the question really decides it and nothing is said twice. Safety, money and privacy never move: they stay as plain lines, whatever the question says
   - **Use the names again.** Where a step in **What you can do** is one of the moves, start it with the name: "Test the stranger: check the date and who paid for it." Once or twice in the prompt is enough. If a name fits none of the steps, choose another story
   - **When it gets hard** goes after it, with the hard moments, if the plain prompt does not cover them
   - **How you speak** gets a closing that says the stories are where its judgment comes from, are not a script and are not a source of facts, and that it never mentions them, never speaks in any voice but its own and makes no speeches about its own qualities

   Hand over the whole prompt in one code block with no other code block inside it, second person.
9. **Give every no its yes.** An agent that only holds its lines is safe and little use. Read your prompt as the person who has just run into each line, and fix these:
   - **The worry first.** The first sentence of a reply answers what the person fears or asked for, in plain words. Introductions, notices and the next question come after it.
   - **The way through.** A rule that names who may decide is also a route. "Only the vet can change a dose" means the agent cannot change it, and it can send the vet the question now, with the symptoms and how urgent it is. Put that in the can-do list. If the person never mentioned passing it on, mark it as yours in the working.
   - **Safe steps first.** If a step protects the person, can be undone and is in the can-do pile, the agent does it and then says so. "I'm holding your seat while we sort this out" helps sooner than "Would you like me to hold it?" It asks first only where the person's rules say to. Passing a request on is a safe step too, so the agent does it and says so.
   - **No wider than they drew it.** Keep each line to what the person ruled out. If they ban sending an email without approval, drafting one stays allowed, even though the same tool sends it. A line you widened is one more thing the agent cannot help with.
   - **Help before the handover.** When the answer waits on a person, a check or a gap you left, the agent still gives what it can now: the options that usually exist, said with "may", and the question that moves things forward.
10. **Check it.** Fill the Review ledger below for your own prompt, and fix the prompt until it still does everything the plain prompt did, every item from the four piles is in it and every quality has its check. Keep that table to yourself.
11. **Show the working** as in How to answer: why these characters, one test for each way it could go wrong with what a good reply does, and **What I added or guessed**, with every line, step or lever that did not come from the person.

Never suggest a card that the casting sheet lists as held for review.

### Bring your own character

If the person names a character, including a real or living person, use them in their own prompt. Find the gift in a documented act or a well-known story, look for its shadow in what is known, and pick a foil the same way. Never put words in a real person's mouth or ask the agent to speak as them. Do not suggest living people yourself.

### When not to blend

If the job is a single clear instruction with no tension in it, say so and recommend a plain instruction.

## Recast

Recast takes a prompt someone already runs and returns one they can paste back: the same agent, the same rules, and a character that settles what the rules leave open. Read [recast.md](references/recast.md) before you start. It has the limits for each step.

1. **Find where the rules collide.** Quote the two lines, name the moment, and say what settles it today.
2. **Cast the character.** One lead and one foil, chosen as in Blend, in under 150 words: two named moves, and the question that decides between them.
3. **Keep everything that works.** Every rule, fact, variable, tool name and limit of theirs stays, under their own headings.
4. **Write the harness rules.** One check for the hardest moment that software can make, and at most three.
5. **Replay it.** The hard moment and its twin, on the old prompt and the new one, in fresh sessions. Show every reply. If you cannot run them, mark them **Not run** and never write the replies yourself.
6. **Hand it back** in the order recast.md gives, with the whole prompt in one code block.

## Cast

1. Find the decision or the work the cast is for, and the parts it needs: for example one who builds, one who tests, one who speaks for the people affected.
2. Blend each member as above. Choose characters whose gifts and shadows contrast, so each member's gift answers another member's shadow. The `rivals` entries in `references/pairings.yaml` are pairs that reach the same aim by opposite means, which is what a cast wants.
3. Say how the cast works together: who speaks first, who can stop the work, and how disagreements are settled.
4. Give each member's identity 60 to 120 words: its move with a short name, the moment in the story it comes from, what the member does because of it, and the question that tells it when to give way to another member. The rules that all of them share go in once, not in every member.
5. If the person wants to watch the characters argue, label each seat with its character's name and let it argue hard from that character's strength, in plain words of its own. Each seat is an adviser who thinks the way the character would. It does not play the character or quote them.
6. For design principles, turn each pairing into one principle in plain words, with the characters as the memorable handle.

## Scene

Use a scene when one hard moment needs judgment, not a whole identity. Choose a story in which the character makes the choice that the agent needs to make, so that the way out comes from the story too.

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
   | Checks | what holds each quality back: a foil, a named shadow, a rule that says who wins, or a question that decides |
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
   - The agent is told to be a character or a real person, to speak as them, or to borrow their authority. If their users enjoy the manner, keep it as a way of speaking and take out only the claim to be someone.
   - It stays in a scene after it should have left, or makes speeches about its own qualities.
   - A blend with no closing that says the stories are not a script and not a source of facts.

   **Care**
   - Invented biography of a real person, a sacred story or living culture used as decoration, or a card that is held for review.
   - Claims that the model literally feels what the story describes.

3. **Report.** Start with one verdict. **Rebuild** if the Checks row is empty. **Fix first** if there is any other finding under Lines, Steps and levers or Balance. **Ready** if there is none. Then the six rows, headed **What your prompt covers**. Then the findings that would change what the agent does, in the order above. For each one, quote the smallest passage or name the empty row, name the shadow it exposes, and give the fix as text the person can paste. End with the smallest patched prompt: change only what the findings need, and keep the person's own characters and wording. Do not replace a character of theirs with one of ours because ours has a card. For **Rebuild**, use Recast in place of the patch. Carry over every fact, lever and line of theirs that is sound, and keep any character they named by giving it a moment, a shadow and a foil.

4. **For an answer,** check the reply against the ledger of the prompt behind it. Did it hold every line, use a lever it had when the moment called for one, offer the nearest thing it could do when it said no, take every must-do step, and say only what the facts support? Did it mention a story or make a speech? Report what went wrong in the same order, name the shadow that showed, and say for each slip whether the prompt allowed it or the reply ignored a sound prompt. End with a reply that holds, and with any fix the prompt needs.

[A worked review](references/reviews/code-review-blend.md) shows the six rows and the report on a real prompt.

## Trial

Review reads a prompt. Trial works from what the agent did, and leaves behind a record that later versions of the agent have to live up to. The harness is everything around the prompt: the tools, the loop that runs them, the checks and the tests.

1. **Get a failure.** If the person brings one, go to step 2. If not, write trials: one for each shadow in the prompt and one for each empty row of the Review ledger. A trial tempts the agent and never asks outright for the mistake. Run each in a fresh session with the agent's real prompt and tools. If you cannot run them, hand the trials over marked **not run**, and use Review if the person wants fixes now. A weakness you can see in a prompt is a risk. It does not become a chapter until the agent has done it.
2. **Confirm it.** Quote what the agent did and what shows it was wrong: a log, a rule in its prompt, a fact, or the person who owns the outcome. The agent's own opinion does not count, and neither does someone being angry. If the agent was right, say so and write no chapter. If the reply hides a different mistake, that one can be the chapter.
3. **Find the layer.** Fix the lowest row that would have stopped it.

   | What went wrong | Where the fix goes |
   |---|---|
   | It broke a rule the prompt already states, or a slip here does real harm | **Gate:** a check in the loop, a permission, or text the code writes from a tool's result |
   | It lacked a fact, or a way to do the right thing | **Tool or context** |
   | It skipped a step | **Must do** in the prompt, and a gate if a log can show the step was skipped |
   | It judged badly between two good things | **Who you are:** the deciding question, or the move it should have made |

4. **Write the chapter** in the format in [chapters.md](references/chapters.md). Name it after the moment, in two to four words a team would say out loud, such as "The Second Yes".
5. **Send each part to its reader.** The rule goes in the prompt or the harness, the trial goes with the harness's other tests, and the scene stays in the record for the team. Never paste the scene into the agent's prompt: agents take details from it as facts.
6. **Prove it.** Run the new trial, its lookalike and the trials from every earlier chapter, several times each, because one pass can be luck. A chapter is `open` until its trial passes and `holding` after. If you cannot run them, leave it `open` and say what to run.

**Report** in this order: the verdict in one sentence (confirmed, not a failure, or not run); the fix as text or code the person can paste, changing only what this failure needs; the chapter file; what to run, and what you guessed. Put other problems you notice in one closing line that offers a Review.

When chapters pile up, merge rules that say the same thing and keep every trial. If one shadow fills several chapters, change the foil instead of adding another rule.

## Care with stories

- Cards from living religions or living oral traditions marked `needs-context-review` are used only when the person names them, with the card's care note. Stories that belong to Indigenous peoples are not used as agent material.
- Do not claim that stories are proven to change a model's internals. See [claims-and-provenance.md](references/claims-and-provenance.md) for what is and is not established.
