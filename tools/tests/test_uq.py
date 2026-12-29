"""Tests for tools/uq.py. Run: python3 -m unittest discover -s tools/tests"""
import contextlib
import datetime
import io
import pathlib
import shutil
import subprocess
import sys
import tempfile
import unittest

import yaml

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
import uq  # noqa: E402

TODAY = datetime.date(2027, 1, 10)
S1, S2, S3, S4 = "20270101-aaaa", "20270102-bbbb", "20270103-cccc", "20270104-dddd"
S5 = "20270301-eeee"
NEW = "20270110-ffff"           # a session that a change under review adds
OWNER = {S1: "alice", S2: "alice", S3: "bob", S4: "carol", S5: "bob", NEW: "bob"}
NOTE = "Opened the source and compared every figure."


def day(sid):
    return "%s-%s-%s" % (sid[:4], sid[4:6], sid[6:8])


class Mini:
    """A throwaway ledger: three contributors, five sessions, one question, one source."""

    def __init__(self):
        self.root = pathlib.Path(tempfile.mkdtemp(prefix="uq-test-"))
        for d in ("questions", "claims/test", "arguments", "forecasts", "tasks", "sources",
                  "assessments", "constraints", "log", "calc", "formal", "contributors"):
            (self.root / d).mkdir(parents=True)
        for who in ("alice", "bob", "carol"):
            (self.root / "contributors" / (who + ".yaml")).write_text("role: tester\n")
        for sid in (S1, S2, S3, S4, S5):
            self.start(sid)
        (self.root / "sources" / "s.yaml").write_text("paper1: {cite: A paper}\n")
        self.item("questions", {"id": "q-test", "title": "Is it so?", "parent": None,
                                "type": "empirical", "decidability": "now", "status": "posed",
                                "priority": 1, "resolution": "An observation."})

    def close(self):
        shutil.rmtree(self.root)

    def start(self, sid, body="log"):
        (self.root / "log" / (sid + ".md")).write_text(
            "---\nsession: %s\nby: %s\ndate: %s\n---\n\n%s\n" % (sid, OWNER[sid], day(sid), body))

    def path(self, folder, iid):
        return self.root / folder / (iid + ".md")

    def item(self, folder, meta, body="body"):
        self.path(folder, meta["id"]).write_text(
            "---\n" + yaml.safe_dump(meta, sort_keys=False) + "---\n\n" + body + "\n")

    def created(self, session=S1):
        return {"session": session, "by": OWNER[session], "date": day(session)}

    def record(self, iid="r-one", statement="The paper reports 5.", locator="Table 1", session=S1):
        ev = {"source": "paper1"}
        if locator:
            ev["locator"] = locator
        self.item("claims/test", {"id": iid, "kind": "record", "question": "q-test",
                                  "statement": statement, "evidence": [ev],
                                  "created": self.created(session), "checks": []})

    def hyp(self, iid, session=S1, cruxes=("something",), **extra):
        meta = {"id": iid, "kind": "hypothesis", "question": "q-test",
                "statement": "Proposition %s holds." % iid, "evidence": [],
                "cruxes": list(cruxes), "created": self.created(session), "checks": []}
        meta.update(extra)
        self.item("claims/test", meta)

    def update(self, folder, iid, **changes):
        meta, body = uq.read_item(self.path(folder, iid))
        meta.update(changes)
        self.item(folder, meta, body)

    def add_check(self, folder, iid, ctype, result, session, fresh=False, stamp=None):
        meta, body = uq.read_item(self.path(folder, iid))
        check = {"type": ctype, "result": result, "of": stamp or self.ledger().review_stamp(iid),
                 "session": session, "by": OWNER[session], "date": day(session), "note": NOTE}
        if fresh:
            check["fresh_context"] = True
        meta["checks"] = (meta.get("checks") or []) + [check]
        self.item(folder, meta, body)

    def assess(self, session, entries, **top):
        """entries: {target: p} or {target: dict}. Stamps are filled in."""
        led = self.ledger()
        rows = []
        for target, val in entries.items():
            e = dict(val) if isinstance(val, dict) else {"p": val}
            key = "forecast" if target.startswith("fc-") else "claim"
            row = {key: target, "of": e.pop("of", led.stamp(target)), "p": e.pop("p")}
            if key == "claim":
                row["blind"] = e.pop("blind", False)
                row["rationale"] = "A reason that is long enough to count."
            row.update(e)
            rows.append(row)
        data = {"session": session, "by": OWNER[session], "date": day(session),
                "method": "Test estimates typed by a person.", "entries": rows}
        data.update(top)
        (self.root / "assessments" / (session + ".yaml")).write_text(
            yaml.safe_dump({k: v for k, v in data.items() if v is not None}, sort_keys=False))

    def constraints(self, items):
        (self.root / "constraints" / "c.yaml").write_text(yaml.safe_dump(items))

    def lean(self, text, name="T.lean"):
        (self.root / "formal" / name).write_text(text)

    def argument(self, iid, premises, conclusion, theorem="t", file="formal/T.lean", session=S1):
        self.item("arguments", {
            "id": iid, "title": "An argument", "question": "q-test", "logic": "propositional",
            "premises": [p if isinstance(p, dict) else {"claim": p} for p in premises],
            "conclusion": conclusion, "formal": {"file": file, "theorem": theorem},
            "created": self.created(session), "checks": []})

    def ledger(self, **kw):
        return uq.Ledger(self.root, today=TODAY, **kw)

    def cli(self, *argv):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = uq.main(["--root", str(self.root)] + list(argv))
        return code, buf.getvalue()


class Base(unittest.TestCase):
    def setUp(self):
        self.m = Mini()
        self.addCleanup(self.m.close)

    def level(self, iid):
        led = self.m.ledger()
        self.assertEqual(led.errors, [])
        return led.levels[iid][0]


class RecordLevels(Base):
    def test_no_locator_is_l0(self):
        self.m.record(locator=None)
        self.assertEqual(self.level("r-one"), 0)

    def test_locator_is_l1(self):
        self.m.record()
        self.assertEqual(self.level("r-one"), 1)

    def test_self_check_counts_for_nothing(self):
        self.m.record()
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S1)
        self.assertEqual(self.level("r-one"), 1)

    def test_fresh_context_is_l2(self):
        self.m.record()
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S1, fresh=True)
        self.assertEqual(self.level("r-one"), 2)

    def test_other_session_needs_a_red_team_for_l3(self):
        self.m.record()
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S2)
        self.assertEqual(self.level("r-one"), 2)
        self.m.add_check("claims/test", "r-one", "red-team", "pass", S2)
        self.assertEqual(self.level("r-one"), 3)

    def test_other_contributor_plus_red_team_is_l4(self):
        self.m.record()
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S3)
        self.assertEqual(self.level("r-one"), 2)
        self.m.add_check("claims/test", "r-one", "red-team", "pass", S4)
        self.assertEqual(self.level("r-one"), 4)

    def test_fail_blocks_until_a_later_pass(self):
        self.m.record()
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S2)
        self.m.add_check("claims/test", "r-one", "source-verified", "fail", S3)
        self.assertEqual(self.level("r-one"), 1)
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S3)
        self.assertEqual(self.level("r-one"), 1)
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S4)
        self.assertEqual(self.level("r-one"), 2)

    def test_an_author_cannot_clear_someone_elses_fail(self):
        self.m.record()
        self.m.add_check("claims/test", "r-one", "source-verified", "fail", S3)
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S1)
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S1, fresh=True)
        led = self.m.ledger()
        self.assertEqual(led.levels["r-one"][0], 1)
        self.assertIn("failed check", led.levels["r-one"][1])

    def test_changing_the_cited_source_voids_a_check(self):
        self.m.record()
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S3)
        self.assertEqual(self.level("r-one"), 2)
        (self.m.root / "sources" / "s.yaml").write_text("paper1: {cite: Another paper entirely}\n")
        self.assertEqual(self.m.ledger().levels["r-one"][0], 1)

    def test_editing_after_a_check_voids_it(self):
        self.m.record()
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S3)
        self.assertEqual(self.level("r-one"), 2)
        self.m.update("claims/test", "r-one", statement="The paper reports 50.")
        led = self.m.ledger()
        self.assertEqual(led.levels["r-one"][0], 1)
        self.assertTrue(any("earlier version" in w for w in led.warnings))

    def test_rewrapping_does_not_void_a_check(self):
        self.m.record()
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S3)
        self.m.update("claims/test", "r-one", statement="The  paper\nreports   5.")
        self.assertEqual(self.level("r-one"), 2)

    def test_reviser_cannot_approve_own_revision(self):
        self.m.record()
        self.m.update("claims/test", "r-one", statement="The paper reports 6.", revisions=[
            {"session": S3, "by": "bob", "date": "2027-01-03", "note": "Corrected the figure."}])
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S3)
        self.assertEqual(self.level("r-one"), 1)
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S4)
        self.assertEqual(self.level("r-one"), 2)

    def test_check_without_stamp_is_an_error(self):
        self.m.record()
        self.m.update("claims/test", "r-one", checks=[{
            "type": "source-verified", "result": "pass", "session": S3, "by": "bob",
            "date": "2027-01-05", "note": NOTE}])
        self.assertTrue(any(".of is missing" in e for e in self.m.ledger().errors))

    def test_wrong_check_type_is_an_error(self):
        self.m.record()
        self.m.add_check("claims/test", "r-one", "faithfulness", "pass", S3)
        self.assertTrue(any("type must be one of" in e for e in self.m.ledger().errors))

    def test_unknown_source_is_an_error(self):
        self.m.record()
        self.m.update("claims/test", "r-one", evidence=[{"source": "nope", "locator": "p. 1"}])
        self.assertTrue(any("sources/" in e for e in self.m.ledger().errors))

    def test_unfinished_template_is_an_error(self):
        self.m.record(statement="TODO what the source reports.")
        self.assertTrue(any("TODO" in e for e in self.m.ledger().errors))

    def test_unknown_session_is_an_error(self):
        self.m.record()
        self.m.update("claims/test", "r-one",
                      created={"session": "20270109-zzzz", "by": "alice", "date": "2027-01-09"})
        self.assertTrue(any("has no log/" in e for e in self.m.ledger().errors))


class ComputedLevels(Base):
    def setUp(self):
        super().setUp()
        (self.m.root / "calc" / "x.py").write_text('import json\nprint(json.dumps({"x": 42.0}))\n')

    def computed(self, value):
        self.m.item("claims/test", {
            "id": "c-x", "kind": "computed", "question": "q-test", "statement": "x is 42.",
            "calc": {"script": "calc/x.py", "key": "x", "value": value}, "depends_on": [],
            "created": self.m.created(), "checks": []})

    def test_matching_script_is_l2(self):
        self.computed(42)
        self.assertEqual(self.level("c-x"), 2)

    def test_arithmetic_cannot_clear_a_failed_model_review(self):
        self.computed(42)
        self.m.add_check("claims/test", "c-x", "red-team", "fail", S3)
        self.assertEqual(self.level("c-x"), 1)
        self.m.add_check("claims/test", "c-x", "red-team", "pass", S4)
        self.assertEqual(self.level("c-x"), 2)

    def test_mismatch_is_an_error(self):
        self.computed(41)
        led = self.m.ledger()
        self.assertTrue(any("calc gives" in e for e in led.errors))
        self.assertEqual(led.levels["c-x"][0], 1)

    def test_level_does_not_depend_on_the_order_of_ids(self):
        # c-a sorts before its input c-x. Both are recomputed by another contributor, so both
        # qualify for the top level whichever is levelled first.
        self.computed(42)
        self.m.item("claims/test", {
            "id": "c-a", "kind": "computed", "question": "q-test", "statement": "x is 42 again.",
            "calc": {"script": "calc/x.py", "key": "x", "value": 42}, "depends_on": ["c-x"],
            "created": self.m.created(), "checks": []})
        self.m.add_check("claims/test", "c-x", "recomputed", "pass", S3)
        self.m.add_check("claims/test", "c-a", "recomputed", "pass", S3)
        self.assertEqual(self.level("c-x"), 4)
        self.assertEqual(self.level("c-a"), 4)

    def test_calculations_that_depend_on_each_other_do_not_hang(self):
        self.computed(42)
        self.m.update("claims/test", "c-x", depends_on=["c-a"])
        self.m.item("claims/test", {
            "id": "c-a", "kind": "computed", "question": "q-test", "statement": "x is 42 again.",
            "calc": {"script": "calc/x.py", "key": "x", "value": 42}, "depends_on": ["c-x"],
            "created": self.m.created(), "checks": []})
        led = self.m.ledger()
        self.assertIn("c-a", led.levels)
        self.assertIn("c-x", led.levels)

    def pair(self, first, second):
        """A fresh ledger in which two calculations with the same review depend on each other."""
        m = Mini()
        self.addCleanup(m.close)
        (m.root / "calc" / "x.py").write_text('import json\nprint(json.dumps({"x": 42.0}))\n')
        for iid, dep in ((first, second), (second, first)):
            m.item("claims/test", {
                "id": iid, "kind": "computed", "question": "q-test", "statement": "x is 42.",
                "calc": {"script": "calc/x.py", "key": "x", "value": 42}, "depends_on": [dep],
                "created": m.created(), "checks": []})
        for iid in (first, second):
            m.add_check("claims/test", iid, "recomputed", "pass", S3)
        return m.ledger()

    def test_a_cycle_of_inputs_is_an_error_and_its_members_get_the_same_level(self):
        # The second pair differs from the first only in an id that sorts on the other side of
        # c-a. Neither the error nor the level may depend on that.
        for first, second in (("c-a", "c-x"), ("c-a", "c-0")):
            led = self.pair(first, second)
            for start, other in ((first, second), (second, first)):
                want = "depends_on forms a cycle: %s -> %s -> %s" % (start, other, start)
                self.assertEqual(sum(want in e for e in led.errors), 1, led.errors)
            self.assertEqual(led.levels[first][0], 3)
            self.assertEqual(led.levels[second][0], 3)
            self.assertIn("cycle", led.levels[first][1])

    def test_a_calculation_cannot_be_its_own_input(self):
        self.computed(42)
        self.m.update("claims/test", "c-x", depends_on=["c-x"])
        led = self.m.ledger()
        self.assertTrue(any("depends_on forms a cycle: c-x -> c-x" in e for e in led.errors),
                        led.errors)

    def test_a_hypothesis_cannot_be_an_input(self):
        self.m.hyp("h-one")
        self.computed(42)
        self.m.update("claims/test", "c-x", depends_on=["h-one"])
        self.m.add_check("claims/test", "c-x", "recomputed", "pass", S3)
        led = self.m.ledger()
        self.assertTrue(any("depends_on names the hypothesis 'h-one'" in e for e in led.errors),
                        led.errors)
        self.assertEqual(led.levels["c-x"][0], 3)

    def test_components_come_inputs_first_and_keep_a_cycle_together(self):
        edges = {"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": [], "e": ["f"], "f": ["e", "a"]}
        comps = uq.strong_components(["a", "b", "c", "d", "e", "f"], edges)
        self.assertEqual(comps[:4], [["d"], ["b"], ["c"], ["a"]])
        self.assertEqual(sorted(comps[4]), ["e", "f"])
        self.assertEqual(len(comps), 5)

    def test_a_long_chain_of_inputs_does_not_exhaust_the_stack(self):
        n = 5000
        edges = {"n%d" % i: ["n%d" % (i + 1)] for i in range(n - 1)}
        edges["n%d" % (n - 1)] = []
        comps = uq.strong_components(list(edges), edges)
        self.assertEqual(len(comps), n)
        self.assertEqual(comps[0], ["n%d" % (n - 1)])
        self.assertEqual(comps[-1], ["n0"])

    def test_changing_the_script_voids_recomputation(self):
        self.computed(42)
        self.m.add_check("claims/test", "c-x", "recomputed", "pass", S3)
        self.assertEqual(self.level("c-x"), 4)
        (self.m.root / "calc" / "x.py").write_text('import json\nprint(json.dumps({"x": 42.00001}))\n')
        self.assertEqual(self.level("c-x"), 2)

    def test_recomputation_tracks_input_list_and_tolerance(self):
        self.computed(42)
        self.m.record()
        self.m.add_check("claims/test", "c-x", "recomputed", "pass", S2)
        self.assertEqual(self.level("c-x"), 3)
        self.m.update("claims/test", "c-x", depends_on=["r-one"])
        self.assertEqual(self.level("c-x"), 2)
        self.m.add_check("claims/test", "c-x", "recomputed", "pass", S3)
        self.assertEqual(self.level("c-x"), 3)
        self.m.update("claims/test", "c-x",
                      calc={"script": "calc/x.py", "key": "x", "value": 42, "rel_tol": 0.1})
        self.assertEqual(self.level("c-x"), 2)

    def test_nan_does_not_match(self):
        (self.m.root / "calc" / "x.py").write_text('print("{\\"x\\": NaN}")\n')
        self.computed(42)
        self.assertTrue(any("calc gives" in e for e in self.m.ledger().errors))

    def test_script_must_be_deterministic(self):
        (self.m.root / "calc" / "x.py").write_text(
            'import json, os\nprint(json.dumps({"x": 42.0, "pid": os.getpid()}))\n')
        self.computed(42)
        self.assertTrue(any("deterministic" in e for e in self.m.ledger().errors))

    def counting(self):
        """A script that leaves a mark outside its output each time it runs."""
        marks = self.m.root / "marks"
        (self.m.root / "calc" / "x.py").write_text(
            "import json\nopen(%r, 'a').write('x')\nprint(json.dumps({'x': 42.0}))\n" % str(marks))
        self.computed(42)
        return lambda: len(marks.read_text())

    def test_unchanged_script_is_not_rerun(self):
        runs = self.counting()
        self.assertEqual(self.m.ledger().calcs_reused, 0)
        self.assertEqual(runs(), 2)
        led = self.m.ledger()
        self.assertEqual((led.calcs_reused, led.levels["c-x"][0], runs()), (1, 2, 2))
        self.m.ledger(run_calc=False)
        self.assertEqual(runs(), 2)

    def test_fresh_ignores_kept_results(self):
        runs = self.counting()
        self.m.ledger()
        for kept in (self.m.root / uq.CALC_CACHE).iterdir():
            kept.write_text('{"x": 41.0}')
        self.assertTrue(any("calc gives" in e for e in self.m.ledger().errors))
        led = self.m.ledger(fresh_calc=True)
        self.assertEqual((led.errors, led.calcs_reused, runs()), ([], 0, 4))
        self.assertEqual(self.m.ledger().errors, [])

    def test_changed_script_is_rerun(self):
        self.computed(42)
        self.assertEqual(self.m.ledger().errors, [])
        (self.m.root / "calc" / "x.py").write_text('import json\nprint(json.dumps({"x": 41.0}))\n')
        self.assertTrue(any("calc gives" in e for e in self.m.ledger().errors))

    def test_failed_script_is_not_kept(self):
        self.computed(42)
        for body in ("raise SystemExit(1)", "print('no json')", "print('[1]')",
                     "import os, json\nprint(json.dumps({'x': 42, 'p': os.getpid()}))"):
            (self.m.root / "calc" / "x.py").write_text(body + "\n")
            for _ in range(2):
                led = self.m.ledger()
                self.assertTrue(any(e.startswith("calc/x.py: ") for e in led.errors), body)
                self.assertEqual(led.calcs_reused, 0)

    def test_slow_script_is_stopped(self):
        from unittest.mock import patch
        self.computed(42)
        (self.m.root / "calc" / "x.py").write_text("while True: pass\n")
        with patch.object(uq, "CALC_TIMEOUT", 0.5):
            self.assertTrue(any("timed out" in e for e in self.m.ledger().errors))

    def test_tolerance_is_capped(self):
        self.m.item("claims/test", {
            "id": "c-x", "kind": "computed", "question": "q-test", "statement": "x is 1.",
            "calc": {"script": "calc/x.py", "key": "x", "value": 1, "rel_tol": 100},
            "created": self.m.created(), "checks": []})
        self.assertTrue(any("rel_tol" in e for e in self.m.ledger().errors))

    def test_script_must_live_under_calc(self):
        self.m.item("claims/test", {
            "id": "c-x", "kind": "computed", "question": "q-test", "statement": "x is 1.",
            "calc": {"script": "../outside.py", "key": "x", "value": 1},
            "created": self.m.created(), "checks": []})
        self.assertTrue(any("under calc/" in e for e in self.m.ledger().errors))


class HypothesisLevels(Base):
    def test_ladder(self):
        self.m.hyp("h-a")
        self.assertEqual(self.level("h-a"), 0)
        self.m.assess(S1, {"h-a": 0.3})
        self.assertEqual(self.level("h-a"), 1)
        self.m.assess(S2, {"h-a": {"p": 0.2, "blind": True}}, family="human")
        self.assertEqual(self.level("h-a"), 2)
        self.m.assess(S3, {"h-a": {"p": 0.25, "blind": True}}, family="model-a")
        self.assertEqual(self.level("h-a"), 2)          # still needs a red-team pass
        self.m.add_check("claims/test", "h-a", "red-team", "pass", S4)
        self.assertEqual(self.level("h-a"), 3)

    def test_repeated_models_and_unidentified_assessors_do_not_establish_diversity(self):
        self.m.hyp("h-a")
        self.m.add_check("claims/test", "h-a", "red-team", "pass", S4)
        for session in (S1, S2, S3, S4, S5):
            self.m.assess(session, {"h-a": {"p": 0.999, "blind": True}}, family="same-model")
        self.assertEqual(self.level("h-a"), 2)
        self.m.assess(S4, {"h-a": {"p": 0.999, "blind": True}})
        self.assertEqual(self.level("h-a"), 2)
        self.m.assess(S4, {"h-a": {"p": 0.999, "blind": True}}, family="another-model")
        self.assertEqual(self.level("h-a"), 3)  # no challenged support
        self.m.record()
        self.m.add_check("claims/test", "r-one", "source-verified", "pass", S2)
        self.m.add_check("claims/test", "r-one", "red-team", "pass", S3)
        for direction, level in (("context", 3), ("against", 3), ("for", 4)):
            self.m.update("claims/test", "h-a", evidence=[{"item": "r-one", "direction": direction}])
            self.assertEqual(self.level("h-a"), 2)  # changed links require a new review
            self.m.add_check("claims/test", "h-a", "red-team", "pass", S4)
            self.assertEqual(self.level("h-a"), level)

    def test_diversity_needs_two_blind_contributors(self):
        self.m.hyp("h-a", session=S4)
        for s, family in ((S1, "a"), (S2, "b")):
            self.m.assess(s, {"h-a": {"p": 0.3, "blind": True}}, family=family)
        self.m.assess(S3, {"h-a": 0.5}, family="human")
        self.assertFalse(self.m.ledger().pool("h-a")["diverse"])
        for s in (S1, S2, S3):
            self.m.assess(s, {"h-a": {"p": 0.3, "blind": True}}, family="human")
        self.assertTrue(self.m.ledger().pool("h-a")["diverse"])

    def test_family_is_fixed_for_the_session(self):
        self.m.hyp("h-a")
        args = ("assess", "h-a", "--session", S3, "--p", "0.4", "--method", NOTE, "--rationale", NOTE)
        self.assertEqual(self.m.cli(*args, "--family", "two words")[0], 1)
        self.assertEqual(self.m.cli(*args, "--family", "gpt")[0], 0)
        self.assertEqual(self.m.cli(*args, "--replace", "--family", "human")[0], 1)
        self.assertEqual(self.m.ledger().active_assessments("h-a")[0]["family"], "gpt")

    def test_no_cruxes_stays_l0(self):
        self.m.hyp("h-a", cruxes=())
        self.m.assess(S1, {"h-a": 0.3})
        self.assertEqual(self.level("h-a"), 0)

    def test_pool_gives_each_contributor_one_voice(self):
        self.m.hyp("h-a")
        self.m.assess(S1, {"h-a": 0.1})
        self.m.assess(S2, {"h-a": 0.2})
        self.m.assess(S3, {"h-a": 0.9})
        pl = self.m.ledger().pool("h-a")
        self.assertAlmostEqual(pl["p"], 0.525)      # alice counts once, at 0.15
        self.assertEqual((pl["n"], pl["contributors"]), (3, 2))

    def test_the_author_session_is_never_blind(self):
        self.m.hyp("h-a")
        self.m.assess(S1, {"h-a": {"p": 0.3, "blind": True}})
        self.assertEqual(self.m.ledger().pool("h-a")["blind"], 0)

    def test_assessment_file_needs_a_method_and_the_session_date(self):
        self.m.hyp("h-a")
        self.m.assess(S1, {"h-a": 0.3}, method=None)
        self.assertTrue(any("'method'" in e for e in self.m.ledger().errors))
        self.m.assess(S1, {"h-a": 0.3}, date="2026-06-01")
        self.assertTrue(any("'date' must equal" in e for e in self.m.ledger().errors))

    def test_assessing_for_someone_else_is_an_error(self):
        self.m.hyp("h-a")
        self.m.assess(S1, {"h-a": 0.3}, by="bob")
        self.assertTrue(any("belongs to" in e for e in self.m.ledger().errors))

    def test_exponent_notation_is_rejected_with_a_hint(self):
        self.m.hyp("h-a")
        self.m.assess(S1, {"h-a": "1e-1"})
        self.assertTrue(any("written like 0.1" in e for e in self.m.ledger().errors))

    def test_rewording_voids_assessments(self):
        self.m.hyp("h-a")
        self.m.assess(S1, {"h-a": 0.3})
        self.m.update("claims/test", "h-a", statement="A different proposition.")
        led = self.m.ledger()
        self.assertIsNone(led.pool("h-a"))
        self.assertTrue(any("reworded" in w for w in led.warnings))

    def test_supersedes_drops_the_earlier_estimate(self):
        self.m.hyp("h-a")
        self.m.assess(S1, {"h-a": 0.3})
        self.m.assess(S2, {"h-a": {"p": 0.6, "supersedes": S1}})
        led = self.m.ledger()
        self.assertEqual(led.errors, [])
        self.assertEqual([a["p"] for a in led.active_assessments("h-a")], [0.6])

    def test_cannot_supersede_someone_else(self):
        self.m.hyp("h-a")
        self.m.assess(S1, {"h-a": 0.3})
        self.m.assess(S3, {"h-a": {"p": 0.6, "supersedes": S1}})
        self.assertTrue(any("supersedes" in e for e in self.m.ledger().errors))

    def test_same_day_updates_follow_explicit_links_and_reject_cycles(self):
        sid = "20270101-0000"   # sorts before S1
        OWNER[sid] = OWNER[S1]
        self.addCleanup(OWNER.pop, sid)
        self.m.start(sid)
        self.m.hyp("h-a")
        self.m.assess(S1, {"h-a": 0.3})
        self.m.assess(sid, {"h-a": {"p": 0.4, "supersedes": S1}})
        self.assertFalse(self.m.ledger().errors)
        self.assertEqual(self.m.ledger().pool("h-a")["p"], 0.4)
        self.m.assess(S1, {"h-a": {"p": 0.3, "supersedes": sid}})
        self.assertTrue(any("cycle" in e for e in self.m.ledger().errors))

    def test_probability_must_be_open_interval(self):
        self.m.hyp("h-a")
        self.m.assess(S1, {"h-a": 1.0})
        self.assertTrue(any("strictly between" in e for e in self.m.ledger().errors))


class Coherence(Base):
    def violations(self):
        return self.m.ledger().violations

    def test_partition_must_sum_to_one(self):
        for h in ("h-a", "h-b"):
            self.m.hyp(h)
        self.m.constraints([{"type": "partition", "name": "ab", "members": ["h-a", "h-b"]}])
        self.m.assess(S1, {"h-a": 0.5, "h-b": 0.3})
        self.assertTrue(any("partition" in v for v in self.violations()))
        self.m.assess(S1, {"h-a": 0.7, "h-b": 0.3})
        self.assertEqual(self.violations(), [])

    def test_partition_ignored_until_all_members_assessed(self):
        for h in ("h-a", "h-b"):
            self.m.hyp(h)
        self.m.constraints([{"type": "partition", "name": "ab", "members": ["h-a", "h-b"]}])
        self.m.assess(S1, {"h-a": 0.5})
        self.assertEqual(self.violations(), [])

    def test_implies(self):
        self.m.hyp("h-b")
        self.m.hyp("h-a", implies=["h-b"])
        self.m.assess(S1, {"h-a": 0.5, "h-b": 0.3})
        self.assertTrue(any("implies" in v for v in self.violations()))

    def test_excludes(self):
        self.m.hyp("h-b")
        self.m.hyp("h-a", excludes=["h-b"])
        self.m.assess(S1, {"h-a": 0.7, "h-b": 0.6})
        self.assertTrue(any("exclude" in v for v in self.violations()))

    def test_chain(self):
        for h in ("h-joint", "h-cond", "h-given"):
            self.m.hyp(h)
        self.m.update("claims/test", "h-cond", given="h-given")
        self.m.constraints([{"type": "chain", "joint": "h-joint", "cond": "h-cond", "given": "h-given"}])
        self.m.assess(S1, {"h-joint": 0.5, "h-cond": 0.5, "h-given": 0.2})
        self.assertTrue(self.violations())
        self.m.assess(S1, {"h-joint": 0.1, "h-cond": 0.5, "h-given": 0.2})
        self.assertEqual(self.violations(), [])

    def test_constraints_cannot_mix_conditioning_events(self):
        self.m.hyp("h-a")
        self.m.hyp("h-b", given="h-a")
        self.m.hyp("h-c")
        self.m.constraints([{"type": "partition", "name": "bc", "members": ["h-b", "h-c"]},
                            {"type": "implies", "a": "h-b", "b": "h-c"},
                            {"type": "chain", "joint": "h-a", "cond": "h-b", "given": "h-c"}])
        self.assertEqual(len(self.m.ledger().errors), 3)

    def test_duplicate_wording_is_not_a_partition(self):
        for h in ("h-a", "h-b"):
            self.m.hyp(h, statement="Same proposition.")
        self.m.constraints([{"type": "partition", "name": "ab", "members": ["h-a", "h-b"]}])
        self.assertIn("identical statements", self.m.ledger().errors[0])

    def test_cross_session_warning_respects_blindness_and_replacements(self):
        self.m.hyp("h-a", implies=["h-b"])
        self.m.hyp("h-b")
        self.m.assess(S1, {"h-a": 0.73})
        self.m.assess(S2, {"h-b": 0.5})
        led = self.m.ledger(strict_sessions=[S2])
        self.assertFalse(led.errors)
        self.assertTrue(any("across sessions for alice" in w for w in led.warnings))
        self.assertNotIn("0.73", str(led.warnings))
        OWNER["20270106-aaaa"] = "alice"
        self.addCleanup(OWNER.pop, "20270106-aaaa")
        self.m.start("20270106-aaaa")
        self.m.assess("20270106-aaaa", {"h-a": {"p": 0.4, "supersedes": S1}})
        self.assertFalse(self.m.ledger().warnings)

    def test_review_tracks_both_ends_of_an_argument(self):
        self.m.hyp("h-a")
        self.m.hyp("h-b")
        self.m.lean("theorem t (P Q : Prop) (h : P ∧ Q) : Q := h.2\n")
        self.m.argument("arg-x", ["h-a"], {"claim": "h-b"})
        for h in ("h-a", "h-b"):
            self.m.add_check("arguments", "arg-x", "faithfulness", "pass", S3)
            self.assertEqual(self.level("arg-x"), 4)
            self.m.update("claims/test", h, statement="Changed wording.")
            self.assertEqual(self.level("arg-x"), 2)

    def test_valid_argument_bounds_its_conclusion(self):
        for h in ("h-p1", "h-p2", "h-c"):
            self.m.hyp(h)
        self.m.lean("theorem t (P1 P2 C : Prop) (a : P1 → P2 → C) (h1 : P1) (h2 : P2) : C := a h1 h2\n")
        self.m.argument("arg-x", ["h-p1", "h-p2"], {"claim": "h-c"})
        self.m.assess(S1, {"h-p1": 0.9, "h-p2": 0.9, "h-c": 0.5})
        led = self.m.ledger()                       # machine-checked only: a warning, no bound
        self.assertEqual(led.violations, [])
        self.assertTrue(any("not enforced yet" in w for w in led.warnings))
        self.m.add_check("arguments", "arg-x", "faithfulness", "pass", S2)
        self.assertTrue(any("arg-x is valid" in v for v in self.violations()))
        self.m.assess(S1, {"h-p1": 0.9, "h-p2": 0.9, "h-c": 0.8})
        self.assertEqual(self.violations(), [])

    def test_negated_conclusion(self):
        for h in ("h-p1", "h-c"):
            self.m.hyp(h)
        self.m.lean("theorem t (P C : Prop) (a : P → ¬ C) (h : P) : ¬ C := a h\n")
        self.m.argument("arg-x", ["h-p1"], {"claim": "h-c", "negated": True})
        self.m.add_check("arguments", "arg-x", "faithfulness", "pass", S3)
        self.m.assess(S1, {"h-p1": 0.9, "h-c": 0.5})
        self.assertTrue(self.violations())
        self.m.assess(S1, {"h-p1": 0.9, "h-c": 0.1})
        self.assertEqual(self.violations(), [])

    def test_inconsistent_premises_need_a_unit_of_doubt(self):
        for h in ("h-p1", "h-p2"):
            self.m.hyp(h)
        self.m.lean("theorem t (P Q : Prop) (a : P → ¬ Q) (h1 : P) (h2 : Q) : False := a h1 h2\n")
        self.m.argument("arg-x", ["h-p1", "h-p2"], "contradiction")
        self.m.add_check("arguments", "arg-x", "faithfulness", "pass", S3)
        self.m.assess(S1, {"h-p1": 0.8, "h-p2": 0.8})
        self.assertTrue(any("cannot all be true" in v for v in self.violations()))
        self.m.assess(S1, {"h-p1": 0.8, "h-p2": 0.2})
        self.assertEqual(self.violations(), [])

    def test_unformalised_argument_imposes_no_bound(self):
        for h in ("h-p1", "h-c"):
            self.m.hyp(h)
        self.m.item("arguments", {
            "id": "arg-x", "title": "Informal", "question": "q-test", "logic": "informal",
            "premises": [{"claim": "h-p1"}], "conclusion": {"claim": "h-c"}, "formal": None,
            "created": self.m.created(), "checks": []})
        self.m.assess(S1, {"h-p1": 0.99, "h-c": 0.01})
        led = self.m.ledger()
        self.assertEqual(led.levels["arg-x"][0], 0)
        self.assertEqual(led.violations, [])


    def test_old_sessions_warn_and_the_current_session_fails(self):
        for h in ("h-a", "h-b"):
            self.m.hyp(h)
        self.m.constraints([{"type": "partition", "name": "ab", "members": ["h-a", "h-b"]}])
        self.m.assess(S1, {"h-a": 0.5, "h-b": 0.3})
        led = self.m.ledger()
        self.assertEqual(led.errors, [])
        self.assertTrue(any("incoherent" in w for w in led.warnings))
        self.assertFalse(any("0.8" in w for w in led.warnings))      # no numbers by default
        led = self.m.ledger(strict_sessions=[S1])
        self.assertTrue(any("incoherent" in e and "0.800" in e for e in led.errors))

    def test_a_superseded_estimate_is_no_longer_flagged(self):
        for h in ("h-a", "h-b"):
            self.m.hyp(h)
        self.m.constraints([{"type": "partition", "name": "ab", "members": ["h-a", "h-b"]}])
        self.m.assess(S1, {"h-a": 0.5, "h-b": 0.3})
        self.m.assess(S2, {"h-a": {"p": 0.7, "supersedes": S1}, "h-b": {"p": 0.3, "supersedes": S1}})
        led = self.m.ledger()
        self.assertEqual(led.violations, [])


class ArgumentReviewInputs(Base):
    def test_changing_the_translation_invalidates_a_proof_review(self):
        self.m.hyp("h-p", statement="P and Q hold.")
        self.m.hyp("h-q", statement="Q holds.")
        self.m.lean("theorem t (P Q : Prop) (h : P ∧ Q) : Q := h.2\n")
        self.m.argument("arg-review", ["h-p"], {"claim": "h-q"})

        def reviewed():
            self.m.add_check("arguments", "arg-review", "faithfulness", "pass", S2)
            self.assertEqual(self.level("arg-review"), 3)

        reviewed()
        self.m.update("claims/test", "h-p", statement="Reworded premise.")
        self.assertEqual(self.level("arg-review"), 2)
        reviewed()
        self.m.update("claims/test", "h-q", statement="Reworded conclusion.")
        self.assertEqual(self.level("arg-review"), 2)
        reviewed()
        self.m.update("arguments", "arg-review", logic="Another logic.")
        self.assertEqual(self.level("arg-review"), 2)
        reviewed()
        meta, _ = uq.read_item(self.m.path("arguments", "arg-review"))
        self.m.item("arguments", meta, "Changed interpretation of the symbols.")
        self.assertEqual(self.level("arg-review"), 2)


class Arguments(Base):
    def setUp(self):
        super().setUp()
        for h in ("h-p1", "h-c"):
            self.m.hyp(h)

    def test_sorry_is_rejected(self):
        self.m.lean("theorem t (P C : Prop) (h : P) : C := by\n  sorry\n")
        self.m.argument("arg-x", ["h-p1"], {"claim": "h-c"})
        led = self.m.ledger()
        self.assertTrue(any("sorry" in e for e in led.errors))
        self.assertEqual(led.levels["arg-x"][0], 1)

    def test_axiom_is_rejected(self):
        self.m.lean("axiom god : Prop\ntheorem t (P C : Prop) (a : P → C) (h : P) : C := a h\n")
        self.m.argument("arg-x", ["h-p1"], {"claim": "h-c"})
        self.assertTrue(any("axiom" in e for e in self.m.ledger().errors))

    def test_sorry_in_a_comment_is_fine(self):
        self.m.lean("-- no sorry here\ntheorem t (P C : Prop) (a : P → C) (h : P) : C := a h\n")
        self.m.argument("arg-x", ["h-p1"], {"claim": "h-c"})
        self.assertEqual(self.level("arg-x"), 2)

    def test_missing_theorem_is_rejected(self):
        self.m.lean("theorem other : True := trivial\n")
        self.m.argument("arg-x", ["h-p1"], {"claim": "h-c"})
        self.assertTrue(any("not found" in e for e in self.m.ledger().errors))

    def test_faithfulness_ladder_is_bound_to_the_lean_code(self):
        good = "theorem t (P C : Prop) (a : P → C) (h : P) : C := a h\n"
        self.m.lean(good)
        self.m.argument("arg-x", ["h-p1"], {"claim": "h-c"})
        self.m.add_check("arguments", "arg-x", "faithfulness", "pass", S2)
        self.assertEqual(self.level("arg-x"), 3)
        self.m.add_check("arguments", "arg-x", "faithfulness", "pass", S3)
        self.assertEqual(self.level("arg-x"), 4)
        # comments and layout do not matter; any change to the code voids the check
        self.m.lean("/- a note /- nested -/ -/\n" + good.replace(" : C :=", "\n    : C :=") + "-- end\n")
        self.assertEqual(self.level("arg-x"), 4)
        self.m.lean("theorem t (P C : Prop) (a : P → C) (h : P) (extra : True) : C := a h\n")
        self.assertEqual(self.level("arg-x"), 2)
        self.m.lean("def helper := 1\n" + good)
        self.assertEqual(self.level("arg-x"), 2)

    def test_changing_an_imported_file_voids_the_check(self):
        (self.m.root / "formal" / "UQ").mkdir()
        self.m.lean("def Good (P : Prop) : Prop := P\n", "UQ/Base.lean")
        self.m.lean("import UQ.Base\ntheorem t (P C : Prop) (a : Good P → C) (h : Good P) : C := a h\n")
        self.m.argument("arg-x", ["h-p1"], {"claim": "h-c"})
        self.m.add_check("arguments", "arg-x", "faithfulness", "pass", S3)
        self.assertEqual(self.level("arg-x"), 4)
        self.m.lean("def Good (P : Prop) : Prop := True\n", "UQ/Base.lean")
        self.assertEqual(self.level("arg-x"), 2)

    def test_escape_hatches_are_rejected(self):
        ok = "theorem t (P C : Prop) (a : P → C) (h : P) : C := a h\n"
        bad = ["theorem t (P C : Prop) (h : P) : C := sorryAx C\n",
               "theorem t (P C : Prop) (h : P) : C := by admit\n",
               "private axiom cheat : False\n" + ok,
               "@[simp] axiom cheat : False\n" + ok,
               "opaque cheat : False\n" + ok,
               "set_option debug.skipKernelTC true\n" + ok,
               "import Lean\n" + ok,
               "/- theorem t : True := trivial -/\ntheorem other : True := trivial\n",
               "-- theorem t : True := trivial\ntheorem other : True := trivial\n"]
        for text in bad:
            self.m.lean(text)
            self.m.argument("arg-x", ["h-p1"], {"claim": "h-c"})
            led = self.m.ledger()
            self.assertTrue(led.errors, text)
            self.assertLess(led.levels["arg-x"][0], 2, text)

    def test_axiom_in_an_imported_file_is_rejected(self):
        (self.m.root / "formal" / "UQ").mkdir()
        self.m.lean("axiom cheat : False\n", "UQ/Base.lean")
        self.m.lean("import UQ.Base\ntheorem t (P C : Prop) (h : P) : C := cheat.elim\n")
        self.m.argument("arg-x", ["h-p1"], {"claim": "h-c"})
        self.assertTrue(any("UQ/Base.lean declares an axiom" in e for e in self.m.ledger().errors))

    def test_formal_file_must_be_lean_under_formal(self):
        self.m.argument("arg-x", ["h-p1"], {"claim": "h-c"}, file="tools/uq.py")
        self.assertTrue(any("under formal/" in e for e in self.m.ledger().errors))


class Forecasts(Base):
    def forecast(self, **extra):
        meta = {"id": "fc-x", "question": "q-test", "statement": "By 2027-06-01 X happens.",
                "resolves_by": "2027-06-01", "resolution_source": "A public page.",
                "bears_on": [], "status": "open", "created": self.m.created()}
        meta.update(extra)
        self.m.item("forecasts", meta)

    def test_overdue_forecast_warns(self):
        self.forecast(resolves_by="2027-01-02")
        self.assertTrue(any("past its resolves_by" in w for w in self.m.ledger().warnings))

    def test_resolved_needs_details(self):
        self.forecast(status="yes")
        self.assertTrue(any("resolved_on" in e for e in self.m.ledger().errors))

    def test_score_ignores_estimates_made_after_resolution(self):
        self.forecast()
        self.m.assess(S1, {"fc-x": 0.9})
        self.m.assess(S5, {"fc-x": 0.99})           # S5 is dated after the resolution
        self.forecast(status="yes", resolved_on="2027-02-01", resolution_note="It happened.")
        code, out = self.m.cli("score")
        self.assertEqual(self.m.ledger().errors, [])
        self.assertIn("alice", out)
        self.assertNotIn("bob", out)

    def test_bare_yes_is_read_as_the_status_yes(self):
        self.forecast(status=True, resolved_on="2027-02-01", resolution_note="It happened.")
        led = self.m.ledger()
        self.assertEqual(led.errors, [])
        self.assertEqual(led.forecasts["fc-x"]["status"], "yes")

    def test_score_is_once_per_person_and_forecast_before_cutoff(self):
        self.forecast(resolves_by="2027-01-03")
        self.m.assess(S1, {"fc-x": 0.3})
        self.m.assess(S2, {"fc-x": {"p": 0.8, "supersedes": S1}})
        self.m.assess(S4, {"fc-x": 0.99})
        self.forecast(status="yes", resolves_by="2027-01-03", resolved_on="2027-01-05",
                      resolution_note="Public report on the fifth.")
        code, out = self.m.cli("score")
        self.assertEqual(code, 0)
        self.assertIn("0.490 over 1 forecast", out)
        self.assertNotIn("carol", out)

    def test_forecast_pool_uses_one_voice_per_person(self):
        self.forecast()
        for s, p in ((S1, 0.1), (S2, 0.1), (S3, 0.9)):
            self.m.assess(s, {"fc-x": p})
        self.assertIn("50%", self.m.ledger().render_state())


class Reports(Base):
    def test_compare_shows_shared_sources_and_fails_without_estimates(self):
        self.m.record()
        self.m.add_check("claims/test", "r-one", "source-verified", "fail", S3)
        for cid in ("h-a", "h-b"):
            self.m.hyp(cid, evidence=[{"item": "r-one", "direction": "against"}])
        self.m.assess(S1, {"h-a": 0.37})
        code, out = self.m.cli("compare", "q-test")
        self.assertEqual(code, 0)
        for phrase in ("paper1 [shared]", "against: r-one (unresolved failure)", "for: none linked"):
            self.assertIn(phrase, out)
        for phrase in ("37%", "0.37", "alice", "A reason"):
            self.assertNotIn(phrase, out)
        self.assertEqual(self.m.cli("compare", "q-unknown")[0], 1)

    def test_blind_status_hides_credences(self):
        self.m.hyp("h-a")
        self.m.assess(S1, {"h-a": 0.37})
        led = self.m.ledger()
        self.assertIn("37%", led.render_state())
        self.assertNotIn("37%", led.render_state(blind=True))

    def test_brief_hides_credences(self):
        self.m.hyp("h-a")
        self.m.assess(S1, {"h-a": 0.37})
        code, out = self.m.cli("brief", "h-a")
        self.assertEqual(code, 0)
        self.assertIn("none linked", out)
        self.assertNotIn("0.37", out)
        self.assertNotIn("37%", out)
        self.assertIn(self.m.ledger().stamp("h-a"), out)

    def test_stale_task_claim_warns(self):
        self.m.item("tasks", {"id": "t-x", "title": "Do it", "type": "map", "targets": [],
                              "skill": None, "status": "claimed", "priority": 1,
                              "claimed_by": "bob", "claimed_on": "2026-12-01",
                              "created": self.m.created()})
        self.assertTrue(any("anyone may take it over" in w for w in self.m.ledger().warnings))


class Robustness(Base):
    def test_duplicate_keys_are_rejected(self):
        self.m.path("claims/test", "r-one").write_text(
            "---\nid: r-one\nkind: record\nquestion: q-test\nstatement: The paper reports 5.\n"
            "statement: The paper reports 500.\nevidence: []\n---\n")
        self.assertTrue(any("duplicate key" in e for e in self.m.ledger().errors))

    def test_unknown_fields_are_rejected(self):
        self.m.record()
        self.m.update("claims/test", "r-one", level="L4")
        self.m.hyp("h-a", credence=0.9)
        errors = self.m.ledger().errors
        self.assertTrue(any("unknown field 'level'" in e for e in errors))
        self.assertTrue(any("unknown field 'credence'" in e for e in errors))

    def test_by_must_own_the_session(self):
        self.m.record()
        self.m.update("claims/test", "r-one", created={"session": S1, "by": "bob", "date": day(S1)})
        self.assertTrue(any("belongs to 'alice'" in e for e in self.m.ledger().errors))

    def test_log_date_must_match_the_session_id(self):
        (self.m.root / "log" / (S1 + ".md")).write_text(
            "---\nsession: %s\nby: alice\ndate: 2020-01-01\n---\n\nlog\n" % S1)
        self.assertTrue(any("date in the session id" in e for e in self.m.ledger().errors))

    def test_claims_live_under_their_root_question(self):
        (self.m.root / "claims" / "elsewhere").mkdir()
        self.m.item("claims/elsewhere", {"id": "r-far", "kind": "record", "question": "q-test",
                                         "statement": "The paper reports 5.", "evidence": [],
                                         "created": self.m.created(), "checks": []})
        self.assertTrue(any("belongs under claims/test/" in e for e in self.m.ledger().errors))

    def test_statement_length_is_capped(self):
        self.m.record(statement="word " * 200)
        self.assertTrue(any("keep it under" in e for e in self.m.ledger().errors))

    def test_a_percentage_in_a_hypothesis_body_warns(self):
        self.m.hyp("h-a")
        self.m.item("claims/test", uq.read_item(self.m.path("claims/test", "h-a"))[0],
                    body="An earlier panel put this at 85 percent.")
        self.assertTrue(any("percentage" in w for w in self.m.ledger().warnings))

    def test_malformed_files_give_errors_and_never_a_crash(self):
        m = self.m
        m.item("claims/test", {"id": "r-bad", "kind": "record", "question": ["q-test"],
                               "statement": 5, "evidence": "paper1", "created": "me",
                               "checks": "none", "revisions": 3})
        m.item("claims/test", {"id": "h-bad", "kind": "hypothesis", "question": "q-test",
                               "statement": "S.", "evidence": [5, {"item": ["x"]}], "cruxes": "x",
                               "given": ["h-bad"], "implies": "h-x", "excludes": [["a"]],
                               "created": {"session": [S1], "by": ["alice"], "date": 5},
                               "checks": [5, {"type": ["x"], "result": {}, "by": [], "of": 1}]})
        m.item("claims/test", {"id": "c-bad", "kind": "computed", "question": "q-test",
                               "statement": "S.", "calc": {"script": 5, "key": [], "value": "x"},
                               "depends_on": [1, ["x"]], "created": m.created(), "checks": []})
        m.item("claims/test", {"id": "x-bad", "kind": ["weird"], "question": "q-none"})
        m.item("arguments", {"id": "arg-bad", "title": 1, "question": "q-test", "logic": "x",
                             "premises": "h-a", "conclusion": 5, "formal": "T.lean",
                             "created": m.created(), "checks": []})
        m.item("arguments", {"id": "arg-bad2", "title": "T", "question": "q-test", "logic": "x",
                             "premises": [5, {"claim": ["h"]}, {"claim": "h-bad", "negated": "no"}],
                             "conclusion": {"claim": ["h"]}, "formal": {"file": 5, "theorem": []},
                             "created": m.created(), "checks": []})
        m.item("questions", {"id": "q-bad", "title": "T?", "parent": "q-bad", "type": "x",
                             "decidability": 1, "status": [], "priority": "high", "resolution": "r"})
        m.item("forecasts", {"id": "fc-bad", "question": "q-test", "statement": "s",
                             "resolves_by": 5, "resolution_source": "x", "bears_on": "h",
                             "status": [], "created": m.created()})
        m.item("tasks", {"id": "t-bad", "title": "t", "type": [], "targets": "x", "skill": 5,
                         "status": 1, "priority": "1", "created": m.created()})
        (m.root / "assessments" / (S1 + ".yaml")).write_text(
            "session: [x]\nby: [alice]\ndate: x\nentries:\n  - 5\n  - {claim: [h], p: x}\n"
            "  - {claim: h-bad, p: .inf, of: 5, supersedes: [x], blind: 1}\n")
        (m.root / "assessments" / (S2 + ".yaml")).write_text("- not a mapping\n")
        m.constraints([{"type": ["partition"]}, {"type": "partition", "members": "h-a"},
                       {"type": "chain", "joint": 1, "tol": "x"}, {"type": "implies", "a": ["x"]}, 5])
        (m.root / "sources" / "bad.yaml").write_text("Bad Key: {cite: x}\nk2: text\n")
        (m.root / "contributors" / "dave.yaml").write_text("- a list\n")
        (m.root / "log" / "notasession.md").write_text("---\nsession: 5\nby: [x]\n---\n")
        led = m.ledger()
        self.assertGreater(len(led.errors), 40)
        led.render_state()
        led.render_state(blind=True)
        led.gaps()
        for argv in (["validate"], ["validate", "--numbers"], ["status", "--blind"], ["gaps"],
                     ["pool"], ["score"], ["brief", "h-bad"], ["brief", "fc-bad"], ["log", "--next"],
                     ["stamp", "arg-bad2"], ["stamp", "r-bad"]):
            m.cli(*argv)


class Commands(Base):
    RATIONALE = "The base rate is low and the best study against it is large."

    def test_assess_records_a_valid_entry(self):
        self.m.hyp("h-a")
        code, out = self.m.cli("assess", "h-a", "--session", S3, "--p", "0.3", "--lo", "0.1",
                               "--hi", "0.5", "--rationale", self.RATIONALE,
                               "--method", "A person, without looking at other estimates.")
        self.assertEqual(code, 0, out)
        led = self.m.ledger(strict_sessions=[S3])
        self.assertEqual(led.errors, [])
        a = led.active_assessments("h-a")
        self.assertEqual([(x["p"], x["lo"], x["hi"], x["blind"]) for x in a], [(0.3, 0.1, 0.5, True)])

    def test_assess_needs_a_method_the_first_time(self):
        self.m.hyp("h-a")
        code, _ = self.m.cli("assess", "h-a", "--session", S3, "--p", "0.3",
                             "--rationale", self.RATIONALE)
        self.assertEqual(code, 1)
        self.assertFalse((self.m.root / "assessments" / (S3 + ".yaml")).exists())

    def test_assess_refuses_certainty_and_a_second_estimate(self):
        self.m.hyp("h-a")
        base = ["assess", "h-a", "--session", S3, "--rationale", self.RATIONALE,
                "--method", "A person, without looking at other estimates."]
        self.assertEqual(self.m.cli(*base, "--p", "1.0")[0], 1)
        self.assertEqual(self.m.cli(*base, "--p", "0.3")[0], 0)
        self.assertEqual(self.m.cli(*base, "--p", "0.4")[0], 1)
        self.assertEqual(self.m.cli(*base, "--p", "0.4", "--replace")[0], 0)
        self.assertEqual([x["p"] for x in self.m.ledger().active_assessments("h-a")], [0.4])

    def test_assess_rolls_back_an_invalid_entry(self):
        self.m.hyp("h-a")
        code, out = self.m.cli("assess", "h-a", "--session", S3, "--p", "0.3",
                               "--rationale", self.RATIONALE, "--supersedes", "20270101-zzzz",
                               "--method", "A person, without looking at other estimates.")
        self.assertEqual(code, 1)
        self.assertIn("nothing was recorded", out)
        self.assertFalse((self.m.root / "assessments" / (S3 + ".yaml")).exists())

    def test_assess_reports_incoherence_in_the_same_session(self):
        for h in ("h-a", "h-b"):
            self.m.hyp(h)
        self.m.constraints([{"type": "partition", "name": "ab", "members": ["h-a", "h-b"]}])
        base = ["--session", S3, "--rationale", self.RATIONALE]
        self.m.cli("assess", "h-a", "--p", "0.9", "--method", "A person, typing estimates.", *base)
        code, out = self.m.cli("assess", "h-b", "--p", "0.9", *base)
        self.assertEqual(code, 0)
        self.assertIn("to fix before you finish", out)
        self.assertEqual(self.m.cli("validate", "--session", S3)[0], 1)
        self.m.cli("assess", "h-b", "--p", "0.1", "--replace", *base)
        self.assertEqual(self.m.cli("validate", "--session", S3)[0], 0)

    def test_check_write_appends_without_touching_the_rest(self):
        self.m.record()
        before = uq.read_item(self.m.path("claims/test", "r-one"))
        args = ["check", "r-one", "--session", S3, "--note", NOTE, "--write", "--result", "pass"]
        self.assertEqual(self.m.cli(*args, "--type", "source-verified")[0], 0)
        code, out = self.m.cli("check", "r-one", "--type", "red-team", "--result", "pass",
                               "--session", S4, "--note", NOTE, "--write")
        self.assertEqual(code, 0, out)
        after = uq.read_item(self.m.path("claims/test", "r-one"))
        self.assertEqual([c["type"] for c in after[0]["checks"]], ["source-verified", "red-team"])
        self.assertEqual({k: v for k, v in after[0].items() if k != "checks"},
                         {k: v for k, v in before[0].items() if k != "checks"})
        self.assertEqual(after[1], before[1])
        self.assertEqual(self.level("r-one"), 4)

    def test_insert_check_handles_the_template_layout(self):
        path = self.m.path("claims/test", "r-one")
        path.write_text(
            "---\nid: r-one\nkind: record\nquestion: q-test\nstatement: The paper reports 5.\n"
            "evidence:\n  - source: paper1\n    locator: Table 1\n"
            "created: {session: %s, by: alice, date: 2027-01-01}\n"
            "checks: []             # never typed by hand\n---\n\nBody stays.\n" % S1)
        entry = {"type": "source-verified", "result": "pass", "of": self.m.ledger().stamp("r-one"),
                 "session": S3, "by": "bob", "date": "2027-01-03", "note": NOTE}
        self.assertTrue(uq.insert_check(path, entry))
        self.assertTrue(uq.insert_check(path, dict(entry, type="red-team", session=S4, by="carol")))
        self.assertIn("Body stays.", path.read_text())
        self.assertEqual(self.level("r-one"), 4)

    def test_insert_check_refuses_a_layout_it_cannot_edit_safely(self):
        path = self.m.path("claims/test", "r-one")
        text = ("---\nid: r-one\nkind: record\nquestion: q-test\nstatement: S.\n"
                "checks: [{type: red-team}]\n---\n")
        path.write_text(text)
        self.assertFalse(uq.insert_check(path, {"type": "red-team"}))
        self.assertEqual(path.read_text(), text)

    def test_session_start_never_reuses_an_id(self):
        ids = {self.m.cli("session", "start", "--by", "bob")[1].split()[0] for _ in range(5)}
        self.assertEqual(len(ids), 5)
        self.assertEqual(self.m.ledger().errors, [])
        self.assertEqual(self.m.cli("session", "start", "--by", "nobody")[0], 1)

    def test_log_next_prints_what_was_left(self):
        self.m.start(S4, body="## Done\n\n- things\n\n## Next\n\n- verify r-one\n")
        code, out = self.m.cli("log", "--next", "-n", "2")
        self.assertIn("verify r-one", out)
        self.assertNotIn("things", out)

    def test_gaps_filters(self):
        self.m.item("questions", {"id": "q-child", "title": "And this?", "parent": "q-test",
                                  "type": "empirical", "decidability": "now", "status": "posed",
                                  "priority": 2, "resolution": "An observation."})
        self.m.record()
        self.m.update("claims/test", "r-one", question="q-child")
        self.assertIn("r-one", self.m.cli("gaps", "--question", "q-test")[1])
        self.assertNotIn("r-one", self.m.cli("gaps", "--not-by", "alice")[1])
        self.assertEqual(self.m.cli("gaps", "--question", "q-nope")[0], 1)
        self.assertEqual(self.m.cli("gaps", "--not-by", "nobody")[0], 1)
        self.assertEqual(self.m.cli("gaps", "--limit", "0")[0], 1)

    def test_brief_lists_what_to_assess_together(self):
        for h in ("h-a", "h-ab", "h-b"):
            self.m.hyp(h)
        self.m.constraints([{"type": "partition", "name": "x", "members": ["h-a", "h-b"]}])
        self.m.item("forecasts", {"id": "fc-x", "question": "q-test", "statement": "By then X.",
                                  "resolves_by": "2027-06-01", "resolution_source": "A page.",
                                  "bears_on": [{"claim": "h-a", "if_yes": "up"}], "status": "open",
                                  "created": self.m.created()})
        code, out = self.m.cli("brief", "h-a")
        together = out.split("ASSESS THESE IN THE SAME SESSION")[1].split("CRUXES")[0]
        self.assertIn("h-b", together)
        self.assertNotIn("h-ab", together)          # ids are matched exactly, not as substrings
        self.assertIn("fc-x", out)

    def test_a_folder_that_is_not_a_ledger_is_refused(self):
        empty = tempfile.mkdtemp(prefix="uq-empty-")
        self.addCleanup(shutil.rmtree, empty)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            self.assertEqual(uq.main(["--root", empty, "validate"]), 1)


def tree_diff(a, b):
    """What git would report between two folders: a list of (status, path)."""
    fa = {p.relative_to(a).as_posix(): p.read_bytes() for p in a.rglob("*") if p.is_file()}
    fb = {p.relative_to(b).as_posix(): p.read_bytes() for p in b.rglob("*") if p.is_file()}
    out = []
    for f in sorted(set(fa) | set(fb)):
        if f not in fa:
            out.append(("A", f))
        elif f not in fb:
            out.append(("D", f))
        elif fa[f] != fb[f]:
            out.append(("M", f))
    return out


class Guard(Base):
    """Rules for a change under review: 'base' is the default branch, the Mini is the change."""

    def setUp(self):
        super().setUp()
        m = self.m
        m.record()
        m.add_check("claims/test", "r-one", "source-verified", "pass", S3)
        for h in ("h-a", "h-b"):
            m.hyp(h)
        m.constraints([{"type": "partition", "name": "ab", "members": ["h-a", "h-b"]}])
        m.assess(S1, {"h-a": 0.5})
        m.item("forecasts", {"id": "fc-x", "question": "q-test", "statement": "By then X.",
                             "resolves_by": "2027-06-01", "resolution_source": "A page.",
                             "bears_on": [], "status": "open", "created": m.created()})
        self.base = pathlib.Path(tempfile.mkdtemp(prefix="uq-base-"))
        self.addCleanup(shutil.rmtree, self.base)
        shutil.copytree(m.root, self.base / "r")
        m.start(NEW)

    def guard(self):
        changed = tree_diff(self.base / "r", self.m.root)
        new = [pathlib.PurePosixPath(p).stem for st, p in changed if st == "A" and p.startswith("log/")]
        base = uq.Ledger(self.base / "r", run_calc=False, today=TODAY)
        head = uq.Ledger(self.m.root, run_calc=False, today=TODAY, strict_sessions=new)
        return uq.guard_compare(base, head, changed, datetime.date(2027, 1, 9), TODAY)

    def assertProblem(self, text):
        problems, _ = self.guard()
        self.assertTrue(any(text in p for p in problems), problems)

    def test_an_honest_change_passes(self):
        self.m.record("r-two", session=NEW)
        self.m.add_check("claims/test", "r-one", "red-team", "pass", NEW)
        self.m.assess(NEW, {"h-a": 0.6, "h-b": 0.4})
        self.m.update("claims/test", "r-one", statement="The paper reports 5 units.", revisions=[
            {"session": NEW, "by": "bob", "date": day(NEW), "note": "Added the unit."}])
        self.assertEqual(self.guard(), ([], []))

    def test_rewriting_a_log_fails(self):
        self.m.start(S1, body="rewritten")
        self.assertProblem("existing session's file was modified")

    def test_deleting_assessments_fails(self):
        (self.m.root / "assessments" / (S1 + ".yaml")).unlink()
        self.assertProblem("existing session's file was removed")

    def test_assessing_under_an_old_session_fails(self):
        self.m.assess(S3, {"h-a": 0.6})
        self.assertProblem("whose log this change does not add")

    def test_new_item_under_an_old_session_fails(self):
        self.m.record("r-two", session=S3)
        self.assertProblem("r-two is new but 'created' names session")

    def test_check_under_an_old_session_fails(self):
        self.m.add_check("claims/test", "r-one", "red-team", "pass", S4)
        self.assertProblem("a new checks entry names session")

    def test_removing_a_check_fails(self):
        self.m.update("claims/test", "r-one", checks=[])
        self.assertProblem("append-only")

    def test_changing_created_fails(self):
        self.m.update("claims/test", "r-one", created=self.m.created(S2))
        self.assertProblem("'created' was changed")

    def test_editing_without_a_revision_fails(self):
        self.m.update("claims/test", "r-one", statement="The paper reports 6.")
        self.assertProblem("no entry was added to 'revisions'")

    def test_swapping_a_source_needs_a_revision(self):
        (self.m.root / "sources" / "s.yaml").write_text("paper1: {cite: Another paper entirely}\n")
        self.assertProblem("no entry was added to 'revisions'")

    def test_a_posted_forecast_cannot_be_reworded(self):
        self.m.update("forecasts", "fc-x", statement="By then Y.")
        self.assertProblem("posted forecast was changed")

    def test_forecast_resolution_rules_are_frozen(self):
        self.m.update("forecasts", "fc-x", resolution_source="A different panel.")
        self.assertProblem("resolution rules")

    def test_resolved_event_cannot_be_rescored_by_reversing_its_outcome(self):
        self.m.update("forecasts", "fc-x", status="yes", resolved_on="2027-01-09",
                      resolution_note="Event reported.")
        file = self.m.path("forecasts", "fc-x")
        shutil.copyfile(file, self.base / "r" / "forecasts" / file.name)
        self.m.update("forecasts", "fc-x", status="no")
        self.assertProblem("forecast outcome")

    def test_removing_an_item_cannot_bypass_append_only_history(self):
        self.m.path("claims/test", "r-one").unlink()
        self.assertProblem("r-one was removed")

    def test_cannot_supply_one_session_and_its_own_second_review(self):
        extra = "20270110-eeee"
        OWNER[extra] = "alice"
        self.addCleanup(OWNER.pop, extra)
        self.m.start(extra)
        self.assertProblem("only one new session")

    def test_state_file_is_off_limits(self):
        (self.m.root / "STATE.md").write_text("# hand-made\n")
        self.assertProblem("STATE.md")

    def test_backdated_session_fails(self):
        old = "20261201-abcd"
        OWNER[old] = "bob"
        self.addCleanup(OWNER.pop, old)
        self.m.start(old)
        self.assertProblem("backdated")

    def test_incoherent_new_session_fails(self):
        self.m.assess(NEW, {"h-a": 0.9, "h-b": 0.9})
        self.assertProblem("incoherent credences")

    def test_tool_and_agent_changes_are_noted_for_a_maintainer(self):
        paths = ("tools/uq.py", ".agents/skills", ".codex/agents/fact-checker.toml")
        for path in paths:
            file = self.m.root / path
            file.parent.mkdir(parents=True)
            file.write_text("changed\n")
        problems, notes = self.guard()
        self.assertEqual(problems, [])
        for path in paths:
            self.assertTrue(any(path in n for n in notes), path)


class GuardWithGit(Base):
    @unittest.skipUnless(shutil.which("git"), "git is not installed")
    def test_same_day_handoffs_use_commit_order(self):
        def git(*argv):
            subprocess.run(["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid",
                            "-c", "commit.gpgsign=false", *argv], cwd=self.m.root, check=True,
                           capture_output=True)
        git("init", "-q", "-b", "main")
        for sid in ("20270401-zzzz", "20270401-aaaa"):
            OWNER[sid] = "bob"
            self.addCleanup(OWNER.pop, sid)
            self.m.start(sid, body="## Next\n\nFollow up " + sid)
            git("add", "-A")
            git("commit", "-qm", sid)
        code, out = self.m.cli("log", "--next", "-n", "1")
        self.assertEqual(code, 0)
        self.assertIn("Follow up 20270401-aaaa", out)
        self.assertNotIn("zzzz", out)

    def test_end_to_end(self):
        if not shutil.which("git"):
            self.skipTest("git is not installed")
        root = self.m.root

        def git(*argv):
            subprocess.run(["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid",
                            "-c", "commit.gpgsign=false"] + list(argv),
                           cwd=str(root), check=True, capture_output=True)
        self.m.record()
        git("init", "-q", "-b", "main")
        git("add", "-A")
        git("commit", "-q", "-m", "base")
        git("checkout", "-q", "-b", "work")
        sid = self.m.cli("session", "start", "--by", "bob")[1].split()[0]
        code, out = self.m.cli("check", "r-one", "--type", "source-verified", "--result", "pass",
                               "--session", sid, "--note", NOTE, "--write")
        self.assertEqual(code, 0, out)
        git("add", "-A")
        git("commit", "-q", "-m", "work")
        code, out = self.m.cli("guard", "main")
        self.assertEqual(code, 0, out)
        self.m.start(S1, body="rewritten")
        git("commit", "-q", "-am", "tamper")
        code, out = self.m.cli("guard", "main")
        self.assertEqual(code, 1, out)
        self.assertIn("existing session's file was modified", out)


class AgentIntegration(unittest.TestCase):
    def test_codex_discovers_the_shared_skill_directory(self):
        skills = uq.DEFAULT_ROOT / ".agents" / "skills"
        if sys.platform == "win32" and skills.is_file():
            self.skipTest("Git checked out the symlink as a text file")
        self.assertTrue(skills.samefile(uq.DEFAULT_ROOT / ".claude" / "skills"))
        for name in ("start-session", "end-session"):
            self.assertTrue((skills / name / "SKILL.md").is_file())

    @unittest.skipIf(sys.version_info < (3, 11), "tomllib requires Python 3.11")
    def test_codex_reviewers_use_the_shared_briefs_read_only(self):
        import tomllib
        for name in ("blind-assessor", "fact-checker", "red-team"):
            with self.subTest(name=name):
                path = uq.DEFAULT_ROOT / ".codex" / "agents" / (name + ".toml")
                role = tomllib.loads(path.read_text(encoding="utf-8"))
                self.assertEqual(role["name"], name)
                self.assertTrue(role["description"].strip())
                self.assertEqual(role["sandbox_mode"], "read-only")
                brief = ".claude/agents/%s.md" % name
                self.assertTrue((uq.DEFAULT_ROOT / brief).is_file())
                self.assertIn(brief, role["developer_instructions"])


class SeedLedger(unittest.TestCase):
    """The ledger in this repository must always validate."""

    def test_repository_ledger_has_no_errors(self):
        led = uq.Ledger(uq.DEFAULT_ROOT)
        self.assertEqual(led.errors, [])

    def test_every_item_has_a_level_and_a_stamp(self):
        led = uq.Ledger(uq.DEFAULT_ROOT, run_calc=False)
        for iid in list(led.claims) + list(led.arguments):
            self.assertIn(iid, led.levels)
            self.assertTrue(led.stamp(iid).startswith("s"))


if __name__ == "__main__":
    unittest.main()
