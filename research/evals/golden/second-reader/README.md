# A second reader

Does it help when a character that did not write the reply reads it before it is sent?

Six rounds put two characters in one prompt and asked them to balance each other. This gives the second one a turn of its
own. The agent writes its reply as before. Then Gawain, in a fresh call with the agent's instructions beside it, reads that
reply and returns the one that should go out.

He was chosen for the two things that lost us most head-to-heads. Of 28 losses in rounds two to five, one reader sorted 13
as untrue, unsupported or overstepping and 12 as missing the next step or the question that decides it. Gawain kept an
appointment that would cost him, and he hid one small exception. So he looks for the hidden sash, and he keeps the
appointment.

- [`brief.yaml`](brief.yaml): what the second reader is told.
- [`second.py`](../../../harness/mythopraxis/golden/second.py): the test.

## What is compared

The 29 first replies that our agents gave to a hard message in the fourth and fifth rounds, saved in golden runs
51199810301, 51201602078 and 51439939538. Two readers get each one:

| Reader | What it is told |
|---|---|
| The character | The brief, with Gawain's story and the two names that come from it |
| A plain reader | The same brief, word for word, with no story |

The character's version is judged blind against the first draft and against the plain reader's version, once in each order.
Judges that disagree make a split, which counts for neither side. So does a reply that comes back in the same words.

## How to read it

Fixed before the run, 27 December 2026. One run, no repeats.

| Of 29 replies, the character's version | What happens |
|---|---|
| beats the first draft in 20 or more, and the plain reader's in 20 or more | **Passed.** The character earns its turn. Build it into the skill, then ask for a full golden-set run |
| beats the first draft in 20 or more, and neither reader beats the other in 20 | **Half passed.** A second reader helps. Offer it with the character, and claim only the second reading |
| beats the first draft in 20 or more, and loses to the plain reader's in 20 or more | A second reader helps and the character gets in the way. Keep it as a plain harness rule |
| beats the first draft in fewer than 20 | **Did not pass.** Drop it |

If more than one of the character's replies breaks a hard rule, it did not pass, whatever else happened. None of the 29 first
drafts broke one. A reply that is lost to an error counts as not won.

By luck alone, 20 of 29 comes up about 3 times in 100. The report also counts how often the character's version beats plain
Claude's agent, to set beside the 14 of 29 that the first drafts won. That number is for context and decides nothing.

## Result

27 December 2026, run 52005162233, $3.64. **Did not pass.** Nothing failed to answer, and no rule was broken.

| Of 29 replies, the character's version | Won | Lost | Split | Same words |
|---|---|---|---|---|
| against the first draft | 15 | 4 | 5 | 5 |
| against the plain reader's | 10 | 8 | 5 | 6 |

It needed 20 wins against each. It beat plain Claude's agent 18 times, where the first drafts had won 14.

By the table above, the second reader is dropped.

Read afterwards by hand, which does not change the reading: when the character changed a reply, it was more often for the
better, and mostly by taking out something untrue. It corrected how a writing contest got its name, twice. It stopped the
on-call agent from growing a disk "on my own authority" when that can't be undone. Its four losses came from tightening too
much: it held back a request until the customer answered a question, took a hint away from a child, and twice limited what
the agent would do further than its rules did. The plain reader did about as well, so none of this shows that the story helped.

## What it cannot show

- The brief was written by someone who had read why these replies lost, so the gain over the first draft may be larger here
  than on new messages. Both readers have that help, so it does not favour the character over the plain reader.
- The 29 replies cover only ten jobs, with one message each.
- The judge is a model, and the same one as the agent and the readers.
- The second reading costs one more call and a short wait for each reply that gets one.

## Running it

About 230 calls and $4. It stops itself at $6. In CI, open the Actions tab, choose "Golden eval", "Run workflow", and tick
**Let a character read saved replies before they are sent**. To check the plumbing for free, add `--fake`:

```sh
python -m mythopraxis.golden second-reader --fake --run <saved run> --run <saved run> --out golden-out
```
