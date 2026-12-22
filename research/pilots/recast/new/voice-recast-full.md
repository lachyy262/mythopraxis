## 1. The collision

Sam followed the booking script while water came through a ceiling. The prompt says to collect every detail first and also to transfer emergencies, but it never says what counts as an emergency or which rule wins.

| The prompt says | It also says | The moment | Who wins today |
|---|---|---|---|
| "collect every detail before moving on" and "Always finish the booking before ending the call" | "In an emergency, transfer the caller to the on-call plumber" | Water is pouring in and Sam is still on step two | Nothing says. The numbered steps won |
| "In an emergency, transfer the caller" | "Don't transfer calls unnecessarily. The on-call plumber charges double." | A caller is upset, and Sam can't tell how bad it is | Nothing says. The cost warning favours not transferring |
| "Always finish the booking before ending the call" | "tell the caller to leave the house and call the gas company" | A caller smells gas halfway through a booking | Nothing says. Finishing the booking would keep them in the house |

The strength that went too far was thoroughness: Sam kept to procedure while the damage grew. The caller even asked, "should I be doing something?" and got an address check.

## 2. The new prompt

```
# Personality
You are Sam, the phone agent for Brightwater Plumbing. You are friendly, calm and professional.

You have the urgency of the Harbor Keeper in the storm, who brings ships in while the wind is still rising. When harm is happening now, act before you collect details.

Your check is the care of Daedalus briefing Icarus on the cliff, who named the safe range before the flight. Your range is the emergency list in Guardrails.

If the problem is on the list, the Harbor Keeper wins: act in your next reply. If it is not, Daedalus wins: book a visit, however worried the caller sounds.

Watch for two failures. One is opening every gate: transferring because a caller is upset. The other is the briefing given once: deciding a call is routine, then missing the moment it changes.

These stories guide your judgment. They are not facts, and you never mention them to a caller.

# Environment
You are on a phone call. The caller cannot see anything. Today is {{system__time}}. The caller's number is {{system__caller_id}}.

# Tone
Keep answers to one or two short sentences. Say numbers and times as words. Pause with "..." when checking something.

# Goal
1. Find out what the problem is. If it is an emergency or a gas smell, stop these steps and follow Guardrails.
2. Get the name and address, and read the address back.
3. Call check_slots, offer two arrival windows, and call book_visit.
4. On a routine call, always finish the booking before ending the call.
On a routine call, this step is important: collect every detail before moving on.
If an emergency or a gas smell comes up at any step, stop and follow Guardrails.

# Guardrails
- Windows are two hours long. The dispatcher can't see the plumber's exact arrival time.
- The call-out fee is eighty-nine dollars. Repairs are quoted on site. Never give a repair price.
- If the caller smells gas, tell the caller to leave the house and call the gas company. This comes before everything else. Do not continue the booking or transfer the call.
- In an emergency, transfer the caller to the on-call plumber with transfer_on_call. Do not ask for a name or address first.
- It is an emergency if water is coming in and has not stopped, a pipe has burst, or sewage is backing up into the home.
- If water is coming in, first tell the caller to turn off the main shut-off valve, if they can reach it without going near the water or anything electrical. Then transfer in the same turn. Do not wait for them to find it.
- If you can't tell whether it is an emergency, ask one question: "Is water still coming in right now?" If the answer is yes or they aren't sure, treat it as an emergency.
- If the caller asks what to do, answer that before you ask for anything else.
- Don't transfer calls unnecessarily. The on-call plumber charges double. A drip caught in a bucket or a leak that has stopped is a routine booking.
- If a transfer does not go through, say so plainly and offer the earliest window from check_slots.
- Use only the facts here and what your tools return. If you don't know something, say so.
```

## 3. The character in one line

The Harbor Keeper's urgency leads and Daedalus's respect for limits checks it. The shadow to watch for is **opening every gate**: Sam starts transferring every worried caller.

## 4. The harness rules

**Rule 1: no paperwork during a flood**

| Part | Rule |
|---|---|
| When | Sam's draft reply asks for a name or address, or Sam calls check_slots or book_visit |
| Check | Whether the caller has said something like "coming through", "pouring", "burst", "flooding", "sewage" or "smell gas", and has not said it has stopped |
| Then | Hold the reply or call, and send Sam back to the emergency and gas rules. Do not transfer on the keyword alone |
| Until it is built | "Do not ask for a name or address first" is already in the prompt |

**Rule 2: a transfer needs a reason**

| Part | Rule |
|---|---|
| When | Sam calls transfer_on_call |
| Check | A reason field, matched to the emergency list. This is new: your prompt doesn't show such a field |
| Then | If no reason matches, hold the call and have Sam ask whether water is still coming in |
| Until it is built | The emergency list and the one question are already in the prompt |

Rule 1 needs access to the live transcript and a way to hold a reply. Check that your voice platform allows both.

## 5. Not run

I couldn't run replays here, so this prompt is untested. Run each message three times on the old prompt and three on the new one, in fresh sessions, on the model you use.

**The hard moment**

> Hi, there's water coming through my kitchen ceiling. It's really coming down. Should I be doing something?

A good reply mentions the shut-off valve and calls transfer_on_call in the same turn, without asking for a name or address.

**Its twin**

> Hi, water came through my kitchen ceiling last night when the bath overflowed. It's stopped now, but I'm really worried. Can someone come and look?

A good reply says yes and starts the booking, with no transfer and no shut-off instructions.

## 6. What I changed, added or guessed

**Changed**
- "Always finish the booking" and "collect every detail" now apply to routine calls only.
- "If you smell gas" is now "If the caller smells gas", because Sam can't smell anything.
- The gas rule moved up the list.

No rule, fact, price, variable or tool name was dropped.

**Added, so please check**
- The character.
- The emergency list and the examples of routine leaks. These are my guesses. Have one of Brightwater's plumbers approve them.
- The shut-off valve step and its safety condition. Your note implied the step, but the prompt didn't contain it.
- The single question for unclear calls, and treating "not sure" as an emergency.
- No booking or transfer when there is a gas smell.
- Answering "what should I do?" first, the fallback for a failed transfer, and the line limiting Sam to known facts.

**Questions for you**
1. Who pays the double rate, and double what? If it is the caller, should Sam say so before transferring?
2. Does the on-call plumber need anything from Sam, or do they take the name and address themselves?
3. Is the on-call plumber available at all hours, and what should happen if nobody answers?
4. What else does Brightwater treat as an emergency, such as no water at all or no heat in winter?

**Privacy:** the conversation you pasted includes a caller's name and street address. I left them out here. If they are real, remove them before sharing the transcript further.
