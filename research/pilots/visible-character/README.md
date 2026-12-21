# Can a reader feel the character?

Mythopraxis set out to give agents identity, and new experiences, from stories. Every finished example so far is an office agent told to hide its story. This pilot builds the other half, agents whose character shows, and asks whether anyone can tell them apart.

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
