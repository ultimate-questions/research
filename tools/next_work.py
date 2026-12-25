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


def git(root, *args):
    return subprocess.run(["git", *args], cwd=root, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, text=True, errors="replace")


def active(ledger):
    """Recent sessions whose logs are on a fetched branch but not merged here. Reads
    every branch, since some tools choose their own names, and runs no code from them."""
    def read(*args):
        return git(ledger.root, *args).stdout

    # A session's own branch comes first: other branches may hold an older copy of its log.
    refs = read("for-each-ref", "--sort=-committerdate", "--format=%(refname)",
                "refs/remotes").splitlines()
    logs = [(ref, path) for ref in refs
            for path in read("ls-tree", "--name-only", ref, "log/").splitlines()]
    logs.sort(key=lambda x: not x[0].endswith("/s/" + x[1][4:-3]))
    seen = set(ledger.logs)
    for ref, path in logs:
        match = re.fullmatch(r"log/((\d{4})(\d{2})(\d{2})-[a-f0-9]+)\.md", path)
        if not match or match[1] in seen:
            continue
        seen.add(match[1])
        start = uq.as_date("-".join(match.groups()[1:]))
        if start and 0 <= (ledger.today - start).days <= uq.STALE_CLAIM_DAYS:
            body = read("show", f"{ref}:{path}")
            by = re.search(r"^by: (\S+)", body, re.MULTILINE)
            note = re.search(r"^Working on: (.+)$", body, re.MULTILINE)
            goal = re.search(r"^## Goal\n+(.+)$", body, re.MULTILINE)
            yield {"session": match[1], "by": by[1] if by else "?", "ref": ref,
                   "work": marker(body), "note": note[1] if note else None,
                   "goal": goal[1] if goal else ""}


def reservations(ledger):
    return [s["work"][1] for s in active(ledger) if s["work"]]


def fetch(root):
    """Bring in every branch, also in clones set up to follow a single one."""
    ok = True
    for remote in git(root, "remote").stdout.split():
        ok &= not git(root, "fetch", "--quiet", remote,
                      f"+refs/heads/*:refs/remotes/{remote}/*").returncode
    return ok


def show_active(ledger):
    sessions = list(active(ledger))
    if not sessions:
        print("No other unmerged session is visible.")
    for s in sessions:
        what = "not announced. Goal: " + (s["goal"][:100] or "none written")
        if s["work"]:
            what = "{} {} ({})".format(*s["work"])
        elif s["note"]:
            what = s["note"]
        pushed = git(ledger.root, "log", "-1", "--format=%cr", s["ref"]).stdout.strip()
        print(f"{s['session']}  {s['by']}  {what}")
        print(f"    {s['ref'][len('refs/remotes/'):]}, last push {pushed}")


def with_line(text, line):
    """Put the announcement under Goal, replacing an earlier one."""
    text = re.sub(r"^(Work|Working on): .*\n\n?", "", text, flags=re.MULTILINE)
    return re.sub(r"^## Goal\n+", lambda m: f"## Goal\n\n{line}\n\n", text, count=1, flags=re.MULTILINE)


def publish(ledger, session, line):
    """Commit this session's log alone and push the branch it is on."""
    root = ledger.root
    path = root / "log" / f"{session}.md"
    path.write_text(with_line(path.read_text(encoding="utf-8"), line), encoding="utf-8")
    name = f"log/{session}.md"
    git(root, "add", "--", name)
    if git(root, "diff", "--cached", "--quiet", "--", name).returncode:
        done = git(root, "commit", "-m", f"session {session}: announce work", "--", name)
        if done.returncode:
            raise SystemExit("Could not commit the announcement:\n" + done.stderr + done.stdout)
    pushed = git(root, "push", "-u", "origin", "HEAD")
    if pushed.returncode:
        raise SystemExit("Announced locally only, others cannot see it. The push failed:\n" + pushed.stderr)


def find(ledger, key):
    """The Work line for an item the human named."""
    if key in ledger.questions:
        return "explore", key, key
    if key in ledger.tasks:
        for target in ledger.tasks[key]["targets"]:
            q = target if target in ledger.questions else {**ledger.claims, **ledger.arguments}.get(target, {}).get("question")
            if q:
                return "task", key, q
    item = {**ledger.claims, **ledger.arguments}.get(key)
    if item:
        return "review", key, item["question"]


def choose(ledger, session, skip, topic=None, first=(), current=()):
    """Pick one item. Work under a question in 'first' goes before all other work.
    'current' holds the announced work of other sessions, so that new ones spread out."""
    def area(chain):
        return next((q for q in chain if q in first), chain[-1])

    by = ledger.logs[session]["by"]
    history = [m for log in ledger.logs.values() if (m := marker(log["_body"]))]
    history += current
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


def describe(ledger, result, first):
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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--session")
    parser.add_argument("--skip", action="append", default=[])
    parser.add_argument("--question")
    parser.add_argument("--all", action="store_true", help="ignore FOCUS.md")
    parser.add_argument("--active", action="store_true", help="list what other unmerged sessions are doing")
    parser.add_argument("--announce", action="store_true",
                        help="write the choice in this session's log, commit that file and push the branch")
    parser.add_argument("--item", help="with --announce: work the human named, by id")
    parser.add_argument("--note", help="with --announce: work that has no id, in a few words")
    args = parser.parse_args()
    if (args.item or args.note) and not args.announce:
        parser.error("--item and --note go with --announce.")
    if args.item and args.note:
        parser.error("Give --item or --note, not both.")
    # Choosing needs no calculation results, and some scripts take a minute or more.
    ledger = uq.Ledger(run_calc=False)
    if (args.active or args.announce) and not fetch(ledger.root):
        print("Warning: could not fetch every remote. This view may be out of date.")
    if args.active:
        return show_active(ledger)
    if ledger.errors or args.session not in ledger.logs:
        parser.error("Validate the ledger and start a session first.")
    if args.announce:
        branch = git(ledger.root, "branch", "--show-current").stdout.strip()
        head = git(ledger.root, "symbolic-ref", "--short", "refs/remotes/origin/HEAD").stdout.strip()
        default = head or "origin/main"
        if branch in ("", "main", "master", default[len("origin/"):]):
            parser.error("Create the session branch first. Nothing is announced on the default branch.")
        if not git(ledger.root, "cat-file", "-e", f"{default}:log/{args.session}.md").returncode:
            parser.error("That session is already merged. Start a new one.")
    if args.note:
        publish(ledger, args.session, "Working on: " + " ".join(args.note.split()))
        return print("Announced.")
    if args.item:
        work = find(ledger, args.item)
        if not work:
            parser.error(f"No question, task, claim or argument {args.item} with a question. Use --note.")
        others = [s["session"] for s in active(ledger) if s["work"] and s["work"][1] == args.item]
        publish(ledger, args.session, "Work: {} {} {}".format(*work))
        print("Announced.")
        if others:
            print("Also announced by " + ", ".join(others) + ". Tell the human before going on.")
        return
    first = [] if args.all else focus(ledger)
    if unknown := [q for q in first if q not in ledger.questions]:
        parser.error("FOCUS.md names unknown questions: " + ", ".join(unknown))
    skips = set(args.skip)
    given_up = False
    for _ in range(5):
        current = [s["work"] for s in active(ledger) if s["work"]]
        result = choose(ledger, args.session, skips | {w[1] for w in current},
                        args.question, first, current)
        if not result:
            if given_up:
                publish(ledger, args.session, "Working on: nothing yet, still choosing")
            parser.error("No eligible work. Check the question filter and current reservations.")
        if not args.announce:
            break
        publish(ledger, args.session, "Work: {} {} {}".format(*result[:3]))
        # Someone may have pushed the same choice in the meantime. Whoever sees that
        # gives way, so two sessions never both keep an item. Both may give it up.
        fetch(ledger.root)
        if result[1] not in reservations(ledger):
            print("Announced. Other sessions can see this now.")
            break
        skips.add(result[1])
        given_up = True
    else:
        publish(ledger, args.session, "Working on: nothing yet, still choosing")
        parser.error("Other sessions keep taking the same work. Run it again in a minute.")
    describe(ledger, result, first)
    print("Follow CONTINUE.md for reservation, evidence and handoff.")


if __name__ == "__main__":
    main()
