---
name: ai-waiting
description: >-
  Find who is waiting for an answer from the user across all their inboxes,
  including messages they opened and forgot. Use when the user says "who is waiting
  for me", "who did I forget to answer", "check my messages", "any unread", or runs
  /ai-waiting.
---

# ai-waiting

Shared rules: `../ai-connect/pluggzy.md`.

## 1. Look everywhere

- `list_chats` merges every inbox, newest first. Follow `next_cursor` until you are
  14 days back, or the period the user gave.
- **Don't stop at `unread: true`.** The people we forget are in the conversations
  that were opened and never answered.
- For each conversation in the period, `get_messages` with `limit: 5` and
  `images: false`. For Gmail and Outlook, `email_read` with the `thread_id`.
- Skip newsletters, receipts, notifications and "no reply" addresses. In a group,
  keep it only if somebody spoke to the user.

A lot of conversations? Start with the last 7 days, give the result, and offer the
rest.

## 2. Sort

Write what you read to a JSON file, like `examples/chats.json` in this repo: `name`,
`app`, and the last `messages` with `from` (`me` or `them`), `at` and `text`. Then
run `python3 waiting.py chats.json` from this folder. It keeps the conversations
where the last word is theirs, puts the longest wait first, and hides phone numbers.

Delete the file when you are done: it contains private messages. No Python? Sort by
hand and hide the numbers yourself.

## 3. Read what is left

The script knows who spoke last. It doesn't know if an answer is needed. Take out
"thanks!", "ok, see you there" and thumbs up, and say how many you took out.

Keep somebody even after a "thanks" if the user had promised something.

## 4. Show it

One line each: who, where, since when, what they want in your words.

```
4 PEOPLE ARE WAITING   3 apps

1  Marc      Gmail      5 days   the price for 40 chairs
2  Sofia     WhatsApp   3 days   does Thursday still work?
3  Camille   Instagram  2 days   is it available?   reply window closes Thursday
4  Leo       WhatsApp   today    a "got it" for the signed file

Took out 6 that only said thanks. Couldn't read: Telegram, reconnect it.

Want me to draft the answers?
```

If a reply window is about to close, that person goes first.

Don't send anything here, don't mark anything as read. Answers are `/ai-reply`.
