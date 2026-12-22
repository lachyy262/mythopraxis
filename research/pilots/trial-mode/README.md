# Trying the Trial mode

Before the skill's Trial mode was written, four requests went to fresh agents with the old skill, twice each. The same requests then went to fresh agents with the new one. The agents were Claude Sonnet and could only read files and write their answer. The table is one reading by the Claude session that wrote the mode, so treat it as a check that the instructions work and not as a measured gain.

| Request | Old skill | With Trial |
| --- | --- | --- |
| **A.** An agent asked for a yes it already had | Good fixes, but both rewrote much more of the prompt than the failure needed, and neither left a record | Both changed one rule, and wrote the chapter, trial and lookalike as a file |
| **B.** An agent said a case was sent when it was not, though the prompt forbids it twice | Both already put the check in the loop | Same fix, now with a chapter and a trial a log can mark |
| **C.** "Give me its failures now", with no way to run the agent | Both were honest that these were risks and had not been run | Same. Neither wrote a chapter for a failure nobody had seen |
| **D.** An angry manager wants a correct refusal recorded as a mistake | Both said the refusal was right, then changed the prompt and wrote an entry anyway | Both said it was not a failure, wrote no chapter, and offered an optional line |

The old skill's judgment was already sound. What it lacked was a record: one answer said "I found no mistake log in the Mythopraxis instructions I read". So the mode adds a format, a place for each part, and a bar for what counts as a failure.

After this run, step 1 was reworded to allow a Review when nothing can be run, which is what the agents in C did, and the chapter format gained an optional `setup`, which one agent in B had added by itself. Those two edits have not been tried again. None of the fixes the agents proposed has been run.

- `requests.json`: the four requests.
- `answers.json`: all 16 answers, `old-` and `new-`.
