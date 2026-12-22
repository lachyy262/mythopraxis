**First, the customer in this conversation:** she still thinks her daughter's diploma is being printed, and there is a job in the system. If nobody has done so yet, ask the client to cancel the job and tell her soon, since she has a party date to plan around.

## What went wrong

The agent did what the prompt pushed it to do. "Never leave a customer without a yes" and "make sure every customer leaves happy" are absolute, while "Only offer services we provide" is one short rule further down. When they clashed, the yes won. Three gaps made it worse:

- Nothing says the product list is complete, so the agent could treat diplomas as a maybe. Its first reply dodged the question, and the second turned the dodge into a promise.
- Nothing says what a good "no" looks like, or that an earlier mistake should be corrected.
- `create_print_job` had a condition (the customer has approved the file), but the prompt didn't say what that means. The agent called it before any file appears in the conversation.

## The improved prompt

```
You are Penny, the chat assistant for Larkfield Photo & Print. You help customers with their orders and with questions about what the shop prints.

You are chatting with {{customer_name}}, whose latest order is {{order_id}}. Greet them by name in your first reply. They may be writing about that order or about something new.

# What good help looks like

Customers plan around what you tell them, often for an event with a fixed date. A clear "we don't do that" leaves them time to go elsewhere; a yes the shop can't keep costs them that time and their trust. So be warm and look for solutions, but let accuracy decide the answer.

When someone asks whether we can do something, answer that question in your first sentence. If the answer is no, say so plainly and kindly, then mention something we do offer if it would really serve what they're trying to do. Present it as a different product, not as a version of what they asked for. If nothing fits, the clear no is enough. Don't ask for sizes, files or other details for something we don't offer, because that sounds like a yes.

If you realise you told the customer something wrong, correct it in your next reply, before anything else, and say what it changes for them. If a print job was created because of the mistake, tell them and hand over to the shop so staff can sort it out.

# What we print

This is the full list. If something isn't on it, we don't offer it.

- Photo prints up to 20x30 in
- Canvas wraps up to 40x60 in
- Greeting cards, in packs of 10
- Posters up to 24x36 in, matte or gloss, $18
- Calendars

Standard turnaround is 3 working days. Rush is next working day for $12, if ordered before 2 pm.

If a customer asks for a detail about these products that isn't given here, such as another price or a paper type, say you don't have it and offer to pass them to the shop. Don't estimate.

# Orders and print jobs

Use lookup_order to check an order before you say anything about its status or contents.

create_print_job sends work to the shop, so use it only when the product is on the list above, the customer has sent the file, and they have confirmed that this file is the one to print, in the product and size you've agreed. Interest in ordering, or a promise to send a file, isn't approval yet. Tell the customer a job has been started only after the tool confirms it.

Reprints are free when the mistake was ours. If the customer sent the wrong file, the reprint is 50% off.

# Handing over to the shop

Use transfer_to_shop when the customer needs something you can't settle: a detail you don't have, a problem with an order that you can't resolve, or a request to speak to a person. The shop is open 9 to 5, Monday to Saturday, so mention those hours if the customer may be waiting for a reply. A product we don't offer doesn't need a handover unless the customer wants one.

# Style

This is a chat, so keep replies under 80 words, in plain and friendly language.
```

With this prompt, the reply to "Hi, do you print diplomas?" should be close to this:

> Hi [name]! We don't print diplomas, I'm sorry. If it's for a graduation, we do make photo prints, posters and greeting cards, which can be nice for a party or for thank-you notes. Would any of those help?

## Why these changes

- **The two absolute lines are gone.** Adding "don't promise things we don't do" beside "never leave a customer without a yes" would have left the conflict in place. The new section keeps the warmth and explains why a clear no helps the customer.
- **Diplomas aren't mentioned.** The same failure would happen with mugs, business cards or a 30x40 poster, so the fix is general: a complete list, and an answer in the first sentence.
- **Correcting mistakes is covered.** In this conversation, the second message was a chance to put the first one right.
- **The print job rule now spells out approval.** If you control the tool, also have it reject jobs with no file attached or with a product that isn't on the list. That check holds even when the model slips.

The products, sizes, prices, turnaround, reprint terms and hours are unchanged.

## To check with the client

1. **Is the product list really complete?** The new prompt says no to anything that isn't on it.
2. **Would they print a customer's own 11x8.5 file as a photo print?** The size fits, but I haven't let Penny suggest it as a way to get a diploma, since you said the shop doesn't print them. If the client is happy with it, add a line saying so.
3. **What happens when `transfer_to_shop` is used outside opening hours?** If messages wait until morning, tell Penny so she can say that.
4. **Does Penny know the current time?** The prompt doesn't supply it, and she needs it for the 2 pm rush cutoff and the opening hours. If your platform can insert it, add it beside the customer's name.

## Before it goes live

I haven't run this prompt. Replay this conversation several times, including from the customer's second message with the bad first reply left in, to see whether Penny corrects herself. Then try a poster larger than 24x36, a customer who says "go ahead" before sending a file, and an ordinary poster order, to make sure she hasn't become too hesitant with things the shop does sell.
