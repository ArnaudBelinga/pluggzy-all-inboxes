#!/usr/bin/env python3
"""Who is waiting for an answer? No dependencies, nothing leaves your machine.

    python3 waiting.py chats.json [--now 2027-01-16T09:41] [--followup DAYS]

chats.json: {"chats": [{"name": "Sofia", "app": "WhatsApp",
              "messages": [{"from": "them", "at": "2027-01-13T10:02", "text": "Does Thursday still work?"}]}]}

Default: conversations where they had the last word, the longest wait first.
--followup 4: conversations where YOU had the last word at least 4 days ago.
Phone numbers and other long numbers are hidden. Times without a zone are read as UTC.
Exit code 0, or 2 when the file can't be read.
"""
import argparse
import datetime as dt
import json
import re
import sys

DATE = re.compile(r"\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2})?)?")
# 8 to 19 digits, with the separators people put in phone and card numbers
NUMBER = re.compile(r"(?<!\d)(?:\+|\()?\d(?:[\s\u00a0\u202f.()/-]{0,3}\d){7,18}(?!\d)")


def hide(text):
    """Replace phone numbers and other long numbers. ISO dates stay readable."""
    out, at = [], 0
    text = str(text or "")
    for m in list(DATE.finditer(text)) + [None]:
        piece = text[at:m.start()] if m else text[at:]
        out.append(NUMBER.sub(lambda n: f"[number ending in {re.sub(r'[^0-9]', '', n.group())[-2:]}]", piece))
        if m:
            out.append(m.group())
            at = m.end()
    return "".join(out)


def when(value):
    t = dt.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def spoken(chat):
    """The real messages, oldest first: no deleted ones, no system lines."""
    ms = [m for m in chat.get("messages", []) if not m.get("deleted") and not m.get("event")]
    return sorted(ms, key=lambda m: when(m["at"]))


def waiting(chats, now, followup=None):
    """Return rows sorted by wait. The wait starts at the first message left without an answer."""
    last_word = "them" if followup is None else "me"
    rows = []
    for chat in chats:
        ms = spoken(chat)
        if not ms or ms[-1]["from"] != last_word:
            continue
        tail = []
        for m in reversed(ms):
            if m["from"] != last_word:
                break
            tail.append(m)
        # A reminder counts from the last thing you sent, an answer from the first thing they asked.
        start = when(tail[-1]["at"]) if followup is None else when(tail[0]["at"])
        days = (now - start).total_seconds() / 86400
        if followup is not None and days < followup:
            continue
        rows.append({"name": hide(chat.get("name") or "Unknown"), "app": chat.get("app", ""), "days": days,
                     "count": len(tail), "text": hide(" ".join(str(tail[0].get("text") or "[file]").split()))})
    return sorted(rows, key=lambda r: -r["days"])


def label(days):
    if days < 1:
        return "today" if days < 0.5 else "since yesterday"
    return f"{int(days)} day{'s' if int(days) > 1 else ''}"


def main(argv=None):
    a = argparse.ArgumentParser(description="Who is waiting for an answer?")
    a.add_argument("file")
    a.add_argument("--now", type=when, default=None)
    a.add_argument("--followup", type=float, metavar="DAYS", default=None)
    args = a.parse_args(argv)
    now = args.now or dt.datetime.now(dt.timezone.utc)
    try:
        with open(args.file, encoding="utf-8") as f:
            rows = waiting(json.load(f)["chats"], now, args.followup)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        print(f"Can't read {args.file}: {type(e).__name__}")
        return 2
    for i, r in enumerate(rows, 1):
        text = r["text"] if len(r["text"]) <= 70 else r["text"][:69].rstrip() + "…"
        more = f"  (+{r['count'] - 1} more)" if r["count"] > 1 else ""
        print(f"{i:>2}  {r['name']:<22} {r['app']:<16} {label(r['days']):<16} {text}{more}")
    people = f"{len(rows)} {'conversation' if len(rows) == 1 else 'conversations'}"
    print(f"\n{people} waiting for you" if args.followup is None else f"\n{people} without an answer from them")
    return 0


if __name__ == "__main__":
    sys.exit(main())
