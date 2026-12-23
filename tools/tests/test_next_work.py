import unittest
from types import SimpleNamespace
from tools.next_work import choose, marker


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
        refs = ["refs/remotes/origin/s/20261218-aaaa",
                "refs/remotes/origin/s/20261001-bbbb",
                "refs/remotes/upstream/s/20261219-cccc"]
        with patch("tools.next_work.subprocess.run", side_effect=[
                SimpleNamespace(stdout="\n".join(refs)),
                SimpleNamespace(stdout="## Goal\n\nWork: review r-life q-life\n")]):
            self.assertEqual(list(reservations(self.ledger)), ["r-life"])
