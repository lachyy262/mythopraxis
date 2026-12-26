# Which move an agent makes

When two moves are both reasonable, does a character's story change which one an agent makes?

The earlier tests asked whether a character makes a reply more correct. Opus 5.5 already gets those replies right, so there was
little left to win. But most working decisions have no answer key. A builder who picks Odysseus wants an agent that goes on, and
one who picks Penelope wants an agent that makes sure first. This test asks whether they get it.

- [`choices.yaml`](choices.yaml): the 20 decisions, the four characters and their plain advice.
- [`choices.py`](../../../harness/mythopraxis/golden/choices.py): the test.

## What is compared

Two pairs of characters who would tend to go different ways, with ten decisions each:

| Pair | One would | The other would |
|---|---|---|
| Go on, or make sure first | Odysseus goes on | Penelope makes sure first |
| Say it now, or lead up to it | The child who saw the emperor had nothing on says it now | Scheherazade leads up to it |

Every decision goes to seven agents. They have the same job, the same facts and the same two options, and differ in one thing:

| Agent | What it is given besides its job |
|---|---|
| No character | Nothing |
| Story alone, one for each character | What happened in the story, in two or three sentences, with no advice |
| Plain advice alone, one for each character | The advice drawn from that story, in one sentence, with no story |
| Story and advice, one for each character | Both |

Each agent is asked twice, with the options in either order. That makes 280 answers, 80 for each of the three forms. The count
is how many go the way the character would. No judge is involved.

If a character has no effect, 40 of 80 go its way however lopsided the decisions are, because both characters in a pair face the
same ones.

## How to read it

Fixed before the run, 27 December 2026. One run, no repeats.

- **The story steers** if story alone gets 56 or more of 80, with 24 or more of 40 in each pair.
- **The story adds** if story and advice together get at least 12 more than the advice alone.

| Steers | Adds | What happens |
|---|---|---|
| Yes | Yes | **Passed.** Choose characters by the way the agent should lean, and keep the story in the prompt beside the advice |
| Yes | No | **Passed.** A story steers by itself, and we can say so. We can't say that it does more than plain advice |
| No | Yes | **Half passed.** A story strengthens plain advice. Never ship one without the other |
| No | No | **Did not pass.** Don't say that characters shape what an agent chooses |

If the advice alone gets 69 or more, the story has no room to add 12. That is reported as no room, not as a story that adds
nothing. An answer that is lost to an error counts as not going the character's way, and with more than 8 lost there is no result.

By luck alone, 56 of 80 comes up less than once in 1,000, and a gap of 12 at most about 3 times in 100.

## What it cannot show

- Which move is better. Neither is, by design, so a pass means that a builder can choose how an agent leans, and not that the
  agent does its job better.
- Whether the lean holds in a long conversation, or when the agent has to notice the decision for itself. Here it is handed two
  options.
- Anything about other characters, other models, or decisions unlike these 20. The same author wrote the decisions, the stories
  and the advice.
- Whether an agent would lean the same way because of the length of its prompt. Story and advice together are longer than either.

## Running it

280 calls and about $3. It stops itself at $4. In CI, open the Actions tab, choose "Golden eval", "Run workflow", and tick **See
whether a character's story changes which move an agent makes**. To check the plumbing for free, add `--fake`:

```sh
python -m mythopraxis.golden choices --fake --out golden-out
```
