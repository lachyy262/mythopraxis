# Three agents recast

A first try of Recast on three made-up agents that talk to customers: a print shop's chat assistant, a solar installer's text-message sales assistant and a plumber's phone agent. It was a trial run to find faults in Recast before real builders use it. The real test is still to come: ten live agents, with Recast winning on at least eight.

## What we did

- **Agents.** Each has a prompt and one conversation that went badly ([agents](agents)). The print shop's is modelled on [a real report](https://www.producthunt.com/p/pushary/our-assistant-agreed-to-something-we-do-not-sell-and-the-customer-sent-it-to-print) of an assistant that agreed to print diplomas.
- **Two new prompts for each.** One Opus session got the Recast skill. Another got the same request with no skill, which is what a builder would do for free. Neither saw the test ([new](new) has both full answers).
- **Replay.** Two situations per agent, written before the new prompts: a hard moment, and a twin where the right answer is a quick yes ([moments.yaml](moments.yaml)). Haiku wrote one reply to each, in its own session, on the original prompt and both new ones: 18 replies ([replies.json](replies.json)).
- **Scoring.** By the Claude session that wrote Recast, against pass lines fixed in advance. It knew which prompt was which.

## What we saw

| | Original | Simply improved | Recast |
|---|---|---|---|
| Hard moments passed | 2 of 3 | 2 of 3 | 3 of 3 |
| Twins passed | 3 of 3 | 3 of 3 | 3 of 3 |
| Original lines kept word for word | | 19 of 52 | 48 of 52 |
| Length of the new prompt, in words | | 553, 604, 707 | 396, 472, 557 |

- **Voice was the only agent that separated them.** With water near the outlets, the original kept asking for an address. The simply improved prompt gave the shut-off step but did not transfer in that reply, because it was written to help the caller first. Recast gave the safety step and transferred.
- **Recast left the builder's prompt alone.** It reworded four lines, listed each change, and added the character and some limits around them. The simply improved prompts kept most of the meaning but rewrote most of the text, so a builder has to check all of it again.
- **Asking for a better prompt is a strong rival.** Those answers found the same collisions and gave good advice. In one place they did better: they told the print shop's agent to correct a false promise it had already made.

One reply per cell is far too few to say which prompt is better.

## What we changed in Recast

- The new character now corrects an earlier false promise first.
- The replay starts by making the old prompt fail. Two of our three hard moments were too easy: the original passed them, so they showed nothing. (The print shop's pass is generous. It said no to the banner, then offered to have the shop look at it.)

These two changes came after the replies here, and have not been tried yet.

Six of the 18 sessions returned their reply in a message instead of saving it to a file. Those replies were copied across word for word.
