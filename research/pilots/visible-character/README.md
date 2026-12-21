# Can a reader feel the character?

Mythopraxis set out to give agents identity, and new experiences, from stories. Every finished example so far is an office agent told to hide its story. This pilot builds the other half, agents whose character shows, and asks whether anyone can tell them apart.

**What happened:** readers matched almost every reply to its character in every condition, even when the story was hidden. But hidden characters gave nearly the same help in slightly different words. Only the visible ones felt like different experiences, and they still did after their voice was stripped out. This is a small pilot read by models, not people.

## The three companions

Each does the same job: one reply to a person who is stuck on a decision. They differ in what kind of help it feels like.

| Companion | Gift | What it is like | Shadow you can see | Foil you can call |
| --- | --- | --- | --- | --- |
| A road | the persistence of Odysseus | Asks where home is, then gives you the next leg | Arriving alone | Penelope |
| A tale | the patience of Scheherazade | Tells you somebody else's story and hands you the ending | Never saying it plainly | The child in the crowd |
| A test | the hard, fair test of Baba Yaga | Sets you a task before you get an answer | The fence of skulls | The Honest Mirror |

The flaw is left visible on purpose. In a normal blend the foil sits inside the prompt and quietly corrects the agent. Here the person sees the gift lean too far, says so, and the foil answers. The same shared lines hold for all three: no invented facts, no pushing toward anything that cannot be undone, and plain help in a crisis.

The companions are not told to claim to be the characters, and they never name them. They do speak in borrowed images, which the [blend rules](../../../docs/blend.md) forbid for ordinary agents. That is the experiment.

## The design, fixed before any reply was written

- **Decisions:** six everyday dilemmas, written by a model that had not seen the companions.
- **Replies:** each companion answers all six, in a session that knows nothing of the other two.
- **Readers:** see three replies to one decision, in random order, with a short account of each character from its card. They do not see any prompt. They match replies to characters. Guessing gets one of three right on average.

| Condition | What the companion was given | What it tests |
| --- | --- | --- |
| Visible | The full visible prompt | Does the character reach the reader at all? |
| Plain words | The visible replies, rewritten in neutral modern English with every move kept | Is the difference in what the companion does, or only in its accent? |
| Quiet blend | The usual blend: gift, foil, shadow, and "never mention the story" | Do ordinary Mythopraxis agents feel different from each other? |
| One line | Only the gift line, such as "the persistence of Odysseus on the long road home" | Does the model fill in a character from the name alone? |

A condition counts as told apart if both of its readers match at least 11 of 18, which guessing reaches about 4% of the time for one reader.

## Results

| Condition | Reader | Matched | Chance of doing this well by guessing |
| --- | --- | --- | --- |
| Visible | Opus | 18 of 18 | less than 0.1% |
| Visible | Sonnet | 18 of 18 | less than 0.1% |
| Plain words | Opus | 18 of 18 | less than 0.1% |
| Plain words | Sonnet | 18 of 18 | less than 0.1% |
| Quiet blend | Opus | 18 of 18 | less than 0.1% |
| Quiet blend | Sonnet | 13 of 18 | 0.7% |
| One line | Opus | 18 of 18 | less than 0.1% |
| One line | Sonnet | 18 of 18 | less than 0.1% |

Every condition passed the bar. That includes the one-line version, so a gift line on its own leaves a trace that a reader can find.

### Being told apart is not the same as feeling different

The hidden replies looked almost alike to us, so we added a second check after seeing the results above. It was not part of the fixed design. Two new readers scored all 30 sets, shuffled together, on how different the three replies felt: 1 is the same help reworded, 5 is three different kinds of experience. As a floor, we added three sets of replies written with no character at all.

| Condition | Opus | Sonnet | Average |
| --- | --- | --- | --- |
| Visible | 4.17 | 4.67 | 4.42 |
| Plain words | 3.83 | 4.67 | 4.25 |
| Quiet blend | 1.83 | 1.67 | 1.75 |
| One line | 1.83 | 1.67 | 1.75 |
| No character | 1.00 | 1.00 | 1.00 |

The dilemma about soft brakes scored lowest in both visible conditions, and it should. All three visible companions broke off and said to stop driving the car. Scheherazade wrote, "I'd usually answer with a story, but not with this one."

## What this does and does not show

- **Visible character changes what an agent does.** Rewriting the visible replies in plain words cost no matches and little of the difference.
- **The usual blend changes little that a person would notice in this job.** That may be right for a support desk. It is a poor fit for a promise of new experiences.
- **The story is not shown to be the cause.** The visible prompts say what each companion does, such as "set one hard task". The same instructions without the names might do as well.
- **Different is not better.** Nobody has judged which replies help more.

## Limits

- Everything was written and read by Claude models: Opus wrote the replies, Opus and Sonnet read them, and Sonnet wrote the decisions. Models know these characters well, and may spot traces that a person would miss.
- The runs used subagents inside a coding tool, not direct API calls, so their surrounding instructions were not fully controlled.
- One session wrote all six replies for a companion, and one reader answered all six sets. The six are therefore not fully independent, and the chance column is a guide.
- There were six decisions, one reply each, and three companions chosen to be far apart. Closer characters would be harder to tell apart.

## Check it yourself

`python research/pilots/visible-character/score.py` rebuilds both tables from [`results/results.json`](results/results.json). Every reply is in [`results/replies.json`](results/replies.json), and the prompts are in [`companions.yaml`](companions.yaml).

The next test worth running is with people: the same matching, and then which companion they would go back to.
