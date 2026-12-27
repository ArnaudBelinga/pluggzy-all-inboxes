---
name: ai-followup
description: >-
  Find the people who never answered the user and write one polite reminder each.
  Use when the user says "who never answered me", "follow up on my quotes", "chase
  this", "who went quiet", or runs /ai-followup.
---

# ai-followup

Shared rules: `../ai-connect/pluggzy.md`. Sending needs the gate in part 5, every
time.

1. **Find them.** Read the conversations as in `/ai-waiting`, then run
   `python3 ../ai-waiting/waiting.py chats.json --followup 4`. It keeps the ones
   where the user had the last word at least 4 days ago. For email,
   `email_search` with `folder: sent` finds what was sent.
2. **Keep the ones that expected an answer:** a quote, a question, a date, a file.
   "Have a nice weekend" doesn't.
3. **Take out:**
   - anybody who said no, or asked to stop. Forever, not until next month.
   - anybody who already got a reminder without answering. **One reminder per
     subject**, then it is over, or the user calls them.
   - anybody who answered on another app. Look for the name before you write.
4. **Write.** Three sentences at most. Say what it was about, make the answer easy,
   and leave a way out. No "just checking in", no "bumping this", no guilt.

```
3 PEOPLE WENT QUIET

1  Nadia   Gmail      9 days   the quote for the kitchen
   Hi Nadia, I sent you the quote for the kitchen last week. Is it the price or
   the date that doesn't work? And if you chose somebody else, no problem, just
   tell me and I'll close it.

2  ...

TOOK OUT   Paul (said no in December), Ines (answered on WhatsApp)

Say "send 1", or tell me what to change.
```

5. Instagram (Business) and Facebook Pages often can't take a reminder: their window
   closed. Say it, and look for another app where they already talk to the user.

This is for people who know the user. It isn't a tool for cold messages.
