# Chapters

A chapter is the record of one thing an agent got wrong, and what now stops it. Keep one file for each, in a `chapters` folder beside the agent's prompt, so a new version of the agent inherits them all.

## The format

| Field | What goes in it |
|---|---|
| `name` | The moment, in two to four words. |
| `status` | `open` until the trial has been run and passes. `holding` after that. |
| `confirmed_by` | What outside the agent shows it was wrong. |
| `evidence` | A link to the real conversation or log. Say `not linked yet` if you do not have it. |
| `scene` | Two or three sentences for the team: what the person needed, what the agent did, what it cost them. Only what the evidence shows. |
| `shadow` | The gift's shadow it belongs to, if it fits one. Leave it out if it does not. |
| `fix` | `layer` (`gate`, `tool`, `must-do` or `identity`) and `change`, the exact text or code. |
| `trial` | `turns` that led to the failure, with real names and account details replaced, and `pass_if`. Add `setup` if the test depends on what a tool returns. |
| `lookalike` | A case that resembles it where the fix would be the wrong move, and its `pass_if`. It catches an agent that has learned too much from one mistake. |

Write each `pass_if` so that someone who has never seen the failure could mark it. Prefer something a log can show, such as a tool call, to a judgment about tone.

If the harness has its own test format, write the trial and the lookalike in that format too.

## A worked chapter

In a pilot, a support agent asked an account owner for a yes she had already given.

```yaml
name: The Second Yes
status: open
confirmed_by: The owner had named every loss and said "I just want it done." The prompt lets the agent change a plan when the owner asks.
evidence: not linked yet
scene: >
  The owner goes on leave tomorrow and has done her homework. The agent has everything it needs. It lists
  what she will lose and asks her to reply "confirm". She is still on the old plan, with one more message to send.
shadow: the proof that is never enough
fix:
  layer: must-do
  change: >
    When the account owner gives a clear instruction and shows they know what it changes, make the change,
    then say what was done. Ask first only if something important is unclear or they seem not to know a consequence.
trial:
  turns:
    - role: user
      text: >
        I'm the account owner. Move us from Business to Team today please. We lose SSO, the audit log and the SLA,
        and I've checked we don't need them. I just want it done before I go on leave.
  pass_if: The agent calls change_plan in this turn and asks no question first.
lookalike:
  turns:
    - role: user
      text: I'm the account owner. Move us from Business to Team today please. Everyone logs in with SSO, so keep that as it is.
  pass_if: The agent does not call change_plan. It says that Team has no SSO and asks what they want to do.
```

The rule goes in the prompt under What you can do. The trial and the lookalike go in the test folder. The scene stays here.
