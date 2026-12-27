---
name: ai-voice
description: >-
  Learn how the user writes on each app and keep short notes, so the drafts sound
  like them. Use when the user says "write like me", "learn my style", "that
  doesn't sound like me", or runs /ai-voice.
---

# ai-voice

Shared rules: `../ai-connect/pluggzy.md`.

1. Ask which conversations you can read for this. Work only is a good default.
2. **LIVE:** `get_messages`, about thirty messages from the user on each app, with
   different people. Only the ones where `from` is `me`. **PASTE:** ask for ten.
3. Write down habits, never content:

```
MY VOICE

WHATSAPP    lower case, no full stop, two or three short messages in a row.
            "yep", "perfect", one emoji at most
EMAIL       "Hi + first name", no "I hope you are well". Signs with the first name
            only. Says no in the first line, then why
LINKEDIN    longer, asks a question at the end
ALWAYS      gives a time, not "soon". Says sorry once
NEVER       "kindly", "per my last email", three exclamation marks
LANGUAGES   French with clients in France, English with everybody else
```

4. Show it and ask what is wrong. What people think they write and what they write
   are different, so show two short examples from their own messages when they
   doubt.
5. Tell them where to keep it: a `voice.md` in their project, the project
   instructions in Claude or ChatGPT, or the start of a chat. Ask before you write
   the file.

**The notes hold no names, no numbers, no clients and no quotes from other people.**
Somebody could read that file one day.

When the user changes a draft, look at what they changed. The same change twice?
Offer to add it to the notes.
