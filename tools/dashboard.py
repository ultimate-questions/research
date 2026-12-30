"""Build a portable, static index from the validated research ledger."""
import json
import os
from pathlib import Path
import re
import subprocess

try:
    from . import next_work, uq
except ImportError:
    import next_work, uq

ROOT = Path(__file__).resolve().parents[1]


def excerpt(body, heading):
    section = re.search(r"^## " + heading + r"[ \t]*\n(.*?)(?=^## |\Z)", body, re.M | re.S)
    if not section:
        return ""
    text = re.split(r"\n\s*\n|\n[-*] ", section[1].strip())[0]
    if text in uq.LOG_TEMPLATE.splitlines():
        return ""
    text = re.sub(r"^([-*] |\d+\. )", "", text)
    text = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", text)
    return " ".join(text.replace("**", "").replace("`", "").split())


def standing(ledger):
    """Plain summaries and goals the owner wrote in FOCUS.md, by question id."""
    path = ledger.root / "FOCUS.md"
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    goals = dict(re.findall(r"^\| `(q-[a-z0-9-]+)` \|[^|\n]*\| ([^|\n]+?) \|$", text, re.M))
    so_far = dict(re.findall(r"^- `(q-[a-z0-9-]+)`: (.+?)(?: \(`[^)\n]*\))?$", text, re.M))
    return {key: {"soFar": so_far.get(key, ""), "goal": goals.get(key, "")}
            for key in next_work.focus(ledger)}


def snapshot(ledger, history):
    questions = {
        key: {**{field: q.get(field) for field in ("title", "parent", "status", "resolution")},
              "path": ledger.paths[key]}
        for key, q in ledger.questions.items()
    }
    items = []
    topics = {session: set() for session in ledger.logs}
    for key, item in {**ledger.claims, **ledger.arguments}.items():
        question = item["question"]
        items.append(dict(question=question, level=ledger.levels[key][0], kind=ledger.kind_of(key),
                          title=item.get("statement") or item.get("title") or key, path=ledger.paths[key]))
        topics[item["created"]["session"]].add(question)

    tasks = []
    for key, task in ledger.tasks.items():
        if task["status"] not in ("open", "claimed"):
            continue
        targets = [target if target in questions else
                   (ledger.claims.get(target) or ledger.arguments.get(target) or {}).get("question")
                   for target in task["targets"]]
        tasks.append(dict(id=key, title=task["title"], status=task["status"], path=ledger.paths[key],
                          questions=list(filter(None, targets))))

    sessions = []
    order = {Path(path).stem: -i for i, path in enumerate(history)}
    for key in sorted(ledger.logs, key=lambda s: (str(ledger.logs[s]["date"]), order.get(s, 1), s),
                      reverse=True):
        log = ledger.logs[key]
        body = log["_body"]
        marker = next_work.marker(body)
        topic = marker[2] if marker else None
        if not topic and len(topics[key]) == 1:
            topic = next(iter(topics[key]))
        sessions.append(dict(id=key, date=str(log["date"]), by=log["by"], question=topic,
                             found=excerpt(body, "Found"),
                             next=excerpt(body, "Next"), model=log.get("model")))
    return dict(questions=questions, items=items, sources=len(ledger.sources), tasks=tasks,
                sessions=sessions, focus=next_work.focus(ledger), standing=standing(ledger))


def render(data):
    # A log entry can contain arbitrary HTML, including a closing script tag.
    assets = ROOT / "website"
    return ((assets / "index.html").read_text(encoding="utf-8")
            .replace("/* styles */", (assets / "style.css").read_text(encoding="utf-8"))
            .replace("/* app */", (assets / "app.js").read_text(encoding="utf-8"))
            .replace("/* snapshot */", json.dumps(data).replace("<", r"\u003c")))


def main():
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()

    ledger = uq.Ledger(ROOT)
    if ledger.errors:
        raise SystemExit("\n".join(ledger.errors))
    history = git("log", "--first-parent", "--format=", "--name-only", "--diff-filter=A", "--", "log")
    data = snapshot(ledger, history.splitlines())
    data["start"] = ledger.model_policy["start"]
    data.update(repo=os.getenv("GITHUB_REPOSITORY", "ultimate-questions/research"),
                sha=git("rev-parse", "HEAD"), date=git("log", "-1", "--format=%cs"))
    output = ROOT / "_site" / "index.html"
    output.parent.mkdir(exist_ok=True)
    output.write_text(render(data), encoding="utf-8")
    output.with_name("revision.txt").write_text(data["sha"] + "\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
