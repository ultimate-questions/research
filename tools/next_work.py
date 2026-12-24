"""Recommend one research contribution without exposing any estimates."""
import argparse
from collections import Counter
import hashlib
import re
import subprocess

try:
    from . import uq
except ImportError:
    import uq


def marker(body):
    match = re.search(r"^Work: (review|task|explore) ([a-z0-9-]+) (q-[a-z0-9-]+)$",
                      body, re.MULTILINE)
    return match.groups() if match else None


def focus(ledger):
    """Question ids the owner put first, from the Focus: lines of FOCUS.md."""
    path = ledger.root / "FOCUS.md"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    return re.findall(r"^Focus: (\S+)[ \t]*$", text, re.MULTILINE)


def reservations(ledger):
    """Read unmerged logs on fetched branches, whatever the branch is called, without
    running code from them. Some tools choose their own branch names."""
    def git(*args):
        return subprocess.run(["git", *args], cwd=ledger.root, stdout=subprocess.PIPE,
                              text=True, errors="replace").stdout

    seen = set(ledger.logs)
    for ref in git("for-each-ref", "--format=%(refname)", "refs/remotes").splitlines():
        for path in git("ls-tree", "--name-only", ref, "log/").splitlines():
            match = re.fullmatch(r"log/((\d{4})(\d{2})(\d{2})-[a-f0-9]+)\.md", path)
            if not match or match[1] in seen:
                continue
            seen.add(match[1])
            start = uq.as_date("-".join(match.groups()[1:]))
            if start and 0 <= (ledger.today - start).days <= uq.STALE_CLAIM_DAYS:
                work = marker(git("show", f"{ref}:{path}"))
                if work:
                    yield work[1]


def choose(ledger, session, skip, topic=None, first=()):
    """Pick one item. Work under a question in 'first' goes before all other work."""
    def area(chain):
        return next((q for q in chain if q in first), chain[-1])

    by = ledger.logs[session]["by"]
    history = [m for log in ledger.logs.values() if (m := marker(log["_body"]))]
    kinds = Counter(m[0] for m in history)
    used = Counter(m[1] for m in history)
    areas = Counter(area(chain) for _, _, q in history if (chain := ledger.question_chain(q)))
    busy = set()
    rows = []

    def offer(kind, key, q, skill, priority):
        chain = ledger.question_chain(q)
        if not chain or key in busy or key in skip or (topic and topic not in chain):
            return
        tie = hashlib.sha256(f"{session}/{key}".encode()).hexdigest()
        outside = not any(q in first for q in chain)
        rank = (outside, kinds[kind], areas[area(chain)], used[key], priority, tie)
        rows.append((rank, kind, key, q, skill))

    items = {**ledger.claims, **ledger.arguments}
    for task in ledger.tasks.values():
        if task["status"] == "claimed":
            busy.update(task["targets"])
    for key, task in ledger.tasks.items():
        targets = task["targets"]
        if task["status"] != "open" or task.get("skill") in (None, "assess-blind"):
            continue
        if busy.intersection(targets) or set(skip).intersection(t for t in targets if not t.startswith("q-")):
            continue
        for target in targets:
            q = target if target in ledger.questions else items.get(target, {}).get("question")
            offer("task", key, q, task["skill"], task["priority"])
    for priority, level, key, _, skill in ledger.gaps():
        item = items[key]
        if level < 1 or skill not in {"verify-sources", "check-faithfulness", "add-calc", "red-team"}:
            continue
        if by in {a.get("by") for a in ledger.authors(item)}:
            continue
        if any(c["by"] == by and c["of"] == ledger.stamp(key) for c in item["checks"]):
            continue
        offer("review", key, item["question"], skill, priority)
    parents = {q.get("parent") for q in ledger.questions.values()}
    for key, q in ledger.questions.items():
        if key not in parents and q["status"] in ("posed", "mapped"):
            offer("explore", key, key, "pose-question", q.get("priority", 3))
    if rows:
        return min(rows)[1:]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--session", required=True)
    parser.add_argument("--skip", action="append", default=[])
    parser.add_argument("--question")
    parser.add_argument("--all", action="store_true", help="ignore FOCUS.md")
    args = parser.parse_args()
    ledger = uq.Ledger()
    if ledger.errors or args.session not in ledger.logs:
        parser.error("Validate the ledger and start a session first.")
    skips = set(args.skip) | set(reservations(ledger))
    first = [] if args.all else focus(ledger)
    if unknown := [q for q in first if q not in ledger.questions]:
        parser.error("FOCUS.md names unknown questions: " + ", ".join(unknown))
    result = choose(ledger, args.session, skips, args.question, first)
    if not result:
        parser.error("No eligible work. Check the question filter and current reservations.")
    kind, key, q, skill = result
    print(f"Work: {kind} {key} {q}")
    print(ledger.questions[q]["title"])
    if first:
        inside = any(x in first for x in ledger.question_chain(q))
        print("In the current focus. Read FOCUS.md." if inside else
              "Outside the current focus: nothing eligible is left inside it, or --question led here.")
    print(f"Use .claude/skills/{skill}/SKILL.md")
    if kind == "task":
        print(f"Follow tasks/{key}.md and its completion criteria.")
    elif kind == "review":
        print(f"Check {key} independently. Follow the skill's reading order before opening the item.")
    else:
        print(f"Read questions/{q}.md. Find a missing distinction and a test that separates rivals.")
    print("Follow CONTINUE.md for reservation, evidence and handoff.")


if __name__ == "__main__":
    main()
