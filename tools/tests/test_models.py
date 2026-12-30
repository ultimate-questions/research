"""The accepted model list: what it admits, the agent hook and the guard."""
import copy
import datetime
import json
import pathlib
import unittest
from types import SimpleNamespace

from tools import model_gate, uq

ROOT = pathlib.Path(__file__).resolve().parents[2]
POLICY = json.loads((ROOT / "tools" / "models.json").read_text(encoding="utf-8"))
START = datetime.date.fromisoformat(POLICY["from"])
ACCEPTED = ["claude-fable-5", "claude-fable-5-2", "claude-fable-5-2[1m]", "us.anthropic.claude-fable-5-2",
            "gpt-6-astra", "gpt-6.3-astra", "none"]
REFUSED = ["claude-opus-5-6", "claude-sonnet-5-6", "claude-haiku-5-5", "gpt-6.1-sol", "gpt-6-luna",
           "gpt-6.3-astra-mini", "not-claude-fable", "fable", "astra", "", None]


class ModelTests(unittest.TestCase):
    def test_list(self):
        for model in ACCEPTED + REFUSED:
            why = uq.model_problem(POLICY, {"date": START, "model": model})
            self.assertEqual(why is None, model in ACCEPTED, model)

    def test_sessions_before_the_list_are_left_alone(self):
        self.assertIsNone(uq.model_problem(POLICY, {"date": START - datetime.timedelta(days=1)}))
        self.assertIsNone(uq.model_problem(None, {"date": START}))

    def test_guard_applies_the_list_of_the_base(self):
        def ledger(policy, model=None):
            log = {"date": START, "model": model}
            return SimpleNamespace(model_policy=policy, logs={"20261231-aaaaaa": log}, claims={}, arguments={},
                                   forecasts={}, tasks={}, errors=[])
        loose = copy.deepcopy(POLICY)
        loose["allowed"]["anything"] = ".*"
        change = [("A", "log/20261231-aaaaaa.md"), ("M", "tools/models.json")]
        for model, count in (("claude-opus-5-6", 1), (None, 1), ("claude-fable-5-2", 0)):
            problems, _ = uq.guard_compare(ledger(POLICY), ledger(loose, model), change, START, START)
            self.assertEqual(len(problems), count, problems)

    def test_hook(self):
        def blocked(model, tool, command=None, day=START):
            event = {"model": model, "tool_name": tool, "tool_input": {"command": command}}
            return bool(model_gate.problem(event, POLICY, day))
        start = "python3 tools/uq.py session start --by x --model "
        self.assertTrue(blocked("claude-opus-5-6", "Edit"))
        self.assertTrue(blocked("gpt-6.1-sol", "apply_patch"))
        self.assertTrue(blocked("claude-opus-5-6", "Bash", start + "claude-fable-5-2"))
        self.assertTrue(blocked("claude-opus-5-6", "Bash", "git add -A && git commit -m x"))
        self.assertFalse(blocked("claude-opus-5-6", "Bash", "python3 tools/uq.py status --blind"))
        self.assertFalse(blocked("claude-fable-5-2", "Write"))
        self.assertFalse(blocked("gpt-6.3-astra", "Bash", start + "gpt-6.3-astra"))
        self.assertTrue(blocked("gpt-6-astra", "Bash", start + "gpt-6.3-astra"))
        self.assertFalse(blocked(None, "Edit"))
        self.assertFalse(blocked("claude-opus-5-6", "Edit", day=START - datetime.timedelta(days=1)))

    def test_both_tools_run_the_hook_and_start_on_an_accepted_model(self):
        for path in (".claude/settings.json", ".codex/hooks.json"):
            hooks = json.loads((ROOT / path).read_text(encoding="utf-8"))["hooks"]["PreToolUse"]
            self.assertIn("tools/model_gate.py", hooks[0]["hooks"][0]["command"])
        codex = (ROOT / ".codex" / "config.toml").read_text(encoding="utf-8")
        model = codex.split('model = "')[1].split('"')[0]
        self.assertIsNone(uq.model_problem(POLICY, {"date": START, "model": model}))
        self.assertIn(model, POLICY["start"]["Codex"])
