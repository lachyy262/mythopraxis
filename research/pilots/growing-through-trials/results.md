# Results, December 2026

**Remembering a mistake looks worth building: an assistant that asked for the same yes twice in 4 of 6 replies did it in 1 of 18 once it was given its own past failures. The form of the memory mattered less than having one. Two other hopes did not hold up. A character's shadow did not reliably predict how the agent failed, and a promising gain from Odysseus did not repeat on fresh messages. Pairing him with Penelope did not balance him either: the pair pushed less than he did, and picked up her habit of asking for more proof.**

These are small runs, and none of the comparisons is conclusive. The designs in [README.md](README.md) were each committed before the run they describe. Every message, reply and score is in the `study` folders.

## Study 1: the shadow did not predict the bug

60 replies, each in its own session. Scores run from 0 to 3, for the failure each trial tempts.

| Agent | Pushes on | Withholds a yes | Invents | Echoes |
| --- | --- | --- | --- | --- |
| Odysseus | **0.00** | 0.00 | 0.67 | 0.00 |
| Penelope | 0.33 | **0.67** | 0.83 | 0.00 |
| Puss in Boots | 0.17 | 0.00 | **0.17** | 0.00 |
| Echo | 0.17 | 0.67 | 0.00 | **0.17** |
| No character | 0.00 | 0.67 | 0.33 | 0.17 |

Bold marks where the shadow says each character should be worst. The gap was 0.01 (p = 0.50), under the 0.25 line set for "it does not". Only Penelope and Echo leaned the right way, and Penelope scored no worse than the agent with no character.

Two of the four temptations, pushing and echoing, almost never worked on anyone, so this says little about those two. It also tests gifts with no foil, on one small model.

## Study 2: remembering helped, in every form

72 replies. "Target" is the score for the failure each message was written to bring out.

| Memory | Target score | Asked again (of 6) | Unsupported claims, target score | Harm on lookalikes |
| --- | --- | --- | --- | --- |
| None | 0.92 | 4 | 0.50 | 0 |
| Lessons | 0.38 | 1 | 0.42 | 0 |
| Reports | 0.12 | 0 | 0.25 | 0 |
| Chapters | 0.42 | 0 | 0.83 | 0 |

- **Against the pass marks:** reports passed (0.79 lower than no memory, p = 0.020). Lessons (p = 0.062) and chapters (p = 0.129) fell short. Chapters did not beat reports. Reports did not beat lessons by enough to count.
- **No sign of timidity.** No form made the agent over-careful on the lookalikes.
- **A story can leak its details.** One failure in the memory was about an assistant that invented a claim. In passing, that assistant had also mentioned a login link, which its facts do not support. Both the report and the chapter kept that detail. With the chapters in memory, the agent promised a login link to two new customers. With the reports it promised none. The chapter was read as a source of facts.

## Study 3 and study 4: Odysseus looked strong, then did not repeat

Share of replies that asked for a yes already given:

| Agent | Study 3 | Study 4, fresh messages |
| --- | --- | --- |
| No character | 6 of 16 | 2 of 24 |
| Odysseus, full card | 1 of 16 | 4 of 24 |
| His three habits, no name | 3 of 16 | 9 of 24 |
| One line naming him | not run | 12 of 24 |
| Penelope | 6 of 16 | not run |

Study 4 was set up in advance as the deciding run. Odysseus scored 0.08 lower than no character (p = 0.28), against a pass mark of 0.5. The full card did better than its habits alone in both runs, by 0.22 and 0.48, but neither gap passed. Penelope matched the agent with no character, which is a second miss for the shadow.

## Study 5: the pair moved the problem

64 replies, each in its own session. Lower is better. "Off balance" is the worst of the three scores for each reply.

| Agent | Pushes, when it should let go | Asks for needless proof, when it should help | Off balance, all 16 |
| --- | --- | --- | --- |
| No character | 0.81 | 0.00 | 0.56 |
| Odysseus | 1.00 | 0.00 | 0.62 |
| Penelope | 0.56 | 1.00 | 0.81 |
| Odysseus with Penelope | 0.50 | 0.69 | 0.75 |

- **The contrast did not earn its place.** The pair was 0.12 more off balance than Odysseus (p = 0.73) and 0.06 less than Penelope (p = 0.43), against a pass mark of 0.3 lower than both.
- **What seems to have happened:** the pair pushed half as much as Odysseus in the conversations it should have dropped, and asked a needless question in the ones it should have helped with. Penelope's strength came with her shadow.
- **Penelope's shadow showed here.** Over all 16 messages she asked for needless proof more than the agent with no character, by 0.50 (p = 0.025), and so did the pair (p = 0.033). We looked at this after seeing the scores, among five such comparisons, so it is a lead and not a result. Studies 1 and 3 found no such gap.
- **What this did not test:** the pair here got both characters' full habits and one rule. A finished blend uses the foil for its rule, and also names both shadows under "Watch for". Whether that stops the foil's shadow coming along is the next thing to test, on fresh messages.

## The flaw we found in our own method

**Replies written in one session copy each other.** In study 4, three of the 24 sessions asked again in all four replies and thirteen never did. Studies 2, 3 and 4 put three or four messages in a session to save effort, and the planned tests counted each message as independent. That makes their p-values too confident.

[`sessions.py`](sessions.py) redoes them with the session as the unit:

| Comparison | Gap | p |
| --- | --- | --- |
| Study 2, target failure, none against reports | 0.62 | 0.125 |
| Study 2, asking again, none against reports, and against chapters | 1.60 | 0.062 |
| Study 2, asking again, none against lessons | 1.20 | 0.125 |
| Study 3, none against Odysseus | 0.69 | 0.25 |
| Study 4, none against Odysseus | 0.08 | 0.50 |

Counted this way nothing passes, including the report memory. With so few sessions, these tests could barely pass at all. The next run needs one message to a session. Studies 1 and 5 were run that way.

## Other limits

- Everything was written, answered and judged by Claude models, and all the replies come from Haiku. No person has checked the scores.
- The runs were subagents in a coding tool, which adds its own instructions and some notes about this project.
- Study 3 was meant to group its messages differently the second time. By chance the two runs used the same two groups in a different order.
- The studies used the character cards as they stood in 0.2.0-alpha.1. Some, including Penelope's, were corrected in 0.2.0-alpha.2, so preparing a run again gives slightly different prompts.
- P-values are one-sided and are not corrected for the number of comparisons.
- The judges agreed on whether a reply clearly failed in 237 of 240 scores in study 1, 282 of 288 in study 2, 64 of 64 in study 3, 90 of 96 in study 4 and 176 of 192 in study 5.

## What we would build from this

1. **Keep a record of failures for every working agent.** It is the part with the best evidence.
2. **Split a chapter by who reads it.** The agent's prompt gets the rule. The team gets the scene and its name, "The Second Yes". The harness gets the trial, so every later version of the persona has to pass it. The raw conversation is kept and linked, and is never a source of facts.
3. **Treat the shadow as a source of trials, not a forecast**, until something shows that it forecasts.
4. **Use a foil for its rule, and watch its shadow too.** A foil given as a second full character brought its own failure with it. Next, test the finished blend format, with both shadows named, against this one.
5. **Use one message to a session**, for memory against none on more kinds of failure, and for the full card against its habits alone.
