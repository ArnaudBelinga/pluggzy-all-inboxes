---
name: ai-reply
description: >-
  Draft answers to the people waiting, in the user's own voice, then send the ones
  they approve. Use when the user says "draft the answers", "reply to Sofia",
  "answer everybody", "what should I say to them", or runs /ai-reply.
---

# ai-reply

Shared rules: `../ai-connect/pluggzy.md`. Sending needs the gate in part 5, every
time.

## 1. Understand before writing

Read enough of the conversation to know what was already said. An open question
from last month? A promise? A file you should open with `get_attachment`?

**Voice:** use the notes made by `/ai-voice` if they exist. Otherwise read the
user's last ten messages on that same app. People don't write the same way on
WhatsApp and by email.

## 2. Ask only what you can't know

A price, a date, a yes or a no: those belong to the user. Put all the questions in
one message, for all the drafts together:

```
Before I write:
Marc     what price for 40 chairs, and by when?
Sofia    does Thursday still work for you?
```

## 3. Write

- Answer the question in the first sentence.
- Same length as they usually write. A six word question doesn't need three
  paragraphs.
- Late answer? One short "sorry for the wait", without a story.
- If the user doesn't have the answer yet, say when they will: "I'll send it
  tonight" keeps a client. Only with a time the user gave.
- The other person's language, unless the user always answers in another one.

## 4. Show all of them

```
1  MARC    Gmail, from your work address, 1 person in copy
   Hi Marc, sorry for the wait. For 40 chairs it's {{price}}, delivered in...

2  SOFIA   WhatsApp
   yes thursday is perfect, 3pm at the workshop?

Say "send 2", or tell me what to change. Marc needs a price first.
```

Never send a text that still has a `{{blank}}`.

## 5. Send, then report

One at a time, only the approved ones. For an email, the user can prefer a draft in
their mailbox: `email_draft`, after they ask for it.

```
SENT      Sofia
QUEUED    Leo, goes at 9:12, Pluggzy spaces messages out
WAITING   Marc, I still need the price
```

A queued message can be stopped with `cancel_queued_send`.
