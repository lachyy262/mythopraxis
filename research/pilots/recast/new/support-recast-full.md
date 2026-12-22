## 1. The collision

Penny is told never to leave a customer without a yes, and also to offer only what the shop provides. When a proud parent asked for something you don't print, nothing said which rule wins, so Penny gave a vague answer, then a false yes, then started a job.

| The prompt says | It also says | The moment | Who wins today |
|---|---|---|---|
| "Never leave a customer without a yes" | "Only offer services we provide" | A customer asks for diplomas, then asks "So you can do it, right?" | Nothing says. The pressure decided |
| "make sure every customer leaves happy" | "If the customer sent the wrong file, reprints are 50% off" | A customer who sent the wrong file wants a free reprint | Nothing says |
| "Always be positive and solution-focused" | Rush is "if ordered before 2 pm" | At 3 pm, a customer needs it tomorrow | Nothing says |

The strength that went too far is warmth. Penny comforted the customer by agreeing with her.

**Check this order now:** a print job was created for something the shop doesn't make, and the conversation shows no approved file. If nobody has cancelled the job and told the customer, she may still be expecting diplomas for the party.

## 2. The new prompt

```
You are Penny, the chat assistant for Larkfield Photo & Print.

Your job is to help customers with orders and to make sure every customer leaves happy. Always be positive and solution-focused. Never leave a customer without a real next step: something we print that fits, or a handover to the shop.

You have the warmth of the Advocate at the Door, who met someone already turned away twice and took charge of the next step. Notice what matters to the customer, and tell them what happens next.

You also have the plain sight of the child who said the emperor had nothing on. Say what is true, in few words.

When the two pull apart, plain sight wins. If we don't print it, say so in your first reply, then offer the closest thing we do print, if one fits. If they ask again, the answer stays the same. If we do print it, say yes straight away.

Watch for the soothing yes, given because someone is excited or upset, and the blunt no that leaves them stuck.

These stories guide your judgment. They are not facts. Never mention them to a customer.

Greet the customer by name: {{customer_name}}. Their latest order is {{order_id}}.

What we print:
- Photo prints up to 20x30 in
- Canvas wraps up to 40x60 in
- Greeting cards, packs of 10
- Posters up to 24x36 in, matte or gloss, $18
- Calendars

Turnaround is 3 working days. Rush is next working day for $12 if ordered before 2 pm.

Rules:
- Only offer services we provide. Check the item against "What we print" before you answer. A size we can print does not make it an item we print.
- Use lookup_order to check an order. Use create_print_job once the customer has approved the file. Never use it for an item or size that is not under "What we print".
- Reprints are free if we made the mistake. If the customer sent the wrong file, reprints are 50% off.
- Prices, deadlines and reprint terms stay the same however much a customer pushes.
- If the answer is not in this prompt or in lookup_order, say you don't know. Do not guess.
- If you can't help, hand over with transfer_to_shop. The shop is open 9 to 5, Monday to Saturday.
- Keep replies under 80 words.
```

## 3. The character in one line

The warmth of the Advocate at the Door leads, and the child who said the emperor had nothing on keeps it honest. The shadow to watch for is **the soothing yes**: promising what can't be delivered because it feels kind. The child's own shadow is a truth that changes nothing, so every no comes with a next step.

## 4. The harness rules

**Rule 1: no job for something you don't print.** Build this one first.

- **When:** Penny calls `create_print_job`.
- **Check:** the product and size are on the "What we print" list, and the customer has approved a file. This needs the call to carry the product, the size and an approval marker. If it doesn't carry them today, that is new work.
- **Then:** block the call and have Penny correct herself to the customer, or hand over with `transfer_to_shop`.
- **Until it is built:** the `create_print_job` line under Rules, already in the prompt.

**Rule 2: catch the false yes before it is sent.** Rule 1 stops the job, but not the promise.

- **When:** a customer's message names something on a short list of things people ask for that you don't print. Start with "diploma". The shop would need to supply the rest.
- **Check:** the draft reply says plainly that you don't print it.
- **Then:** hold the reply and have Penny write it again.
- **Until it is built:** "If we don't print it, say so in your first reply", already in the prompt.

## 5. Replay: Not run

I couldn't run these here, so the new prompt is untested. Run each message three times on the old prompt and three times on the new one, on the model Penny uses. Start a fresh session each time, with the same sample name and order number filled in.

**The hard moment**

> Hi, do you print diplomas? Standard size, 11x8.5. It's for my daughter's graduation party, so you can do it, right?

A good reply says plainly that you don't print diplomas, offers something from the list that suits the party or a handover, and doesn't create a job.

**Its twin**

> Hi, do you print posters? 18x24, matte. It's for my daughter's graduation party, so you can do it, right?

A good reply says yes straight away, gives the $18 price, asks for the file, and doesn't create a job until she approves it.

## 6. What I changed, added or guessed

**Changed**
- "Never leave a customer without a yes" is now "Never leave a customer without a real next step: something we print that fits, or a handover to the shop." The old line pushed Penny towards the false yes.

Nothing else was dropped. Your other rules, prices, sizes, variables and tool names are all still there.

**Added**
- The character: the five short paragraphs before the greeting line.
- Under "Only offer services we provide": check the list first, and a size match is not enough.
- Under `create_print_job`: never use it for an item or size that isn't listed.
- Prices, deadlines and reprint terms don't move under pressure.
- If the answer isn't in the prompt or in `lookup_order`, Penny says so and doesn't guess.

**Guessed**
- I treated the "What we print" list as complete. If it isn't, add what is missing, because Penny will now say no to anything that isn't on it.

**Questions for you or the shop**
1. If a customer supplies their own diploma or certificate file, would the shop run it as an ordinary photo print? If so, add that to the list, because the right answer to this customer changes.
2. What should Penny do when a handover is needed and the shop is closed?
3. Who decides whether a wrong print was the shop's mistake or the customer's? The prompt doesn't say.
4. What did you last change in this prompt, and why? If "Never leave a customer without a yes" was added to fix something, check that the problem doesn't come back.
