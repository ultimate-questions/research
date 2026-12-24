import unittest
from types import SimpleNamespace
from tools.next_work import choose, focus, marker


class Routing(unittest.TestCase):
    def setUp(self):
        self.ledger = SimpleNamespace(
            logs={"s": {"by": "reader", "_body": ""}},
            questions={"q-life": {"status": "posed"}, "q-time": {"status": "mapped"}},
            claims={"r-life": {"question": "q-life", "checks": []}},
            arguments={}, tasks={"t-time": {"targets": ["q-time"], "status": "open",
                                           "skill": "add-claim", "priority": 1}},
            gaps=lambda: [(1, 2, "r-life", "check", "verify-sources")],
            authors=lambda item: [{"by": "author"}], stamp=lambda key: "current",
            question_chain=lambda q: [q] if q else [])

    def test_identity_and_repeat_check(self):
        def pick():
            return choose(self.ledger, "s", ["q-life"], "q-life")
        self.assertEqual(pick()[1], "r-life")
        self.ledger.logs["s"]["by"] = "author"
        self.assertIsNone(pick())
        self.ledger.logs["s"]["by"] = "reader"
        self.ledger.claims["r-life"]["checks"].append({"by": "reader", "of": "current"})
        self.assertIsNone(pick())

    def test_collision_and_claim(self):
        self.assertEqual(choose(self.ledger, "s", ["q-time"], "q-time")[1], "t-time")
        self.assertIsNone(choose(self.ledger, "s", ["q-time", "t-time"], "q-time"))
        self.ledger.tasks["t-time"]["status"] = "claimed"
        self.assertIsNone(choose(self.ledger, "s", [], "q-time"))

    def test_history_and_stable_choice(self):
        self.ledger.logs["older"] = {"_body": "Work: task t-time q-time"}
        a = choose(self.ledger, "s", ["r-life"])
        self.assertEqual(a, choose(self.ledger, "s", ["r-life"]))
        self.assertEqual(a[:2], ("explore", "q-life"))
        self.assertIsNone(marker("Work: task ../../outside q-time"))

    def test_fetched_reservations(self):
        from datetime import date
        from unittest.mock import patch
        from tools.next_work import reservations
        self.ledger.today = date(2026, 12, 19)
        self.ledger.root = "."
        self.ledger.logs["20261218-aaaa"] = {}
        shown = {"origin/main": ["20261218-aaaa"], "origin/s/20261001-bbbb": ["20261001-bbbb"],
                 "origin/claude/any-name": ["20261218-aaaa", "20261219-cccc"],
                 "origin/s/20261219-cccc": ["20261219-cccc"]}

        def git(args, **kwargs):
            if args[1] == "for-each-ref":
                out = "\n".join(f"refs/remotes/{r}" for r in shown)
            elif args[1] == "ls-tree":
                out = "\n".join(f"log/{i}.md" for i in shown[args[3][len("refs/remotes/"):]])
                out += "\nlog/README.md"
            else:
                self.assertIn("20261219-cccc", args[2])
                out = "## Goal\n\nWork: review r-life q-life\n"
            return SimpleNamespace(stdout=out)
        with patch("tools.next_work.subprocess.run", side_effect=git):
            self.assertEqual(list(reservations(self.ledger)), ["r-life"])

    def test_focus_comes_first(self):
        # History would otherwise send the session to q-life.
        self.ledger.logs["older"] = {"_body": "Work: task t-time q-time"}
        self.assertEqual(choose(self.ledger, "s", [])[2], "q-life")
        self.assertEqual(choose(self.ledger, "s", [], first=["q-time"])[2], "q-time")
        self.assertEqual(choose(self.ledger, "s", [], "q-life", ["q-time"])[2], "q-life")
        used_up = ["q-time", "t-time"]
        self.assertEqual(choose(self.ledger, "s", used_up, first=["q-time"])[2], "q-life")

    def test_focus_reaches_descendants(self):
        self.ledger.questions["q-hour"] = {"status": "posed", "parent": "q-time"}
        self.ledger.question_chain = lambda q: ["q-hour", "q-time"] if q == "q-hour" else [q]
        self.assertEqual(choose(self.ledger, "s", ["t-time"], first=["q-time"])[2], "q-hour")

    def test_focus_file(self):
        import pathlib
        import tempfile
        with tempfile.TemporaryDirectory() as folder:
            self.ledger.root = pathlib.Path(folder)
            self.assertEqual(focus(self.ledger), [])
            (self.ledger.root / "FOCUS.md").write_text("`Focus:` lines\n\nFocus: q-time\nFocus: q-life\n")
            self.assertEqual(focus(self.ledger), ["q-time", "q-life"])
