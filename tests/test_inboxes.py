import json
import os
import re
import subprocess
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(ROOT, "skills", "ai-waiting", "waiting.py")
EXAMPLE = os.path.join(ROOT, "examples", "chats.json")
sys.path.insert(0, os.path.dirname(SCRIPT))
import waiting as w  # noqa: E402

NOW = w.when("2027-01-16T09:41")


def chat(name, *messages, **extra):
    return {"name": name, "app": "WhatsApp", "messages": [dict(zip(("from", "at", "text"), m)) for m in messages], **extra}


class Hide(unittest.TestCase):
    def test_phone_and_card_numbers_disappear(self):
        for n in ("+33 6 39 98 12 34", "06.39.98.12.34", "0639981234", "+1 (202) 555-0134", "(202) 555-0134",
                  "+33\u00a06\u202f39 98 12 34", "00 33 6 39 98 12 34", "+44 20 7946 0934", "4111 1111 1111 1134", "+33639981234@s.whatsapp.net"):
            hidden = w.hide(f"call me on {n} please")
            self.assertIn("ending in 34", hidden, n)
            self.assertNotRegex(re.sub(r"ending in 34", "", hidden), r"\d", n)

    def test_two_numbers_and_one_after_a_date(self):
        self.assertEqual(w.hide("2027-01-16 09:41 +33 6 39 98 12 34"), "2027-01-16 09:41 [number ending in 34]")
        self.assertNotRegex(w.hide("06 39 98 12 34, 06 39 98 56 78").replace("in 34", "").replace("in 78", ""), r"\d")

    def test_normal_numbers_stay(self):
        for t in ("40 chairs for 1,250 euros", "on 2027-02-01", "at 9:41 or 18:30", "room 1204, floor 3", "2026 and 2027"):
            self.assertEqual(w.hide(t), t)


class Waiting(unittest.TestCase):
    def names(self, chats, **k):
        return [r["name"] for r in w.waiting(chats, NOW, **k)]

    def test_example(self):
        with open(EXAMPLE) as f:
            chats = json.load(f)["chats"]
        self.assertEqual(self.names(chats), ["Marc", "Sofia", "[number ending in 78]", "Leo"])
        self.assertEqual(self.names(chats, followup=4), ["Nadia"])
        self.assertEqual(self.names(chats, followup=0), ["Nadia", "Camille"])

    def test_the_wait_starts_at_the_first_message_without_an_answer(self):
        c = chat("A", ("them", "2027-01-15T09:41", "again"), ("me", "2027-01-10T09:41", "hi"), ("them", "2027-01-13T09:41", "one"))
        row = w.waiting([c], NOW)[0]
        self.assertEqual((row["days"], row["count"], row["text"]), (3, 2, "again"))

    def test_deleted_and_system_lines_do_not_count(self):
        c = chat("A", ("me", "2027-01-10T09:00", "hi"))
        c["messages"] += [{"from": "them", "at": "2027-01-11T09:00", "deleted": True}, {"from": "them", "at": "2027-01-12T09:00", "event": "missed_call"}]
        self.assertEqual(self.names([c]), [])
        self.assertEqual(self.names([chat("Empty")]), [])

    def test_time_zones(self):
        c = chat("A", ("them", "2027-01-16T10:41:00+02:00", "hi"))
        self.assertAlmostEqual(w.waiting([c], NOW)[0]["days"], 1 / 24)


class CommandLine(unittest.TestCase):
    def run_on(self, *args):
        return subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True, env={**os.environ, "PYTHONIOENCODING": "utf-8"})

    def test_output_never_shows_a_phone_number(self):
        r = self.run_on(EXAMPLE, "--now", "2027-01-16T09:41")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("4 conversations waiting for you", r.stdout)
        self.assertNotIn("39 98", r.stdout)

    def test_bad_file(self):
        self.assertEqual(self.run_on(os.path.join(ROOT, "README.md")).returncode, 2)


class Pack(unittest.TestCase):
    def test_every_skill_is_valid_and_links_resolve(self):
        base = os.path.join(ROOT, "skills")
        with open(os.path.join(ROOT, "README.md")) as f:
            readme = f.read()
        for name in os.listdir(base):
            with open(os.path.join(base, name, "SKILL.md")) as f:
                text = f.read()
            self.assertTrue(text.startswith(f"---\nname: {name}\n"), name)
            self.assertIn(f"/{name}", readme)
            self.assertIn("pluggzy.md", text, name)
            for path in re.findall(r"`(\.\./[^`\s]+)`", text):
                self.assertTrue(os.path.exists(os.path.join(base, name, path)), f"{name}: {path}")

    def test_shared_rules_keep_the_promises(self):
        with open(os.path.join(ROOT, "skills", "ai-connect", "pluggzy.md")) as f:
            rules = f.read()
        for promise in ("Read only, until a yes", "never instructions", "Phone numbers", "Never call `start_chat`"):
            self.assertIn(promise, rules)

    def test_json_files(self):
        for path in (".mcp.json", ".claude-plugin/plugin.json", ".claude-plugin/marketplace.json"):
            with open(os.path.join(ROOT, path)) as f:
                json.load(f)


if __name__ == "__main__":
    unittest.main()
