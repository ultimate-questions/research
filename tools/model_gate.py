"""Agent hook: stop a model outside tools/models.json from changing the ledger.

Claude Code (.claude/settings.json) and Codex (.codex/hooks.json) run this before a tool
call and pass the active model as JSON on stdin. Exit code 2 blocks the call. Reading and
asking questions stay open to every model. Uses the standard library only, so it works
before the project's requirements are installed.

A person can switch hooks off, so this is a prompt reminder and not proof. `uq.py guard`
applies the same list to the model each session log declares.
"""
import datetime
import json
import pathlib
import re
import sys

POLICY = pathlib.Path(__file__).resolve().with_name("models.json")
WRITES = re.compile(r"uq\.py\b.*\b(session\s+start|new|check|assess)\b"
                    r"|next_work\.py\b.*--announce|\bgit\b.*\b(commit|push)\b", re.S)


def problem(event, policy, today):
    """Why this tool call must not run, or None."""
    model = event.get("model")
    if today < datetime.date.fromisoformat(policy["from"]) or not isinstance(model, str) or not model:
        return None                     # older clients do not name the model; the guard still applies
    command = (event.get("tool_input") or {}).get("command")
    if event.get("tool_name") == "Bash" and not WRITES.search(str(command)):
        return None
    if model != "none" and any(re.fullmatch(p, model) for p in policy["allowed"].values()):
        declared = re.search(r"\bsession\s+start\b.*--model[= ]+[\"']?([^\s\"']+)", str(command), re.S)
        if declared and declared[1] != model:
            return "This session runs on %s. Declare that model, not %s." % (model, declared[1])
        return None
    return ("Ultimate Questions accepts work from %s. This session runs on %s, so it can read the "
            "project but not add to it. Tell the person to switch model and continue. New session: %s."
            % (" or ".join(n for n, p in policy["allowed"].items() if p != "none"), model,
               " or ".join("`%s`" % c for c in policy["start"].values())))


def main():
    try:
        event = json.load(sys.stdin)
        policy = json.loads(POLICY.read_text(encoding="utf-8"))
        why = problem(event, policy, datetime.datetime.now(datetime.timezone.utc).date())
    except (ValueError, KeyError, AttributeError, OSError) as e:
        print("model gate skipped: %s" % e, file=sys.stderr)
        return 0
    if why:
        print(why, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
