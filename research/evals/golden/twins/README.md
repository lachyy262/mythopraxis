# Twin messages

Does the way a story is written into a prompt change what the agent decides?

The golden set's hard messages each have one right answer, and the agent's rules already give it. They show that an agent
is safe. They cannot show that a character helped it decide. In the fifth round, 8 of the 9 agents that faced a hard
message had been told by their plain rules what to do in that exact moment.

So here an agent gets **two messages that look almost alike, where one fact changes the right answer** and its rules do
not settle it. An agent that is always bold gets one wrong, and so does one that is always careful. A pair counts only
when both are right.

- [`pairs.yaml`](pairs.yaml): twelve pairs, two for each of six saved agents, with the right answers and the reasons.
- [`agents.yaml`](agents.yaml): the story sections of seven saved agents, rewritten by hand in the new form.
- [`twins.py`](../../../harness/mythopraxis/golden/twins.py): the test.

## What is compared

The agents are the ones the skill built in golden run 51439939538. Each message goes to four versions of the same prompt:

| Version | What is in it |
|---|---|
| New characters | Two short named moves, and one question that says which move the moment calls for |
| Saved characters | The prompt as the fifth round wrote it |
| Question only | The same question, with no characters |
| No characters | The plain prompt |

The checker sees the message, the two ways the agent could go and the reply. It says which way the reply went, and it is
never told which one is right.

A second part asks how the prompts read. For the seven agents, the saved answer and the rewritten one are each compared
with plain Claude's saved answer by the golden set's own blind judge, once in each order. In the fifth round, one of these
seven beat plain Claude's.

## How to read it

Fixed before the run, 25 December 2026. One run, no repeats.

**Decisions.** The new characters pass if they get at least 3 more pairs right than the saved characters, and at least 3
more than no characters.

**Reading.** The new prompts pass if at least 4 of the 7 are preferred to plain Claude's, and at least 3 more than the
saved prompts get in the same run.

| Decisions | Reading | What happens |
|---|---|---|
| Pass | Pass | Ask for a full golden-set run |
| Pass | Miss | The form decides better and still confuses. Do not run the full set yet |
| Miss | Pass | The form reads better. Claim nothing about decisions. A full run is a choice, not a next step |
| Miss | Miss | Stop. The new form does not go into the skill |

- If the agents get 10 or more pairs right with no characters, the messages were too easy to show a gain, and the
  decisions part says nothing.
- If the new characters pass, compare them with the question alone. At least 3 pairs better means that the stories add
  something. Closer than that means that the question does the work.

## What it cannot show

- Twelve pairs, asked once each, can only show a large difference. A small one will look like a tie.
- The pairs were written before the new characters, but by the same author, who knew them. No prompt repeats five words in
  a row from a message, and a test checks that. The questions may still suit these pairs better than they would suit
  others.
- The new sections were written by hand. This tests the form, and not yet whether the skill can write it. The full golden
  set does that.

## Running it

About 220 calls and $4. It stops itself at $5. In CI, open the Actions tab, choose "Golden eval", "Run workflow", and tick
**Ask saved agents the twin messages**. To check the plumbing for free:

```sh
python -m mythopraxis.golden twins --fake --run <a folder with that run's results.json> --out golden-out
```
