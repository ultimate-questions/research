#!/usr/bin/env python3
"""uq: command-line tool for the Ultimate Questions ledger.

  validate   check schema, references, machine checks and coherence
  status     print the state of the ledger (--write regenerates STATE.md)
  gaps       list what each item needs to reach its next validation level
  log        print the newest session logs (--next: only what they left to do)
  brief ID   print a blind briefing for a hypothesis or forecast
  compare Q  map rival hypotheses, shared sources and missing tests without estimates
  assess ID  record a credence in assessments/<session>.yaml
  check ID   record a check, stamped with the item's current content
  stamp ID   print the content stamp of an item
  pool       print pooled credences
  score      score resolved forecasts per contributor
  session    start a session: mint an id and create its log file
  new        scaffold a new item
  guard      (CI) check a change against the rules that keep history honest

Validation levels are never written by hand. They are computed here from the
checks and assessments recorded in the ledger. Every check and assessment
carries the stamp of the content it was made against, so editing an item
after it was checked makes those checks stop counting. See docs/validation.md.
"""
import argparse
import collections
import concurrent.futures
import datetime
import hashlib
import io
import json
import math
import os
import pathlib
import re
import secrets
import statistics
import subprocess
import sys
import tarfile
import tempfile

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.exit("PyYAML is required. Run: pip install -r tools/requirements.txt")

DEFAULT_ROOT = pathlib.Path(__file__).resolve().parent.parent


class StrictLoader(yaml.SafeLoader):
    """Safe YAML that refuses duplicate keys, so nothing can be silently overridden."""

    def construct_mapping(self, node, deep=False):
        seen = set()
        for key_node, _ in node.value:
            key = self.construct_object(key_node, deep=True)
            try:
                dup = key in seen
            except TypeError:
                raise yaml.constructor.ConstructorError(
                    None, None, "a mapping key must be a plain value", key_node.start_mark)
            if dup:
                raise yaml.constructor.ConstructorError(
                    None, None, "duplicate key %r" % (key,), key_node.start_mark)
            seen.add(key)
        return super().construct_mapping(node, deep)


def load_yaml(text):
    return yaml.load(text, Loader=StrictLoader)


ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SESSION_RE = re.compile(r"^\d{8}-[a-z0-9]{4,16}$")
SOURCE_KEY_RE = re.compile(r"^[a-z0-9_]+$")
HANDLE_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]*$")

LEVELS = ["stated", "supported", "checked", "challenged", "converged"]
CLAIM_KINDS = {"record": "r-", "computed": "c-", "hypothesis": "h-"}
CHECKS_FOR = {
    "record": {"source-verified", "red-team"},
    "computed": {"recomputed", "red-team"},
    "hypothesis": {"red-team"},
    "argument": {"faithfulness", "red-team"},
}
RESULTS = {"pass", "fail"}
QUESTION_TYPES = {"empirical", "formal", "conceptual", "evaluative", "mixed"}
DECIDABILITY = {"now", "in-principle", "no-known-method"}
QUESTION_STATUS = {"posed", "mapped", "checked", "challenged", "synthesized", "ill-posed"}
FORECAST_STATUS = {"open", "yes", "no", "void"}
TASK_STATUS = {"open", "claimed", "done", "dropped"}
TASK_TYPES = {"pose", "map", "verify", "red-team", "assess", "formalize",
              "forecast", "calc", "synthesize", "infra"}
DIRECTIONS = {"for", "against", "context"}
CONSTRAINT_TYPES = {"partition", "implies", "excludes", "chain"}
STALE_CLAIM_DAYS = 14
CALC_TIMEOUT = 600      # seconds for one run of a calc script
CALC_CACHE = ".uq_cache"
MAX_STATEMENT = 600
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
LEAN_NAME_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_.']*$")
NUMBER_LINT_RE = re.compile(r"\d\s*(%|percent\b|per cent\b)", re.I)

# Fields each kind of item may have, with the type a present value must have.
# A field that is absent or null is always accepted here; whether it is required
# is decided by the checks further down.
ACTOR = {"session": str, "by": str, "date": (str, datetime.date)}
_COMMON = {"id": str, "created": dict, "revisions": list, "checks": list}
SCHEMA = {
    "question": {"id": str, "title": str, "parent": str, "type": str, "decidability": str,
                 "status": str, "priority": int, "resolution": str},
    "record": dict(_COMMON, kind=str, question=str, statement=str, evidence=list, depends_on=list),
    "computed": dict(_COMMON, kind=str, question=str, statement=str, calc=dict, depends_on=list),
    "hypothesis": dict(_COMMON, kind=str, question=str, statement=str, evidence=list, cruxes=list,
                       given=str, implies=list, excludes=list),
    "argument": dict(_COMMON, title=str, question=str, logic=str, premises=list,
                     conclusion=(str, dict), formal=dict),
    "forecast": {"id": str, "question": str, "statement": str,
                 "resolves_by": (str, datetime.date), "resolution_source": str, "bears_on": list,
                 "status": str, "resolved_on": (str, datetime.date), "resolution_note": str,
                 "created": dict},
    "task": {"id": str, "title": str, "type": str, "targets": list, "skill": str, "status": str,
             "priority": int, "claimed_by": str, "claimed_on": (str, datetime.date),
             "created": dict},
}
SUBKEYS = {
    "created": {"session", "by", "date"},
    "revision": {"session", "by", "date", "note"},
    "check": {"type", "result", "of", "session", "by", "date", "fresh_context", "note"},
    "record-evidence": {"source", "locator", "quote"},
    "hypothesis-evidence": {"item", "direction", "note"},
    "premise": {"claim", "negated"},
    "calc": {"script", "key", "value", "rel_tol"},
    "formal": {"file", "theorem"},
    "bears_on": {"claim", "if_yes"},
    "assessment-file": {"session", "by", "date", "method", "family", "entries"},
    "assessment-entry": {"claim", "forecast", "of", "p", "lo", "hi", "blind", "rationale",
                         "supersedes"},
    "constraint": {"type", "name", "members", "given", "a", "b", "joint", "cond", "tol", "rel_tol"},
    "log": {"session", "by", "date"},
    "source": {"cite", "url", "doi", "pmid", "pmcid", "note"},
    "contributor": {"role", "joined", "note", "github", "setup"},
}


def read_item(path):
    """Read a Markdown file with YAML front matter. Returns (meta, body)."""
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError("file must start with a '---' front matter block")
    m = re.search(r"^---[ \t]*$", text[4:], re.M)
    if not m:
        raise ValueError("front matter block is not closed with '---'")
    meta = load_yaml(text[4:4 + m.start()]) or {}
    if not isinstance(meta, dict):
        raise ValueError("front matter must be a mapping")
    body = text[4 + m.end():].strip("\n")
    return meta, body


def as_date(value):
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, datetime.date):
        return value
    if isinstance(value, str):
        try:
            return datetime.date.fromisoformat(value)
        except ValueError:
            return None
    return None


def norm(text):
    """Collapse whitespace so that re-wrapping a line does not change a stamp."""
    return " ".join(str(text if text is not None else "").split())


def content_hash(data):
    text = json.dumps(data, sort_keys=True, ensure_ascii=False, default=str)
    # The leading letter keeps YAML from reading an all-digit stamp as a number.
    return "s" + hashlib.sha256(text.encode("utf-8")).hexdigest()[:9]


def is_prob(x):
    """A credence: a finite number strictly between 0 and 1."""
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x) and 0 < x < 1


def strip_lean(text):
    """Lean source with comments removed. Understands nested block comments, string
    literals and quoted identifiers, so that neither can hide code from the checks."""
    out, i, n, depth = [], 0, len(text), 0
    while i < n:
        two = text[i:i + 2]
        if depth:
            if two == "/-":
                depth, i = depth + 1, i + 2
            elif two == "-/":
                depth, i = depth - 1, i + 2
            else:
                if text[i] == "\n":
                    out.append("\n")
                i += 1
        elif two == "/-":
            depth, i = 1, i + 2
        elif two == "--":
            j = text.find("\n", i)
            i = n if j < 0 else j
        elif text[i] == '"':
            j = i + 1
            while j < n and text[j] != '"':
                j += 2 if text[j] == "\\" else 1
            out.append(text[i:j + 1])
            i = j + 1
        elif text[i] == "\u00ab":
            j = text.find("\u00bb", i)
            j = n if j < 0 else j + 1
            out.append(text[i:j])
            i = j
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def fmt_p(p):
    if p is None:
        return ""
    pct = 100.0 * p
    if pct >= 99 or pct <= 1:
        return ("%.2f" % pct).rstrip("0").rstrip(".") + "%"
    if pct < 10 or pct > 90:
        return ("%.1f" % pct).rstrip("0").rstrip(".") + "%"
    return "%.0f%%" % pct


def strong_components(nodes, edges):
    """Strongly connected components of a graph, each after every component it points to.

    nodes is an iterable of nodes and edges maps a node to the nodes it points to. Roots are
    taken in the order given and edges in the order listed, so for a graph without cycles the
    result is the depth-first order with inputs first. A component with more than one node,
    or a node that points to itself, is a cycle. Written without recursion: a long chain of
    dependencies must not exhaust the call stack.
    """
    index, low, on_stack, stack, out = {}, {}, set(), [], []
    for root in nodes:
        if root in index:
            continue
        index[root] = low[root] = len(index)
        stack.append(root)
        on_stack.add(root)
        work = [(root, iter(edges.get(root, ())))]
        while work:
            v, successors = work[-1]
            for w in successors:
                if w not in index:
                    index[w] = low[w] = len(index)
                    stack.append(w)
                    on_stack.add(w)
                    work.append((w, iter(edges.get(w, ()))))
                    break
                if w in on_stack:
                    low[v] = min(low[v], index[w])
            else:
                work.pop()
                if work:
                    parent = work[-1][0]
                    low[parent] = min(low[parent], low[v])
                if low[v] == index[v]:
                    comp = []
                    while True:
                        w = stack.pop()
                        on_stack.discard(w)
                        comp.append(w)
                        if w == v:
                            break
                    out.append(comp)
    return out


class Ledger:
    """Loads the ledger, validates it and computes levels and coherence."""

    def __init__(self, root=DEFAULT_ROOT, run_calc=True, lean=False, today=None,
                 strict_sessions=(), numbers=False, fresh_calc=False):
        self.root = pathlib.Path(root)
        self.run_calc = run_calc
        self.fresh_calc = fresh_calc                   # rerun every script, trust no kept result
        self.calcs_reused = 0
        self.lean = lean
        self.strict_sessions = set(strict_sessions)    # sessions that must be coherent
        self.numbers = numbers                         # show credences in messages
        self.today = today or datetime.date.today()
        self.errors, self.warnings = [], []
        self.questions, self.claims, self.arguments = {}, {}, {}
        self.forecasts, self.tasks, self.logs = {}, {}, {}
        self.sources, self.contributors = {}, {}
        self.assessment_files = []          # dicts: session, by, date, entries, _path
        self.constraints = []               # dicts with _path
        self.paths = {}                     # id -> relative path
        self.levels = {}                    # id -> (level:int, need:str, skill:str)
        self.violations = []                # coherence violations, with numbers
        self._calc_cache = {}
        self._stamps = {}
        self._dep_cycles = None
        self._load()
        self._check()
        self._compute_levels()
        self._coherence()

    # ------------------------------------------------------------ helpers
    def err(self, where, msg):
        self.errors.append("%s: %s" % (where, msg))

    def warn(self, where, msg):
        self.warnings.append("%s: %s" % (where, msg))

    def rel(self, path):
        return str(pathlib.Path(path).relative_to(self.root))

    def kind_of(self, iid):
        if iid in self.claims:
            return self.claims[iid].get("kind")
        if iid in self.arguments:
            return "argument"
        return None

    def _keys(self, d, name, where, label):
        """Report fields that the schema does not know. Catches typos and invented fields."""
        if not isinstance(d, dict):
            return
        for k in d:
            if not (isinstance(k, str) and (k in SUBKEYS[name] or k.startswith("_"))):
                self.err(where, "%s has an unknown field %r" % (label, k))

    def _shape(self, item, kind, where):
        """Check field names and types and make wrong-typed fields safe to iterate."""
        schema = SCHEMA[kind]
        for k in list(item):
            if not isinstance(k, str):
                self.err(where, "field names must be text, found %r" % (k,))
                del item[k]
            elif k.startswith("_"):
                continue
            elif k not in schema:
                self.err(where, "unknown field %r for a %s (levels and credences have no field: "
                                "they are computed or live in assessments/)" % (k, kind))
        for k, want in schema.items():
            v = item.get(k)
            if v is None:
                if want is list:
                    item[k] = []
                continue
            if isinstance(v, bool) or not isinstance(v, want):
                names = "/".join(t.__name__ for t in (want if isinstance(want, tuple) else (want,)))
                self.err(where, "%r must be a %s, found %r" % (k, names, v))
                item[k] = [] if want is list else None

    def authors(self, item):
        """Everyone who wrote or revised the checked content of an item."""
        out = [item.get("created") or {}]
        out += [r for r in item.get("revisions") or [] if isinstance(r, dict)]
        return out

    def lean_closure(self, file):
        """The Lean file and every project file it imports, directly or not."""
        base = self.root / "formal"
        todo, seen = [self.root / str(file)], []
        while todo:
            path = todo.pop()
            if path in seen or not path.is_file():
                continue
            seen.append(path)
            for mod in re.findall(r"^\s*import\s+([A-Za-z0-9_.]+)",
                                  strip_lean(path.read_text(encoding="utf-8")), re.M):
                todo.append(base / (mod.replace(".", "/") + ".lean"))
        return sorted(seen)

    def lean_hash(self, file):
        """Hash of the code (comments and layout ignored) that a theorem's meaning rests on."""
        h = hashlib.sha256()
        for path in self.lean_closure(file):
            h.update(self.rel(path).encode("utf-8") + b"\0")
            h.update(norm(strip_lean(path.read_text(encoding="utf-8"))).encode("utf-8") + b"\0")
        return h.hexdigest()

    def stamp(self, iid):
        """Short hash of the part of an item that checks and assessments are about."""
        if iid in self._stamps:
            return self._stamps[iid]
        if iid in self.claims:
            c = self.claims[iid]
            kind = c.get("kind")
            data = {"statement": norm(c.get("statement"))}
            if kind == "record":
                ev = [e for e in c.get("evidence") or [] if isinstance(e, dict)]
                data["evidence"] = [[norm(e.get("source")), norm(e.get("locator")), norm(e.get("quote"))]
                                    for e in ev]
                keys = sorted({e["source"] for e in ev if isinstance(e.get("source"), str)})
                data["sources"] = [[k, norm((self.sources.get(k) or {}).get("cite")),
                                    norm((self.sources.get(k) or {}).get("url"))] for k in keys]
            elif kind == "computed":
                calc = c.get("calc") if isinstance(c.get("calc"), dict) else {}
                script = self.root / str(calc.get("script", ""))
                data["calc"] = [calc.get("script"), calc.get("key"), calc.get("value"),
                                hashlib.sha256(script.read_bytes()).hexdigest() if script.is_file() else None]
                data["inputs"] = [c.get("depends_on"), calc.get("rel_tol")]
            else:
                data["given"] = c.get("given")
        elif iid in self.arguments:
            a = self.arguments[iid]
            concl = a.get("conclusion")
            formal = a.get("formal") if isinstance(a.get("formal"), dict) else None
            data = {"premises": [[p.get("claim"), bool(p.get("negated"))]
                                 for p in a.get("premises") or [] if isinstance(p, dict)],
                    "conclusion": [concl.get("claim"), bool(concl.get("negated"))]
                    if isinstance(concl, dict) else concl,
                    "formal": [formal.get("file"), formal.get("theorem"),
                               self.lean_hash(formal.get("file"))] if formal else None}
            # A proof review compares the actual propositions, not just their IDs.
            refs = data["premises"] + ([data["conclusion"]] if isinstance(concl, dict) else [])
            data["logic"] = norm(a.get("logic"))
            data["prose"] = norm(a.get("_body"))
            data["propositions"] = [self.stamp(cid) for cid, _ in refs
                                    if self.kind_of(cid) == "hypothesis"]
        elif iid in self.forecasts:
            f = self.forecasts[iid]
            data = {"statement": norm(f.get("statement")), "resolves_by": str(f.get("resolves_by"))}
        else:
            return None
        self._stamps[iid] = content_hash(data)
        return self._stamps[iid]

    def review_stamp(self, iid):
        """A red team reviews the case for a hypothesis. An estimate concerns its wording."""
        if self.kind_of(iid) != "hypothesis":
            return self.stamp(iid)
        c = self.claims[iid]
        # Restrict to known fields so malformed input cannot break JSON key sorting.
        links = [[norm(e.get(k)) for k in ("item", "direction", "note")]
                 for e in c["evidence"] if isinstance(e, dict)]
        return content_hash([self.stamp(iid), links, norm(c.get("_body")),
                             [list(map(norm, c[k])) for k in ("cruxes", "implies", "excludes")]])

    # ------------------------------------------------------------ loading
    def _load_items(self, folder, store):
        base = self.root / folder
        if not base.is_dir():
            return
        for p in sorted(base.rglob("*.md")):
            if p.name == "README.md":
                continue
            where = self.rel(p)
            try:
                meta, body = read_item(p)
            except Exception as e:  # noqa: BLE001
                self.err(where, "cannot parse: %s" % e)
                continue
            iid = meta.get("id")
            if not isinstance(iid, str) or iid != p.stem:
                self.err(where, "id %r must equal the file name %r" % (iid, p.stem))
                continue
            if not ID_RE.match(iid):
                self.err(where, "id must be lower-case words joined by hyphens")
                continue
            if iid in self.paths:
                self.err(where, "duplicate id, also defined in %s" % self.paths[iid])
                continue
            if "TODO" in json.dumps(meta, default=str, skipkeys=True):
                self.err(where, "front matter still contains TODO from the template")
            meta["_body"], meta["_path"] = body, where
            store[iid] = meta
            self.paths[iid] = where

    def _load_yaml_files(self, folder):
        base = self.root / folder
        out = []
        if not base.is_dir():
            return out
        for p in sorted(base.rglob("*.yaml")):
            where = self.rel(p)
            try:
                data = load_yaml(p.read_text(encoding="utf-8"))
            except Exception as e:  # noqa: BLE001
                self.err(where, "cannot parse: %s" % e)
                continue
            out.append((p, where, data))
        return out

    def _load(self):
        for p, where, data in self._load_yaml_files("contributors"):
            handle = p.stem
            if not HANDLE_RE.match(handle):
                self.err(where, "the file name must be a handle: letters, digits and hyphens")
                continue
            if data is not None and not isinstance(data, dict):
                self.err(where, "must be a mapping (role, joined, note) or empty")
                data = {}
            self._keys(data or {}, "contributor", where, "the file")
            self.contributors[handle] = data or {}

        self._load_items("questions", self.questions)
        self._load_items("claims", self.claims)
        self._load_items("arguments", self.arguments)
        self._load_items("forecasts", self.forecasts)
        self._load_items("tasks", self.tasks)

        for p, where, data in self._load_yaml_files("sources"):
            if not isinstance(data, dict):
                self.err(where, "must be a mapping of source key to details")
                continue
            for key, rec in data.items():
                if not SOURCE_KEY_RE.match(str(key)):
                    self.err(where, "bad source key %r" % key)
                elif key in self.sources:
                    self.err(where, "duplicate source key %r" % key)
                elif not isinstance(rec, dict) or not isinstance(rec.get("cite"), str):
                    self.err(where, "source %r needs a 'cite' string" % key)
                else:
                    self._keys(rec, "source", where, "source %r" % key)
                    self.sources[key] = rec

        for p, where, data in self._load_yaml_files("assessments"):
            if not isinstance(data, dict):
                self.err(where, "must be a mapping")
                continue
            data["_path"] = where
            data["_stem"] = p.stem
            self.assessment_files.append(data)

        for p, where, data in self._load_yaml_files("constraints"):
            if data is None:
                continue
            if not isinstance(data, list):
                self.err(where, "must be a list of constraints")
                continue
            for c in data:
                if isinstance(c, dict):
                    c["_path"] = where
                    self.constraints.append(c)
                else:
                    self.err(where, "each constraint must be a mapping")

        logdir = self.root / "log"
        if logdir.is_dir():
            for p in sorted(logdir.glob("*.md")):
                if p.name == "README.md":
                    continue
                where = self.rel(p)
                try:
                    meta, body = read_item(p)
                except Exception as e:  # noqa: BLE001
                    self.err(where, "cannot parse: %s" % e)
                    continue
                meta["_path"], meta["_body"] = where, body
                self.logs[p.stem] = meta

    # ------------------------------------------------------------ schema
    def _need_str(self, item, field, where):
        v = item.get(field)
        if not isinstance(v, str) or not v.strip():
            self.err(where, "missing or empty '%s'" % field)
            return False
        return True

    def _check_created(self, item, where):
        c = item.get("created")
        if not isinstance(c, dict):
            self.err(where, "missing 'created' (session, by, date)")
            item["created"] = {}
            return
        self._keys(c, "created", where, "created")
        self._check_actor(c, where, "created")

    def _check_actor(self, c, where, label):
        """Check session, by and date. A session belongs to exactly one contributor."""
        s, by = c.get("session"), c.get("by")
        if not isinstance(by, str) or by not in self.contributors:
            self.err(where, "%s.by %r has no file in contributors/" % (label, by))
            if not isinstance(by, str):
                c["by"] = by = None
        if not isinstance(s, str) or not SESSION_RE.match(s):
            self.err(where, "%s.session must look like 20270131-ab12cd" % label)
            if not isinstance(s, str):
                c["session"] = None
        elif s not in self.logs:
            self.err(where, "%s.session %s has no log/%s.md" % (label, s, s))
        elif self.logs[s].get("by") != by:
            self.err(where, "%s.by is %r but session %s belongs to %r"
                     % (label, by, s, self.logs[s].get("by")))
        if as_date(c.get("date")) is None:
            self.err(where, "%s.date must be an ISO date" % label)

    def _check_revisions(self, item, where):
        for i, r in enumerate(item.get("revisions") or []):
            label = "revisions[%d]" % i
            if not isinstance(r, dict):
                self.err(where, "%s must be a mapping" % label)
                continue
            self._keys(r, "revision", where, label)
            self._check_actor(r, where, label)
            if not isinstance(r.get("note"), str) or len(r["note"].strip()) < 10:
                self.err(where, "%s.note must say what was changed" % label)

    def _check_checks(self, item, kind, where, iid=None):
        self._check_revisions(item, where)
        for i, c in enumerate(item.get("checks") or []):
            label = "checks[%d]" % i
            if not isinstance(c, dict):
                self.err(where, "%s must be a mapping" % label)
                continue
            self._keys(c, "check", where, label)
            if not isinstance(c.get("type"), str) or c["type"] not in CHECKS_FOR[kind]:
                self.err(where, "%s.type must be one of %s for a %s"
                         % (label, sorted(CHECKS_FOR[kind]), kind))
                c["type"] = None
            if not isinstance(c.get("result"), str) or c["result"] not in RESULTS:
                self.err(where, "%s.result must be pass or fail (in quotes if you type it)" % label)
                c["result"] = None
            self._check_actor(c, where, label)
            if not isinstance(c.get("note"), str) or len(c["note"].strip()) < 20:
                self.err(where, "%s.note must say what was actually done (20+ characters)" % label)
            if "fresh_context" in c and not isinstance(c["fresh_context"], bool):
                self.err(where, "%s.fresh_context must be true or false" % label)
            if not isinstance(c.get("of"), str):
                self.err(where, "%s.of is missing: record checks with 'uq.py check'" % label)
            elif iid and c["of"] != self.review_stamp(iid):
                self.warn(where, "%s was made against an earlier version of this item "
                                 "and no longer counts" % label)

    def _ref(self, iid, where, field, store=None, kind=None):
        """Check that iid refers to an existing item. Returns True if valid."""
        if not isinstance(iid, str):
            self.err(where, "%s must be an id, found %r" % (field, iid))
            return False
        ok = iid in store if store is not None else iid in self.paths
        if not ok:
            self.err(where, "%s refers to unknown id %r" % (field, iid))
            return False
        if kind and self.kind_of(iid) != kind:
            self.err(where, "%s: %r must be a %s" % (field, iid, kind))
            return False
        return True

    def _check(self):
        self._check_logs()
        self._check_questions()
        self._check_claims()
        self._check_arguments()
        self._check_forecasts()
        self._check_tasks()
        self._check_assessments()
        self._check_constraints()

    def _check_logs(self):
        for stem, meta in self.logs.items():
            where = meta["_path"]
            self._keys(meta, "log", where, "the front matter")
            if not SESSION_RE.match(stem):
                self.err(where, "log file name must be a session id like 20270131-ab12cd")
            if meta.get("session") != stem:
                self.err(where, "'session' must equal the file name")
            if not isinstance(meta.get("by"), str) or meta["by"] not in self.contributors:
                self.err(where, "'by' %r has no file in contributors/" % (meta.get("by"),))
                if not isinstance(meta.get("by"), str):
                    meta["by"] = None
            d = as_date(meta.get("date"))
            if d is None:
                self.err(where, "'date' must be an ISO date")
            elif SESSION_RE.match(stem) and d.strftime("%Y%m%d") != stem[:8]:
                self.err(where, "'date' must be the date in the session id")
            if NUMBER_LINT_RE.search(meta.get("_body") or ""):
                self.warn(where, "the log contains a percentage. Logs are read by blind assessors: "
                                 "make sure it is not a credence")

    def _check_questions(self):
        for qid, q in self.questions.items():
            where = q["_path"]
            self._shape(q, "question", where)
            if not qid.startswith("q-"):
                self.err(where, "question ids start with 'q-'")
            self._need_str(q, "title", where)
            self._need_str(q, "resolution", where)
            if q.get("type") not in QUESTION_TYPES:
                self.err(where, "type must be one of %s" % sorted(QUESTION_TYPES))
            if q.get("decidability") not in DECIDABILITY:
                self.err(where, "decidability must be one of %s" % sorted(DECIDABILITY))
            if q.get("status") not in QUESTION_STATUS:
                self.err(where, "status must be one of %s" % sorted(QUESTION_STATUS))
            if q.get("priority") not in (1, 2, 3):
                self.err(where, "priority must be 1, 2 or 3")
                q["priority"] = 3
            parent = q.get("parent")
            if parent is not None:
                if parent == qid:
                    self.err(where, "a question cannot be its own parent")
                    q["parent"] = None
                elif not self._ref(parent, where, "parent", self.questions):
                    q["parent"] = None
        for qid in self.questions:      # cycles
            seen, cur = set(), qid
            while cur is not None and cur in self.questions:
                if cur in seen:
                    self.err(self.questions[qid]["_path"], "parent chain loops")
                    break
                seen.add(cur)
                cur = self.questions[cur].get("parent")

    def root_question(self, qid):
        seen = set()
        while qid in self.questions and qid not in seen:
            seen.add(qid)
            parent = self.questions[qid].get("parent")
            if parent is None or parent not in self.questions:
                return qid
            qid = parent
        return qid

    def question_chain(self, qid):
        """The question and all its ancestors."""
        out = []
        while qid in self.questions and qid not in out:
            out.append(qid)
            qid = self.questions[qid].get("parent")
        return out

    def _calc_problem(self, calc):
        script, key, value = calc.get("script"), calc.get("key"), calc.get("value")
        if not isinstance(script, str) or not isinstance(key, str):
            return "calc needs 'script' and 'key'"
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            return "calc.value must be a finite number"
        tol = calc.get("rel_tol", 0.01)
        if isinstance(tol, bool) or not isinstance(tol, (int, float)) or not 0 < tol <= 0.1:
            return "calc.rel_tol must be above 0 and at most 0.1"
        path = (self.root / script).resolve()
        if (self.root / "calc").resolve() not in path.parents or path.suffix != ".py":
            return "calc.script must be a .py file under calc/"
        if not path.is_file():
            return "calc.script %s does not exist" % script
        return None

    def _check_claims(self):
        for cid, c in self.claims.items():
            where = c["_path"]
            kind = c.get("kind")
            if not isinstance(kind, str) or kind not in CLAIM_KINDS:
                self.err(where, "kind must be one of %s" % sorted(CLAIM_KINDS))
                c["kind"] = kind = "record"
            elif not cid.startswith(CLAIM_KINDS[kind]):
                self.err(where, "a %s id must start with '%s'" % (kind, CLAIM_KINDS[kind]))
            self._shape(c, kind, where)
            if self._need_str(c, "statement", where):
                st = c["statement"].strip()
                if "\n\n" in st:
                    self.err(where, "statement must be a single paragraph")
                if len(st) > MAX_STATEMENT:
                    self.err(where, "statement is %d characters; keep it under %d and move detail "
                                    "to the body" % (len(st), MAX_STATEMENT))
            if isinstance(c.get("question"), str):
                if self._ref(c["question"], where, "question", self.questions):
                    want = "claims/%s/" % self.root_question(c["question"])[2:]
                    if not where.startswith(want):
                        self.err(where, "belongs under %s, the folder of its root question" % want)
            else:
                self.err(where, "missing 'question'")
            self._check_created(c, where)
            for dep in c.get("depends_on") or []:
                if self._ref(dep, where, "depends_on", self.claims) \
                        and self.claims[dep].get("kind") == "hypothesis":
                    self.err(where, "depends_on names the hypothesis %r: an input must be a record "
                                    "or a calculation" % dep)
            if cid in self._dependency_cycles():
                self.err(where, "depends_on forms a cycle: %s"
                         % " -> ".join(self._dependency_cycles()[cid]))

            if kind == "record":
                for i, e in enumerate(c["evidence"]):
                    label = "evidence[%d]" % i
                    if not isinstance(e, dict):
                        self.err(where, "%s must be a mapping with 'source'" % label)
                        continue
                    self._keys(e, "record-evidence", where, label)
                    if not isinstance(e.get("source"), str) or e["source"] not in self.sources:
                        self.err(where, "%s.source must be a key in sources/" % label)
                    for field in ("locator", "quote"):
                        if e.get(field) is not None and not isinstance(e[field], str):
                            self.err(where, "%s.%s must be text" % (label, field))
                            e[field] = None
            elif kind == "computed":
                calc = c.get("calc")
                if calc is not None:
                    self._keys(calc, "calc", where, "calc")
                    problem = self._calc_problem(calc)
                    if problem:
                        self.err(where, problem)
                        c["calc"] = None
            else:
                if not all(isinstance(x, str) and x.strip() for x in c["cruxes"]):
                    self.err(where, "'cruxes' must be a list of sentences")
                    c["cruxes"] = []
                for i, e in enumerate(c["evidence"]):
                    label = "evidence[%d]" % i
                    if not isinstance(e, dict) or not isinstance(e.get("item"), str):
                        self.err(where, "%s needs 'item' (a claim or argument id)" % label)
                        continue
                    self._keys(e, "hypothesis-evidence", where, label)
                    if e["item"] == cid:
                        self.err(where, "%s: a hypothesis cannot be evidence for itself" % label)
                    elif e["item"] not in self.claims and e["item"] not in self.arguments:
                        self.err(where, "%s.item refers to unknown id %r" % (label, e["item"]))
                    if not isinstance(e.get("direction"), str) or e["direction"] not in DIRECTIONS:
                        self.err(where, "%s.direction must be for, against or context" % label)
                    if e.get("note") is not None and not isinstance(e["note"], str):
                        self.err(where, "%s.note must be text" % label)
                        e["note"] = None
                given = c.get("given")
                if given is not None:
                    if given == cid:
                        self.err(where, "'given' cannot be the hypothesis itself")
                        c["given"] = None
                    elif not self._ref(given, where, "given", self.claims, "hypothesis"):
                        c["given"] = None
                for field in ("implies", "excludes"):
                    for other in c[field]:
                        if other == cid:
                            self.err(where, "'%s' cannot list the hypothesis itself" % field)
                        elif self._ref(other, where, field, self.claims, "hypothesis"):
                            self.constraints.append({"type": field, "a": cid, "b": other,
                                                     "_path": where})
                text = " ".join([c.get("_body") or ""] + c["cruxes"] +
                                [str(e.get("note") or "") for e in c["evidence"] if isinstance(e, dict)])
                if NUMBER_LINT_RE.search(text):
                    self.warn(where, "a percentage appears in the body, a crux or an evidence note. "
                                     "If it is a credence, move it to assessments/: blind assessors "
                                     "read this file")
            self._check_checks(c, kind, where, cid)

    def _check_arguments(self):
        for aid, a in self.arguments.items():
            where = a["_path"]
            self._shape(a, "argument", where)
            if not aid.startswith("arg-"):
                self.err(where, "argument ids start with 'arg-'")
            self._need_str(a, "title", where)
            self._need_str(a, "logic", where)
            if isinstance(a.get("question"), str):
                self._ref(a["question"], where, "question", self.questions)
            else:
                self.err(where, "missing 'question'")
            self._check_created(a, where)
            if not a["premises"]:
                self.err(where, "'premises' must be a non-empty list")
                a["_bad"] = True
            good = []
            for i, pr in enumerate(a["premises"]):
                label = "premises[%d]" % i
                if not isinstance(pr, dict) or not isinstance(pr.get("claim"), str):
                    self.err(where, "%s needs 'claim'" % label)
                    a["_bad"] = True
                    continue
                self._keys(pr, "premise", where, label)
                if "negated" in pr and not isinstance(pr["negated"], bool):
                    self.err(where, "%s.negated must be true or false" % label)
                    a["_bad"] = True
                if self._ref(pr["claim"], where, label + ".claim", self.claims, "hypothesis"):
                    good.append(pr)
                else:
                    a["_bad"] = True
            a["premises"] = good
            concl = a.get("conclusion")
            if concl != "contradiction":
                if not isinstance(concl, dict) or not isinstance(concl.get("claim"), str):
                    self.err(where, "conclusion must be 'contradiction' or a mapping with 'claim'")
                    a["conclusion"], a["_bad"] = "contradiction", True
                else:
                    self._keys(concl, "premise", where, "conclusion")
                    if "negated" in concl and not isinstance(concl["negated"], bool):
                        self.err(where, "conclusion.negated must be true or false")
                        a["_bad"] = True
                    if not self._ref(concl["claim"], where, "conclusion.claim", self.claims, "hypothesis"):
                        a["conclusion"], a["_bad"] = "contradiction", True
            f = a.get("formal")
            if f is not None:
                self._keys(f, "formal", where, "formal")
                problem = None
                if not isinstance(f.get("file"), str) or not isinstance(f.get("theorem"), str):
                    problem = "formal needs 'file' and 'theorem'"
                elif not LEAN_NAME_RE.match(f["theorem"]):
                    problem = "formal.theorem must be a Lean name such as UQ.kalam"
                else:
                    path = (self.root / f["file"]).resolve()
                    if (self.root / "formal").resolve() not in path.parents or path.suffix != ".lean":
                        problem = "formal.file must be a .lean file under formal/"
                if problem:
                    self.err(where, problem)
                    a["formal"] = None
            self._check_checks(a, "argument", where, aid)

    def _check_forecasts(self):
        for fid, f in self.forecasts.items():
            where = f["_path"]
            if isinstance(f.get("status"), bool):       # YAML reads a bare yes or no as a boolean
                f["status"] = "yes" if f["status"] else "no"
            self._shape(f, "forecast", where)
            if not fid.startswith("fc-"):
                self.err(where, "forecast ids start with 'fc-'")
            self._need_str(f, "statement", where)
            self._need_str(f, "resolution_source", where)
            if isinstance(f.get("question"), str):
                self._ref(f["question"], where, "question", self.questions)
            else:
                self.err(where, "missing 'question'")
            self._check_created(f, where)
            if as_date(f.get("resolves_by")) is None:
                self.err(where, "resolves_by must be an ISO date")
            status = f.get("status")
            if status not in FORECAST_STATUS:
                self.err(where, "status must be one of %s" % sorted(FORECAST_STATUS))
            if status in ("yes", "no", "void"):
                if as_date(f.get("resolved_on")) is None:
                    self.err(where, "a resolved forecast needs resolved_on")
                self._need_str(f, "resolution_note", where)
            elif status == "open" and as_date(f.get("resolves_by")) and \
                    as_date(f["resolves_by"]) < self.today:
                self.warn(where, "past its resolves_by date and still open")
            for i, b in enumerate(f["bears_on"]):
                label = "bears_on[%d]" % i
                if not isinstance(b, dict) or not isinstance(b.get("claim"), str):
                    self.err(where, "%s needs 'claim'" % label)
                    continue
                self._keys(b, "bears_on", where, label)
                self._ref(b["claim"], where, label + ".claim", self.claims, "hypothesis")
                if not isinstance(b.get("if_yes"), str) or b["if_yes"] not in ("up", "down"):
                    self.err(where, "%s.if_yes must be up or down" % label)

    def _check_tasks(self):
        skills = self.root / ".claude" / "skills"
        for tid, t in self.tasks.items():
            where = t["_path"]
            self._shape(t, "task", where)
            if not tid.startswith("t-"):
                self.err(where, "task ids start with 't-'")
            self._need_str(t, "title", where)
            if t.get("type") not in TASK_TYPES:
                self.err(where, "type must be one of %s" % sorted(TASK_TYPES))
            if t.get("status") not in TASK_STATUS:
                self.err(where, "status must be one of %s" % sorted(TASK_STATUS))
                t["status"] = "open"
            if t.get("priority") not in (1, 2, 3):
                self.err(where, "priority must be 1, 2 or 3")
                t["priority"] = 3
            self._check_created(t, where)
            for target in t["targets"]:
                self._ref(target, where, "targets")
            skill = t.get("skill")
            if skill is not None and not (ID_RE.match(skill) and (skills / skill / "SKILL.md").is_file()):
                self.err(where, "skill %r does not exist under .claude/skills" % skill)
            if t.get("status") == "claimed":
                if t.get("claimed_by") not in self.contributors:
                    self.err(where, "a claimed task needs claimed_by, a handle from contributors/")
                d = as_date(t.get("claimed_on"))
                if d is None:
                    self.err(where, "a claimed task needs claimed_on")
                elif (self.today - d).days > STALE_CLAIM_DAYS:
                    self.warn(where, "claimed %d days ago; anyone may take it over"
                              % (self.today - d).days)

    def _check_assessments(self):
        seen_sessions = set()
        same_day = {}
        for af in self.assessment_files:
            where = af["_path"]
            self._keys({k: v for k, v in af.items() if not str(k).startswith("_")},
                       "assessment-file", where, "the file")
            s = af.get("session")
            if s != af["_stem"]:
                self.err(where, "'session' must equal the file name")
                af["session"] = s = af["_stem"]
            if s in seen_sessions:
                self.err(where, "second assessment file for session %s" % s)
            seen_sessions.add(s)
            self._check_actor(af, where, "file")
            if isinstance(s, str) and s in self.logs and \
                    as_date(af.get("date")) != as_date(self.logs[s].get("date")):
                self.err(where, "'date' must equal the date of log/%s.md" % s)
            if not isinstance(af.get("method"), str) or len(af["method"].strip()) < 10:
                self.err(where, "'method' must say how the estimates were made: blind or not, "
                                "by a person or by which kind of agent")
            family = af.get("family", "unknown")
            if not isinstance(family, str) or not ID_RE.fullmatch(family):
                self.err(where, "family must be a lower-case identifier, human or unknown")
                af["family"] = "unknown"
            entries = af.get("entries")
            if not isinstance(entries, list):
                self.err(where, "'entries' must be a list")
                af["entries"] = []
                continue
            seen = set()
            for i, e in enumerate(entries):
                label = "entries[%d]" % i
                if not isinstance(e, dict):
                    self.err(where, "%s must be a mapping" % label)
                    continue
                self._keys(e, "assessment-entry", where, label)
                if ("claim" in e) == ("forecast" in e):
                    self.err(where, "%s needs exactly one of 'claim' or 'forecast'" % label)
                    e["p"] = None
                    continue
                key = "claim" if "claim" in e else "forecast"
                target = e[key]
                if not isinstance(target, str):
                    self.err(where, "%s.%s must be an id" % (label, key))
                    e["p"] = None
                    continue
                if target in seen:
                    self.err(where, "%s: %s is assessed twice in this session" % (label, target))
                seen.add(target)
                if key == "claim":
                    known = self._ref(target, where, label + ".claim", self.claims, "hypothesis")
                    if not isinstance(e.get("blind"), bool):
                        self.err(where, "%s.blind must be true or false" % label)
                    if not isinstance(e.get("rationale"), str) or len(e["rationale"].strip()) < 20:
                        self.err(where, "%s.rationale must give a reason (20+ characters)" % label)
                else:
                    known = self._ref(target, where, label + ".forecast", self.forecasts)
                if not known:
                    e["p"] = None
                    continue
                if not isinstance(e.get("of"), str):
                    self.err(where, "%s.of is missing: record estimates with 'uq.py assess'" % label)
                elif e["of"] != self.stamp(target):
                    self.warn(where, "%s: %s was reworded after this assessment, "
                                     "which no longer counts" % (label, target))
                sup = e.get("supersedes")
                if sup is not None:
                    earlier = next((x for x in self.assessment_files
                                    if x.get("session") == sup and x is not af), {})
                    prior = earlier.get("entries")
                    if not isinstance(sup, str) or sup[:8] > s[:8] or sup == s \
                            or earlier.get("by") != af.get("by") or not isinstance(prior, list) \
                            or not any(isinstance(x, dict) and x.get(key) == target for x in prior):
                        self.err(where, "%s.supersedes must name an earlier session of yours "
                                        "that assessed %s" % (label, target))
                        e["supersedes"] = None
                    elif sup[:8] == s[:8]:
                        # Suffixes are random, so the explicit link orders same-day sessions.
                        links = same_day.setdefault(target, {})
                        ancestor = sup
                        while ancestor != s and ancestor in links:
                            ancestor = links[ancestor]
                        if ancestor == s:
                            self.err(where, "%s.supersedes creates a cycle for %s" % (label, target))
                            e["supersedes"] = None
                        else:
                            links[s] = sup
                p = e.get("p")
                if not is_prob(p):
                    self.err(where, "%s.p must be a number strictly between 0 and 1, written like 0.1"
                             % label)
                    e["p"] = None
                    continue
                lo, hi = e.get("lo", p), e.get("hi", p)
                if not (is_prob(lo) and is_prob(hi) and lo <= p <= hi):
                    self.err(where, "%s needs 0 < lo <= p <= hi < 1" % label)

    def _check_constraints(self):
        for c in self.constraints:
            where = c["_path"]
            self._keys(c, "constraint", where, "a constraint")
            t = c.get("type")
            if not isinstance(t, str) or t not in CONSTRAINT_TYPES:
                self.err(where, "constraint type must be one of %s" % sorted(CONSTRAINT_TYPES))
                c["_bad"] = True
                continue
            for field in ("tol", "rel_tol"):
                v = c.get(field)
                if v is not None and (isinstance(v, bool) or not isinstance(v, (int, float))
                                      or not 0 <= v <= 0.5):
                    self.err(where, "constraint %s must be a number between 0 and 0.5" % field)
                    c["_bad"] = True
            ids = []
            if t == "partition":
                members = c.get("members")
                if not isinstance(members, list) or len(members) < 2 or \
                        not all(isinstance(m, str) for m in members) or len(set(members)) != len(members):
                    self.err(where, "partition needs 'members': two or more distinct hypothesis ids")
                    c["_bad"] = True
                    continue
                if not isinstance(c.get("name"), str):
                    self.err(where, "partition needs a 'name'")
                    c["name"] = "unnamed"
                ids = list(members)
                if c.get("given") is not None:
                    ids.append(c["given"])
            elif t in ("implies", "excludes"):
                ids = [c.get("a"), c.get("b")]
            elif t == "chain":
                ids = [c.get("joint"), c.get("cond"), c.get("given")]
            for iid in ids:
                if not isinstance(iid, str) or self.kind_of(iid) != "hypothesis":
                    self.err(where, "%s constraint refers to %r, which is not a hypothesis" % (t, iid))
                    c["_bad"] = True
            if c.get("_bad"):
                continue
            if t == "partition":
                if any(self.claims[m].get("given") != c.get("given") for m in members):
                    self.err(where, "partition members must use the partition's conditioning event")
                    c["_bad"] = True
                statements = [norm(self.claims[m].get("statement")) for m in members]
                if len(statements) != len(set(statements)):
                    self.err(where, "partition contains identical statements under different IDs")
                    c["_bad"] = True
            elif t in ("implies", "excludes"):
                if self.claims[c["a"]].get("given") != self.claims[c["b"]].get("given"):
                    self.err(where, "%s requires the same conditioning event on both sides" % t)
                    c["_bad"] = True
            elif t == "chain":
                if self.claims[c["cond"]].get("given") != c["given"] or any(
                        self.claims[c[k]].get("given") for k in ("joint", "given")):
                    self.err(where, "chain requires P(joint), P(cond | given) and P(given)")
                    c["_bad"] = True

    # ------------------------------------------------------------ levels
    def active_assessments(self, target, key="claim"):
        """Assessments that still count: made against the current wording and not superseded."""
        rows = []
        for af in self.assessment_files:
            for e in af.get("entries") or []:
                if isinstance(e, dict) and e.get("p") is not None \
                        and isinstance(e.get(key), str) and e[key] == target:
                    rows.append((af, e))
        dropped = {(af.get("by"), e["supersedes"]) for af, e in rows
                   if isinstance(e.get("supersedes"), str)}
        current = self.stamp(target)
        own = {a.get("session") for a in self.authors(self.claims.get(target) or {})}
        out = []
        for af, e in rows:
            if (af.get("by"), af.get("session")) in dropped or e.get("of") != current:
                continue
            out.append({"session": af.get("session"), "by": af.get("by"),
                        "family": af.get("family", "unknown"), "date": str(af.get("date")),
                        "p": e["p"], "lo": e.get("lo", e["p"]), "hi": e.get("hi", e["p"]),
                        # an estimate made in a session that wrote the hypothesis is never blind
                        "blind": e.get("blind") is True and af.get("session") not in own,
                        "rationale": e.get("rationale", "")})
        return out

    @staticmethod
    def blind_diversity(rows):
        """Two blind reports must differ in both person and declared origin.

        Two unaided people count separately. Unknown provenance earns no diversity.
        """
        known = [x for x in rows if x["blind"] and x["family"] != "unknown"]
        origins = {("human", x["by"]) if x["family"] == "human" else ("model", x["family"])
                   for x in known}
        return len(origins) >= 2 and len({x["by"] for x in known}) >= 2

    def pool(self, target, key="claim"):
        """One voice per contributor: the median over contributors of each one's median.

        A contributor who assesses the same item in ten sessions still counts once.
        """
        a = self.active_assessments(target, key)
        if not a:
            return None
        voices = {}
        for x in a:
            voices.setdefault(x["by"], []).append(x["p"])
        ps = [x["p"] for x in a]
        return {"p": statistics.median(statistics.median(v) for v in voices.values()),
                "min": min(ps), "max": max(ps), "n": len(a),
                "sessions": len({x["session"] for x in a}),
                "contributors": len(voices),
                "diverse": self.blind_diversity(a),
                "blind": sum(1 for x in a if x["blind"])}

    def _tier(self, check, item):
        """How independent a check is from everyone who wrote the item: 0 to 3."""
        who = {a.get("by") for a in self.authors(item)}
        when = {a.get("session") for a in self.authors(item)}
        if check.get("by") not in who and check.get("session") not in when:
            return 3
        if check.get("session") not in when:
            return 2
        if check.get("fresh_context") is True:
            return 1
        return 0

    def _best(self, item, ctype):
        """Return (best independence tier among standing passes, blocked).

        Any fail blocks the item, whoever recorded it. Only a later pass from another
        session clears the block. Passes recorded before a fail stop counting.
        """
        current = self.review_stamp(item.get("_id"))
        best, blocked = -1, False
        failures = set()
        for c in item.get("checks") or []:
            if not isinstance(c, dict) or c.get("type") != ctype or c.get("of") != current:
                continue
            tier = self._tier(c, item)
            if c.get("result") == "fail":
                best, blocked = -1, True
                failures.add(c.get("session"))
            elif c.get("result") == "pass":
                if blocked and (tier < 2 or c.get("session") in failures):
                    continue
                best, blocked = max(best, tier), False
                failures.clear()
        return best, blocked

    def _calc_store(self, script):
        """Where a script's result is kept: a name that changes with its bytes, the tool's rules
        for running it and the Python that ran it."""
        h = hashlib.sha256(b"uq-calc-1\0" + sys.version.encode() + b"\0" + script.encode() + b"\0")
        h.update((self.root / script).read_bytes())
        return self.root / CALC_CACHE / (h.hexdigest() + ".json")

    def _run_once(self, script):
        """Run a script in isolated mode. Returns (output, problem)."""
        try:
            out = subprocess.run([sys.executable, "-I", str(self.root / script)],
                                 capture_output=True, text=True, timeout=CALC_TIMEOUT,
                                 cwd=str(self.root))
        except Exception as e:  # noqa: BLE001
            return None, "calc script could not run: %s" % e
        if out.returncode != 0:
            return None, "calc script failed: %s" % out.stderr.strip()[-300:]
        return out.stdout, None

    def run_calcs(self, scripts):
        """Fill self._calc_cache. Each script runs twice and must print the same JSON object both
        times. An unchanged script that already passed is not run again unless fresh_calc is set.
        Different scripts run side by side, at most one process per processor."""
        todo = []
        for script in sorted(set(scripts) - set(self._calc_cache)):
            store = self._calc_store(script)
            if not self.fresh_calc and store.is_file():
                try:
                    kept = json.loads(store.read_text(encoding="utf-8"))
                except (OSError, ValueError):
                    kept = None
                if isinstance(kept, dict):
                    self._calc_cache[script] = kept
                    self.calcs_reused += 1
                    continue
            todo.append((script, store))
        if not todo:
            return
        with concurrent.futures.ThreadPoolExecutor(max_workers=os.cpu_count() or 1) as pool:
            runs = [[pool.submit(self._run_once, script) for _ in range(2)] for script, _ in todo]
            runs = [[f.result() for f in pair] for pair in runs]
        for (script, store), pair in zip(todo, runs):
            self._calc_cache[script] = result = self._calc_verdict(script, pair)
            if result is None or store != self._calc_store(script):     # edited while it ran
                continue
            try:
                store.parent.mkdir(exist_ok=True)
                part = store.with_suffix(".%d.tmp" % os.getpid())
                part.write_text(json.dumps(result), encoding="utf-8")
                os.replace(part, store)
            except OSError:
                pass            # a read-only checkout still validates, only more slowly

    def _calc_verdict(self, script, pair):
        problem = next((p for _, p in pair if p), None)
        if problem:
            self.err(script, problem)
            return None
        if pair[0][0] != pair[1][0]:
            self.err(script, "calc script printed different output on two runs; "
                             "it must be deterministic")
            return None
        try:
            result = json.loads(pair[0][0])
        except ValueError as e:
            self.err(script, "calc script did not print JSON: %s" % e)
            return None
        if not isinstance(result, dict):
            self.err(script, "calc script must print one JSON object")
            return None
        return result

    def _level_record(self, c):
        ev = c.get("evidence") or []
        if not ev or not all(isinstance(e, dict) and (e.get("locator") or e.get("quote")) for e in ev):
            return 0, "add evidence: a source plus a locator or quote for each entry", "add-claim"
        sv, sv_blocked = self._best(c, "source-verified")
        rt, rt_blocked = self._best(c, "red-team")
        if sv_blocked or rt_blocked:
            return 1, "a failed check is unresolved: correct the record (and add yourself to " \
                      "revisions) or have another session recheck it", "verify-sources"
        if sv < 1:
            return 1, "a source-verified check by a fresh-context subagent or another session", \
                "verify-sources"
        if sv < 2 or rt < 2:
            need = []
            if sv < 2:
                need.append("a source-verified check from another session")
            if rt < 2:
                need.append("a red-team pass from another session")
            return 2, " and ".join(need), "verify-sources" if sv < 2 else "red-team"
        if sv < 3:
            return 3, "a source-verified check by a different contributor", "verify-sources"
        return 4, "", ""

    def _level_computed(self, c):
        calc = c.get("calc")
        if not calc:
            return 0, "add a reproducible script under calc/ and reference it", "add-calc"
        if not self.run_calc:
            return 1, "calc not run in this invocation", "add-calc"
        result = self._calc_cache.get(calc["script"])
        got = result.get(calc["key"]) if isinstance(result, dict) else None
        tol = calc.get("rel_tol", 0.01)
        want = calc["value"]
        if isinstance(got, bool) or not isinstance(got, (int, float)) or not math.isfinite(got) \
                or abs(got - want) > tol * max(abs(want), 1e-300):
            self.err(c["_path"], "calc gives %r for %r but the claim states %r" % (got, calc["key"], want))
            return 1, "the script does not reproduce the stated value", "add-calc"
        rc, blocked = self._best(c, "recomputed")
        if blocked or self._best(c, "red-team")[1]:
            return 1, "a failed recomputation or red-team check is unresolved", "add-calc"
        if rc < 2:
            return 2, "an independent recomputation from another session", "add-calc"
        if c.get("_id") in self._dependency_cycles():
            return 3, "inputs that do not depend on this calculation: depends_on forms a cycle", \
                "add-calc"
        # An input is a record or a calculation. A hypothesis is a judgment and verifies no value.
        deps_ok = all(self.claims.get(d, {}).get("kind") in ("record", "computed")
                      and self.levels.get(d, (0,))[0] >= 2
                      for d in c.get("depends_on") or [] if isinstance(d, str))
        if rc < 3 or not deps_ok:
            return 3, "a recomputation by a different contributor and all inputs at L2 or higher", \
                "add-calc"
        return 4, "", ""

    def _level_hypothesis(self, c):
        a = self.active_assessments(c["_id"])
        if not c.get("cruxes") or not a:
            return 0, "list cruxes and add a first assessment with a rationale", "assess-blind"
        sessions = {x["session"] for x in a}
        contributors = {x["by"] for x in a}
        blind = sum(1 for x in a if x["blind"])
        rt, blocked = self._best(c, "red-team")
        if blocked:
            return 1, "a failed red-team check is unresolved", "red-team"
        if len(sessions) < 2 or blind < 1:
            return 1, "a blind assessment from another session", "assess-blind"
        diverse = self.blind_diversity(a)
        if len(sessions) < 3 or not diverse or rt < 2:
            need = []
            if len(sessions) < 3 or blind < 2:
                need.append("more blind assessments (3 sessions, 2 of them blind)")
            if not diverse:
                need.append("blind assessments from different contributors using different "
                            "model families or unaided human judgment")
            if rt < 2:
                need.append("a red-team pass from another session")
            return 2, "; ".join(need), "assess-blind" if len(sessions) < 3 or not diverse else "red-team"
        ps = [x["p"] for x in a]
        same_side = all(p >= 0.95 for p in ps) or all(p <= 0.05 for p in ps)
        pooled = self.pool(c["_id"])["p"]
        extreme = pooled >= 0.99 or pooled <= 0.01
        if not (extreme and same_side and len(a) >= 5 and len(contributors) >= 3 and rt >= 3):
            return 3, "convergence needs 5 assessments from 3 contributors, all of them beyond 0.95 or " \
                      "all below 0.05, pooled beyond 0.99 or 0.01 and a red-team pass by a " \
                      "different contributor", ""
        side = "for" if pooled > 0.5 else "against"
        for e in c["evidence"]:
            if not isinstance(e, dict) or e.get("direction") != side or not isinstance(e.get("item"), str):
                continue
            target = e["item"]
            if self.levels.get(target, (0,))[0] < 3:
                continue
            if self.kind_of(target) == "record":
                return 4, "", ""
            conclusion = self.arguments.get(target, {}).get("conclusion")
            if isinstance(conclusion, dict) and conclusion.get("claim") == c["_id"] and \
                    bool(conclusion.get("negated")) == (side == "against"):
                return 4, "", ""
        return 3, "needs a challenged record or a reviewed argument bearing on the agreed side", "red-team"

    def _formal_ok(self, a):
        """Static check of the Lean text. The real check is 'validate --lean'."""
        f = a["formal"]
        path = self.root / f["file"]
        if not path.is_file():
            return "formal.file %s does not exist" % f["file"]
        short = f["theorem"].split(".")[-1]
        own = strip_lean(path.read_text(encoding="utf-8"))
        if not re.search(r"^\s*(?:@\[[^\]]*\]\s*)?(?:protected\s+)?theorem\s+%s(?![\w.'])"
                         % re.escape(short), own, re.M):
            return "theorem %s not found in %s (comments do not count)" % (short, f["file"])
        for p in self.lean_closure(f["file"]):
            code = strip_lean(p.read_text(encoding="utf-8"))
            rel = self.rel(p)
            m = re.search(r"\b(sorry|admit|sorryAx|skipKernelTC|native_decide)\b", code)
            if m:
                return "%s contains '%s'" % (rel, m.group(1))
            if re.search(r"^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial)\s+)*"
                         r"(?:axiom|opaque|unsafe)\b", code, re.M):
                return "%s declares an axiom, an opaque constant or unsafe code; " \
                       "premises must be hypotheses of the theorem" % rel
            if re.search(r"^\s*import\s+Lean\b", code, re.M):
                return "%s imports Lean's metaprogramming library, which is not allowed here" % rel
        return None

    def _level_argument(self, a):
        if a.get("_bad"):
            return 0, "fix the errors in its premises or conclusion", "formalize-argument"
        f = a.get("formal")
        if not f:
            return 0, "formalise it in formal/ and reference the theorem", "formalize-argument"
        problem = self._formal_ok(a)
        if problem:
            self.err(a["_path"], problem)
            return 1, problem, "formalize-argument"
        if self.lean:
            if not self._lean_build():
                return 1, "lake build fails", "formalize-argument"
            axioms = self._lean_axioms().get(f["theorem"])
            if not isinstance(axioms, set):
                self.err(a["_path"], "theorem %s: %s" % (f["theorem"], axioms or "not checked"))
                return 1, "Lean does not confirm the theorem", "formalize-argument"
            extra = sorted(axioms - ALLOWED_AXIOMS)
            if extra:
                self.err(a["_path"], "theorem %s rests on axioms that are not allowed: %s"
                         % (f["theorem"], ", ".join(extra)))
                return 1, "remove the extra axioms", "formalize-argument"
        fa, blocked = self._best(a, "faithfulness")
        _, rt_blocked = self._best(a, "red-team")
        if blocked or rt_blocked:
            return 1, "a failed faithfulness or red-team check is unresolved", "formalize-argument"
        if fa < 2:
            return 2, "a faithfulness check from another session", "check-faithfulness"
        if fa < 3:
            return 3, "a faithfulness check by a different contributor", "check-faithfulness"
        return 4, "", ""

    def _lean_build(self):
        if "_lean" not in self._calc_cache:
            try:
                out = subprocess.run(["lake", "build"], cwd=str(self.root / "formal"),
                                     capture_output=True, text=True, timeout=900)
                ok = out.returncode == 0
                if not ok:
                    self.err("formal", "lake build failed:\n" + (out.stdout + out.stderr)[-800:])
            except Exception as e:  # noqa: BLE001
                self.err("formal", "could not run lake build: %s" % e)
                ok = False
            self._calc_cache["_lean"] = ok
        return self._calc_cache["_lean"]

    def _lean_axioms(self):
        """Ask Lean which axioms each referenced theorem rests on: {theorem: set, or an error text}."""
        if "_axioms" in self._calc_cache:
            return self._calc_cache["_axioms"]
        wanted = {}
        for a in self.arguments.values():
            f = a.get("formal")
            if f and (self.root / f["file"]).is_file():
                rel = pathlib.PurePosixPath(f["file"]).relative_to("formal").with_suffix("")
                wanted[f["theorem"]] = ".".join(rel.parts)
        result = {}
        if wanted and self._lean_build():
            probe = self.root / "formal" / ".uq_axioms_check.lean"
            lines = ["import %s" % m for m in sorted(set(wanted.values()))]
            lines += ["#print axioms %s" % t for t in sorted(wanted)]
            try:
                probe.write_text("\n".join(lines) + "\n", encoding="utf-8")
                out = subprocess.run(["lake", "env", "lean", probe.name], cwd=str(probe.parent),
                                     capture_output=True, text=True, timeout=600)
                text = out.stdout + out.stderr
            except Exception as e:  # noqa: BLE001
                text = "could not run lean: %s" % e
            finally:
                if probe.exists():
                    probe.unlink()
            for t in wanted:
                if re.search(r"'%s' does not depend on any axioms" % re.escape(t), text):
                    result[t] = set()
                    continue
                m = re.search(r"'%s' depends on axioms:\s*\[(.*?)\]" % re.escape(t), text, re.S)
                if m:
                    result[t] = {x.strip() for x in m.group(1).split(",") if x.strip()}
                    continue
                said = [ln for ln in text.splitlines() if t in ln]
                result[t] = "Lean does not know it. Check the namespace and that its file is " \
                            "imported from formal/UQ.lean. Lean said: " \
                            + (said[-1] if said else text.strip()[-300:])
        self._calc_cache["_axioms"] = result
        return result

    def _dependency_graph(self):
        """Which claims each claim names in depends_on: {id: [id, ...]}, existing claims only."""
        graph = {}
        for cid, c in self.claims.items():
            deps = c.get("depends_on")
            graph[cid] = [d for d in deps if isinstance(d, str) and d in self.claims] \
                if isinstance(deps, list) else []
        return graph

    def _dependency_cycles(self):
        """Claims that depend on themselves through depends_on: {id: [id, ..., id]}.

        The value is a shortest cycle that starts and ends at the claim, so every member of a
        cycle is reported in the same way whatever its id.
        """
        if self._dep_cycles is None:
            graph = self._dependency_graph()
            found = {}
            for comp in strong_components(sorted(graph), graph):
                members = set(comp)
                if len(comp) == 1 and comp[0] not in graph[comp[0]]:
                    continue
                for start in comp:
                    # Breadth first from start back to start, inside the component.
                    came, queue = {}, collections.deque([start])
                    while queue:
                        v = queue.popleft()
                        for w in graph[v]:
                            if w == start:
                                path = [v]
                                while path[-1] != start:
                                    path.append(came[path[-1]])
                                found[start] = path[::-1] + [start]
                                queue.clear()
                                break
                            if w in members and w not in came:
                                came[w] = v
                                queue.append(w)
            self._dep_cycles = found
        return self._dep_cycles

    def _inputs_first(self, order):
        """Put each claim after the claims it names in depends_on.

        A calculation's level asks for the levels of its inputs, so an input that is itself a
        calculation has to be levelled first. Without this the answer depended on the order of
        the ids. Everything else keeps its place. The members of a cycle stay together, in the
        given order: validation rejects a cycle and no member's level rests on another's.
        """
        place = {cid: i for i, cid in enumerate(order)}
        out = []
        for comp in strong_components(order, self._dependency_graph()):
            out.extend(sorted(comp, key=place.__getitem__))
        return out

    def _compute_levels(self):
        if self.run_calc:
            self.run_calcs(c["calc"]["script"] for c in self.claims.values()
                           if c["kind"] == "computed" and c.get("calc"))
        # A hypothesis can depend on a reviewed argument, never on a vote for another hypothesis.
        for aid, a in self.arguments.items():
            a["_id"] = aid
            self.levels[aid] = self._level_argument(a)
        order = sorted(self.claims, key=lambda k: {"record": 0, "computed": 1, "hypothesis": 2}
                       .get(self.claims[k]["kind"], 3))
        for cid in self._inputs_first(order):
            c = self.claims[cid]
            c["_id"] = cid
            fn = {"record": self._level_record, "computed": self._level_computed,
                  "hypothesis": self._level_hypothesis}[c["kind"]]
            self.levels[cid] = fn(c)

    # ------------------------------------------------------------ coherence
    def _coherence(self):
        """Check every session's credences against the constraints and the argument bounds.

        A session named in strict_sessions must be coherent: that is the session being
        written or merged. Earlier sessions only get warnings, because their files cannot
        be edited and a constraint added later must not break the ledger. Their owner
        repairs them by superseding the estimates in a new session.
        """
        for af in self.assessment_files:
            s = af.get("session")
            strict = s in self.strict_sessions
            cred = {}
            for e in af.get("entries") or []:
                if not (isinstance(e, dict) and isinstance(e.get("claim"), str)
                        and e.get("p") is not None and e.get("of") == self.stamp(e["claim"])):
                    continue
                if not strict and self._superseded(e["claim"], s, af.get("by")):
                    continue                # the owner has already replaced this estimate
                cred[e["claim"]] = e["p"]
            for v in self._violations(cred):
                text = v["detail"] if strict or self.numbers else v["plain"]
                if v["soft"]:
                    self.warn(af["_path"], "credences break a bound that is not enforced yet: %s" % text)
                    continue
                self.violations.append("session %s: %s" % (s, v["detail"]))
                (self.err if strict else self.warn)(af["_path"], "incoherent credences: %s" % text)
        # Session suffixes are random. For each contributor use the latest active
        # day per claim, taking a median for ties. A composite is diagnostic only.
        latest = {}
        pooled = {}
        for cid, c in self.claims.items():
            if c["kind"] == "hypothesis":
                for row in self.active_assessments(cid):
                    days = latest.setdefault(row["by"], {}).setdefault(cid, {})
                    days.setdefault(row["date"], []).append(row)
                pl = self.pool(cid)
                if pl:
                    pooled[cid] = pl["p"]
        for by, claims in latest.items():
            recent = {cid: days[max(days)] for cid, days in claims.items()}
            if len({r["session"] for rows in recent.values() for r in rows}) < 2:
                continue
            cred = {cid: statistics.median(r["p"] for r in rows) for cid, rows in recent.items()}
            for v in self._violations(cred):
                self.warn("across sessions for %s" % by, v["detail"] if self.numbers else v["plain"])
        for v in self._violations(pooled):
            if not v["soft"]:
                self.warn("pooled credences", v["detail"] if self.numbers else v["plain"])

    def _superseded(self, claim, session, by):
        """True if the same contributor replaced this session's estimate of a claim later."""
        return any(af.get("by") == by and isinstance(e, dict) and e.get("claim") == claim
                   and e.get("supersedes") == session
                   for af in self.assessment_files for e in af.get("entries") or [])

    def _violations(self, cred):
        """Violations among a set of credences, as dicts with a plain text (no numbers),
        a detailed text and 'soft' for bounds that are reported but not yet enforced."""
        out = []

        def add(plain, detail, where, soft=False):
            out.append({"plain": "%s [%s]" % (plain, where), "detail": "%s [%s]" % (detail, where),
                        "soft": soft})

        def tol(c, field, default):
            return c[field] if c.get(field) is not None else default

        for c in self.constraints:
            if c.get("_bad"):
                continue
            t, where = c["type"], c["_path"]
            if t == "partition":
                members = c["members"]
                if not all(m in cred for m in members):
                    continue
                total = sum(cred[m] for m in members)
                if abs(total - 1.0) > tol(c, "tol", 0.02):
                    add("partition '%s' does not sum to 1" % c.get("name"),
                        "partition '%s' sums to %.3f, expected 1" % (c.get("name"), total), where)
            elif t == "implies":
                a, b = c["a"], c["b"]
                if a in cred and b in cred and cred[a] > cred[b] + 0.005:
                    add("%s implies %s but is given more credence" % (a, b),
                        "%s (%.3f) implies %s (%.3f) but is given more credence"
                        % (a, cred[a], b, cred[b]), where)
            elif t == "excludes":
                a, b = c["a"], c["b"]
                if a in cred and b in cred and cred[a] + cred[b] > 1.005:
                    add("%s and %s exclude each other but their credences sum to more than 1" % (a, b),
                        "%s and %s exclude each other but sum to %.3f" % (a, b, cred[a] + cred[b]),
                        where)
            elif t == "chain":
                j, cd, g = c["joint"], c["cond"], c["given"]
                if all(x in cred for x in (j, cd, g)):
                    prod = cred[cd] * cred[g]
                    diff = abs(cred[j] - prod)
                    if diff > tol(c, "tol", 0.02) and diff > tol(c, "rel_tol", 0.25) * max(cred[j], prod):
                        add("%s does not match %s x %s" % (j, cd, g),
                            "%s is %.3f but %s x %s = %.3f" % (j, cred[j], cd, g, prod), where)
        for aid, a in self.arguments.items():
            level = self.levels.get(aid, (0,))[0]
            if a.get("_bad") or level < 2:
                continue
            # a formalisation that nobody else has compared with the prose does not yet bind anyone
            soft = level < 3
            prem = a["premises"]
            if not prem or not all(p["claim"] in cred for p in prem):
                continue
            doubt = sum((cred[p["claim"]] if p.get("negated") else 1 - cred[p["claim"]]) for p in prem)
            concl = a["conclusion"]
            if concl == "contradiction":
                if doubt < 1 - 0.005:
                    add("%s proves its premises cannot all be true, yet the doubts about them "
                        "sum to less than 1" % aid,
                        "%s proves its premises cannot all be true, yet the doubts about them "
                        "sum to only %.3f (need 1 or more)" % (aid, doubt), a["_path"], soft)
            elif concl["claim"] in cred:
                pc = cred[concl["claim"]]
                pc = 1 - pc if concl.get("negated") else pc
                if pc < 1 - doubt - 0.005:
                    add("%s is valid, so its conclusion needs more credence than it has, "
                        "given the premises" % aid,
                        "%s is valid, so its conclusion needs at least %.3f; it has %.3f"
                        % (aid, 1 - doubt, pc), a["_path"], soft)
        return out

    # ------------------------------------------------------------ reports
    def gaps(self):
        rows = []
        for iid, (level, need, skill) in self.levels.items():
            if not need:
                continue
            item = self.claims.get(iid) or self.arguments.get(iid)
            q = self.questions.get(item.get("question"), {})
            rows.append((q.get("priority", 3), level, iid, need, skill))
        rows.sort()
        return rows

    def claims_for(self, qid):
        return sorted(c for c, v in self.claims.items() if v.get("question") == qid)

    def render_state(self, blind=False):
        """Render STATE.md. With blind=True every credence is left out."""
        L = []
        add = L.append
        add("# State of the ledger")
        add("")
        add("Generated by `python3 tools/uq.py status --write`. Do not edit by hand."
            if not blind else "Blind view: credences are hidden so that you can still assess blind.")
        add("Levels: L0 stated, L1 supported, L2 checked, L3 challenged, L4 converged. "
            "See [docs/validation.md](docs/validation.md).")
        add("")
        add("## Summary")
        add("")
        add("| Kind | Total | L0 | L1 | L2 | L3 | L4 |")
        add("|---|---|---|---|---|---|---|")
        groups = [("Records", [c for c, v in self.claims.items() if v["kind"] == "record"]),
                  ("Computed", [c for c, v in self.claims.items() if v["kind"] == "computed"]),
                  ("Hypotheses", [c for c, v in self.claims.items() if v["kind"] == "hypothesis"]),
                  ("Arguments", list(self.arguments))]
        for name, ids in groups:
            counts = [sum(1 for i in ids if self.levels[i][0] == lv) for lv in range(5)]
            add("| %s | %d | %s |" % (name, len(ids), " | ".join(str(x) for x in counts)))
        add("")
        open_fc = [f for f, v in self.forecasts.items() if v.get("status") == "open"]
        open_tasks = [t for t, v in self.tasks.items() if v.get("status") == "open"]
        claimed = [t for t, v in self.tasks.items() if v.get("status") == "claimed"]
        add("- Questions: %d" % len(self.questions))
        add("- Sources: %d" % len(self.sources))
        add("- Forecasts: %d open, %d resolved" % (len(open_fc), len(self.forecasts) - len(open_fc)))
        add("- Tasks: %d open, %d claimed" % (len(open_tasks), len(claimed)))
        add("- Sessions logged: %d, contributors: %d" % (len(self.logs), len(self.contributors)))
        add("- Coherence violations: %d" % len(self.violations))
        add("")

        add("## Map")
        add("")
        add("```mermaid")
        add("flowchart LR")
        add('    root(["ultimate questions"])')
        for qid in sorted(self.questions):
            q = self.questions[qid]
            n = sum(1 for v in list(self.claims.values()) + list(self.arguments.values())
                    if qid in self.question_chain(v.get("question")))
            add('    %s["%s<br/>%s, %d item%s"]' % (qid.replace("-", "_"), qid, q.get("status"),
                                                  n, "" if n == 1 else "s"))
        for qid in sorted(self.questions):
            parent = self.questions[qid].get("parent")
            add("    %s --> %s" % (parent.replace("-", "_") if parent in self.questions else "root",
                                   qid.replace("-", "_")))
        add("```")
        add("")

        add("## Questions")
        add("")

        def walk(parent, depth):
            kids = sorted((q for q, v in self.questions.items() if v.get("parent") == parent),
                          key=lambda q: (self.questions[q].get("priority", 3), q))
            for qid in kids:
                q = self.questions[qid]
                cl = self.claims_for(qid)
                args = [a for a, v in self.arguments.items() if v.get("question") == qid]
                below = sum(1 for v in list(self.claims.values()) + list(self.arguments.values())
                            if v.get("question") != qid
                            and qid in self.question_chain(v.get("question")))
                bits = [str(q.get("type")), "decidable: %s" % q.get("decidability"), str(q.get("status"))]
                if cl or args:
                    bits.append("%d claim%s, %d argument%s" % (len(cl), "" if len(cl) == 1 else "s",
                                                             len(args), "" if len(args) == 1 else "s"))
                if below:
                    bits.append("%d more under its sub-questions" % below)
                if not (cl or args or below):
                    bits.append("nothing recorded yet")
                add("%s- **%s** %s (%s)" % ("  " * depth, qid, q.get("title", ""), "; ".join(bits)))
                walk(qid, depth + 1)
        walk(None, 0)
        add("")

        add("## Hypotheses")
        add("")
        add("Pooled credence is the median of contributor medians. Levels here describe review "
            "and agreement. Neither establishes truth. Blind counts refer to sessions.")
        add("")
        if blind:
            add("| Hypothesis | Level | Sessions | Contributors | Blind |")
            add("|---|---|---|---|---|")
        else:
            add("| Hypothesis | Level | Pooled | | Spread | Sessions | Contributors | Blind |")
            add("|---|---|---|---|---|---|---|---|")
        hyps = sorted((c for c, v in self.claims.items() if v["kind"] == "hypothesis"),
                      key=lambda c: (self.root_question(self.claims[c].get("question")), c))
        for cid in hyps:
            pl = self.pool(cid)
            lv = self.levels[cid][0]
            if blind:
                add("| [%s](%s) | L%d | %d | %d | %d |" % (
                    cid, self.paths[cid], lv, pl["sessions"] if pl else 0,
                    pl["contributors"] if pl else 0, pl["blind"] if pl else 0))
            elif pl:
                spread = "%s to %s" % (fmt_p(pl["min"]), fmt_p(pl["max"])) if pl["n"] > 1 else ""
                filled = int(round(pl["p"] * 10))
                bar = "\u2588" * filled + "\u2591" * (10 - filled)
                add("| [%s](%s) | L%d | %s | %s | %s | %d | %d | %d |" % (
                    cid, self.paths[cid], lv, fmt_p(pl["p"]), bar, spread,
                    pl["sessions"], pl["contributors"], pl["blind"]))
            else:
                add("| [%s](%s) | L%d | not assessed | | | 0 | 0 | 0 |" % (cid, self.paths[cid], lv))
        add("")

        add("## Arguments")
        add("")
        add("| Argument | Conclusion | Lean file | Level |")
        add("|---|---|---|---|")
        for aid in sorted(self.arguments):
            a = self.arguments[aid]
            concl = a["conclusion"]
            if concl == "contradiction":
                ctext = "the premises are jointly inconsistent"
            else:
                ctext = ("not " if concl.get("negated") else "") + concl["claim"]
            lv = self.levels[aid][0]
            add("| [%s](%s) | %s | %s | L%d |" % (aid, self.paths[aid], ctext,
                                                 a["formal"]["file"] if a.get("formal") else "none", lv))
        add("")
        add("This report reads Lean files statically. Run `python3 tools/uq.py validate --lean` "
            "to build the proofs and check their axioms.")
        add("")

        add("## Records and computed claims")
        add("")
        add("| Claim | Kind | Level |")
        add("|---|---|---|")
        for cid in sorted(c for c, v in self.claims.items() if v["kind"] != "hypothesis"):
            add("| [%s](%s) | %s | L%d |" % (cid, self.paths[cid], self.claims[cid]["kind"],
                                            self.levels[cid][0]))
        add("")

        add("## Open forecasts")
        add("")
        if open_fc:
            add("| Forecast | Resolves by | Pooled |")
            add("|---|---|---|")
            for fid in sorted(open_fc, key=lambda f: str(self.forecasts[f].get("resolves_by"))):
                pl = self.pool(fid, "forecast")
                add("| [%s](%s) | %s | %s |" % (fid, self.paths[fid], self.forecasts[fid].get("resolves_by"),
                                               "hidden" if blind else
                                               fmt_p(pl["p"]) if pl else ""))
        else:
            add("None.")
        add("")

        add("## Tasks")
        add("")
        listed = sorted(open_tasks + claimed, key=lambda t: (self.tasks[t].get("priority", 3), t))
        if listed:
            add("| Task | Type | Priority | Status |")
            add("|---|---|---|---|")
            for tid in listed:
                t = self.tasks[tid]
                st = t["status"] + (" by %s" % t.get("claimed_by") if t["status"] == "claimed" else "")
                add("| [%s](%s) %s | %s | %s | %s |" % (tid, self.paths[tid], t.get("title", ""),
                                                      t.get("type"), t.get("priority"), st))
        else:
            add("None.")
        add("")

        add("## Coherence")
        add("")
        if self.violations and blind:
            add("%d violations. Run `python3 tools/uq.py validate` to see them." % len(self.violations))
        elif self.violations:
            for v in self.violations:
                add("- %s" % v)
        else:
            add("No within-session violations detected where all terms were assessed. "
                "Run `validate` for cross-session and pooled warnings.")
        add("")

        add("## What each item needs next")
        add("")
        add("Routine verification work is not written as tasks. It is computed from the ledger. "
            "Run `python3 tools/uq.py gaps` for the full list.")
        add("")
        by_need = {}
        for _, level, iid, need, skill in self.gaps():
            by_need.setdefault((level, need, skill), []).append(iid)
        for (level, need, skill), ids in sorted(by_need.items()):
            add("- **L%d, %d items** need: %s%s" % (level, len(ids), need,
                                                   " (skill: `%s`)" % skill if skill else ""))
        add("")
        return "\n".join(L)


# ---------------------------------------------------------------- commands
def is_ledger(root):
    root = pathlib.Path(root)
    if (root / "questions").is_dir() and (root / "contributors").is_dir():
        return True
    print("%s does not look like a ledger: it has no questions/ or contributors/ folder" % root)
    return False


def item_text(item):
    return norm(item.get("statement") or item.get("title") or "")


def constraint_ids(c):
    """Every hypothesis id a constraint mentions."""
    ids = list(c.get("members") or []) if isinstance(c.get("members"), list) else []
    ids += [c.get(k) for k in ("given", "a", "b", "joint", "cond")]
    return [i for i in ids if isinstance(i, str)]


def cmd_validate(args):
    strict = list(args.session or [])
    led = Ledger(args.root, run_calc=not args.no_calc, lean=args.lean,
                 strict_sessions=strict, numbers=args.numbers, fresh_calc=args.fresh)
    for s in strict:
        if s not in led.logs:
            print("error: --session %s has no log/%s.md" % (s, s))
            return 1
    for w in led.warnings:
        print("warning: " + w)
    for e in led.errors:
        print("error: " + e)
    print("%d items, %d sources, %d session logs: %d errors, %d warnings" % (
        len(led.paths), len(led.sources), len(led.logs), len(led.errors), len(led.warnings)))
    if led.calcs_reused:
        print("%d unchanged calc scripts not rerun; use --fresh to rerun them" % led.calcs_reused)
    return 1 if led.errors else 0


def cmd_status(args):
    if args.write and args.blind:
        print("--write and --blind cannot be combined")
        return 1
    led = Ledger(args.root, run_calc=not args.no_calc, fresh_calc=args.write)
    text = led.render_state(blind=args.blind)
    if args.write:
        (led.root / "STATE.md").write_text(text + "\n", encoding="utf-8")
        print("wrote STATE.md")
    else:
        print(text)
    return 0


def cmd_gaps(args):
    led = Ledger(args.root, run_calc=not args.no_calc)
    if args.limit < 1:
        print("--limit must be 1 or more")
        return 1
    if args.question and args.question not in led.questions:
        print("unknown question %r" % args.question)
        return 1
    if args.skill and not (led.root / ".claude" / "skills" / args.skill / "SKILL.md").is_file():
        print("unknown skill %r" % args.skill)
        return 1
    if args.not_by and args.not_by not in led.contributors:
        print("unknown contributor %r" % args.not_by)
        return 1
    rows = led.gaps()

    def item(iid):
        return led.claims.get(iid) or led.arguments.get(iid)
    if args.skill:
        rows = [r for r in rows if r[4] == args.skill]
    if args.question:
        rows = [r for r in rows if args.question in led.question_chain(item(r[2]).get("question"))]
    if args.not_by:
        rows = [r for r in rows
                if args.not_by not in {a.get("by") for a in led.authors(item(r[2]))}]
    for prio, level, iid, need, skill in rows[: args.limit]:
        print("P%d L%d %-44s needs: %s%s" % (prio, level, iid, need,
                                              "  [skill: %s]" % skill if skill else ""))
    print("%d of %d shown" % (min(len(rows), args.limit), len(rows)))
    return 0


def cmd_compare(args):
    """Give a new investigation a reproducible starting point, without assessor judgments."""
    led = Ledger(args.root, run_calc=False)
    if led.errors:
        print("Ledger errors. Run 'uq.py validate' before comparing hypotheses.")
        return 1
    qid = args.question
    if qid not in led.questions:
        print("unknown question %r" % qid)
        return 1
    q = led.questions[qid]
    print("%s  %s\nResolution criterion: %s" % (qid, q["title"], norm(q["resolution"])))
    print("Direct links only, including subquestions. Missing links are research gaps. "
          "Link counts do not measure support.")
    records, linked = {}, set()
    scope = [cid for cid, c in sorted(led.claims.items()) if qid in led.question_chain(c["question"])]
    hypotheses = [cid for cid in scope if led.kind_of(cid) == "hypothesis"]
    for cid in hypotheses:
        h = led.claims[cid]
        print("\n%s  %s" % (cid, item_text(h)))
        if h.get("given"):
            print("  conditional on", h["given"])
        for direction in ("for", "against", "context"):
            links = []
            for e in h["evidence"]:
                if e["direction"] != direction:
                    continue
                ref = e["item"]
                linked.add(ref)
                kind = led.kind_of(ref)
                item = led.claims.get(ref) or led.arguments[ref]
                if any(led._best(item, check)[1] for check in CHECKS_FOR[kind]):
                    label = "unresolved failure"
                elif kind == "record":
                    label = "source checked" if led._best(item, "source-verified")[0] >= 1 else "unchecked"
                elif kind == "argument":
                    label = "reviewed inference" if led.levels[ref][0] >= 3 else "unreviewed inference"
                elif kind == "computed":
                    label = "calculation, rerun separately"
                else:
                    label = "hypothesis"
                if kind == "record":
                    for ev in item["evidence"]:
                        records.setdefault(ev["source"], set()).add((cid, ref))
                links.append("%s (%s)" % (ref, label))
            print("  %s: %s" % (direction, ", ".join(links) or "none linked"))
        forecasts = [fid for fid, f in sorted(led.forecasts.items())
                     if any(b["claim"] == cid for b in f["bears_on"])]
        print("  forecasts:", ", ".join(forecasts) or "none linked")
        print("  cruxes:", " / ".join(h["cruxes"]) or "none listed")
    if not hypotheses:
        print("No candidate hypotheses. Start with pose-question.")
    print("\nSource keys behind direct records (check for reused data even across different keys)")
    for key, uses in sorted(records.items()):
        print("  %s%s: %s" % (key, " [shared]" if len(uses) > 1 else "",
                               ", ".join("%s via %s" % pair for pair in sorted(uses))))
    unlinked = [cid for cid in scope if cid not in linked and led.kind_of(cid) != "hypothesis"]
    if unlinked:
        print("Other records/calculations to inspect:", ", ".join(unlinked))
    print("Next: compare-explanations. State a rival, a discriminating observation, "
          "a null result and a stopping rule in the session log.")
    return 0


def cmd_brief(args):
    led = Ledger(args.root, run_calc=False)
    iid = args.id
    if led.errors:
        print("note: the ledger has %d validation errors, so parts of this briefing may be "
              "missing. Run 'uq.py validate'.\n" % len(led.errors))
    if iid in led.forecasts:
        f = led.forecasts[iid]
        print("FORECAST %s\n\n%s\n\nResolves by: %s\nResolution source: %s\n\n%s" % (
            iid, norm(f.get("statement")), f.get("resolves_by"), f.get("resolution_source"),
            f.get("_body") or ""))
        for b in f.get("bears_on") or []:
            if isinstance(b, dict) and isinstance(b.get("claim"), str):
                print("If it resolves yes, %s goes %s." % (b["claim"], b.get("if_yes")))
        print("\nRECORD YOUR ESTIMATE WITH")
        print("python3 tools/uq.py assess %s --session <your-session> --p <between 0 and 1>" % iid)
        print("(content stamp %s; supply --method and --family on the first estimate)" % led.stamp(iid))
        return 0
    c = led.claims.get(iid)
    if not c or c.get("kind") != "hypothesis":
        print("brief works on hypotheses and forecasts; %r is neither" % iid)
        return 1
    q = led.questions.get(c.get("question")) or {}
    print("BLIND BRIEFING. Credences from other assessors are deliberately not shown.")
    print("Do not open assessments/, STATE.md or syntheses/ and do not run 'uq.py pool' or "
          "'uq.py validate --numbers' before recording your own estimate.\n")
    print("HYPOTHESIS %s\n\n%s\n" % (iid, norm(c.get("statement"))))
    given = c.get("given")
    if given and given in led.claims:
        print("CONDITIONAL ON %s: %s\n" % (given, item_text(led.claims[given])))
    print("QUESTION %s: %s" % (c.get("question"), q.get("title")))
    print("Counts as an answer: %s\n" % norm(q.get("resolution")))
    if c.get("_body"):
        print("NOTES\n%s\n" % c["_body"])
    print("EVIDENCE LINKED BY THE AUTHOR")
    ev = [e for e in c.get("evidence") or [] if isinstance(e, dict) and isinstance(e.get("item"), str)]
    for e in ev:
        item = led.claims.get(e["item"]) or led.arguments.get(e["item"])
        if item is None:
            print("- [%s] %s (missing)" % (e.get("direction"), e["item"]))
            continue
        print("- [%s] %s (L%d): %s" % (e.get("direction"), e["item"],
                                      led.levels.get(e["item"], (0,))[0], item_text(item)))
        if e.get("note"):
            print("    note: %s" % e["note"])
    if not ev:
        print("(none linked. That is a gap in the ledger and not a sign that no evidence exists. "
              "Look under the same question with 'uq.py status --blind' and search for yourself.)")
    print()
    together = set()
    related = []
    for aid, a in led.arguments.items():
        if a.get("_bad"):
            continue
        ids = [p["claim"] for p in a["premises"]]
        if a["conclusion"] != "contradiction":
            ids.append(a["conclusion"]["claim"])
        if iid in ids:
            related.append(aid)
            together.update(ids)
    if related:
        print("ARGUMENTS INVOLVING THIS HYPOTHESIS")
        for aid in related:
            a = led.arguments[aid]
            concl = a["conclusion"]
            ctext = "contradiction" if concl == "contradiction" else \
                ("not " if concl.get("negated") else "") + concl["claim"]
            prem = ", ".join(("not " if p.get("negated") else "") + p["claim"] for p in a["premises"])
            lv = led.levels.get(aid, (0,))[0]
            print("- %s (L%d%s): %s => %s" % (
                aid, lv, ", binds credences" if lv >= 3 else ", static scan only, not yet binding"
                if lv == 2 else "", prem, ctext))
        print()
    bearing = [(fid, b) for fid, f in led.forecasts.items() for b in f.get("bears_on") or []
               if isinstance(b, dict) and b.get("claim") == iid]
    if bearing:
        print("FORECASTS THAT BEAR ON IT")
        for fid, b in bearing:
            f = led.forecasts[fid]
            print("- %s (%s, resolves by %s): %s If yes, this hypothesis goes %s." % (
                fid, f.get("status"), f.get("resolves_by"), item_text(f), b.get("if_yes")))
        print()
    linked = [x for x in led.constraints if not x.get("_bad") and iid in constraint_ids(x)]
    if linked:
        print("COHERENCE CONSTRAINTS THAT MENTION IT")
        for x in linked:
            together.update(constraint_ids(x))
            print("- " + json.dumps({k: v for k, v in x.items() if not k.startswith("_")}, default=str))
        print()
    together.discard(iid)
    if together:
        print("ASSESS THESE IN THE SAME SESSION (coherence is enforced within a session)")
        print("  " + " ".join(sorted(together)) + "\n")
    print("CRUXES NAMED BY THE AUTHOR")
    for x in c.get("cruxes") or ["(none)"]:
        print("- %s" % x)
    print("\nRECORD YOUR ESTIMATE WITH")
    print("python3 tools/uq.py assess %s --session <your-session> --p <between 0 and 1> "
          "--lo <low> --hi <high> \\\n    --rationale \"<your reasons, with the strongest case "
          "against your own number>\"" % iid)
    print("(content stamp %s; supply --method and --family on the first estimate; "
          "add --not-blind if you have seen anyone else's number for this hypothesis)" % led.stamp(iid))
    return 0


def cmd_stamp(args):
    led = Ledger(args.root, run_calc=False)
    st = led.stamp(args.id)
    if st is None:
        print("%r is not a claim, argument or forecast" % args.id)
        return 1
    print(st)
    return 0


def insert_check(path, entry):
    """Append a check to the 'checks' list in an item's front matter, leaving the rest of the
    file as it is. Returns True on success. The file is restored if the result does not parse
    to exactly the old item plus the new check."""
    old_text = path.read_text(encoding="utf-8")
    old_meta, old_body = read_item(path)
    m = re.search(r"^---[ \t]*$", old_text[4:], re.M)
    lines = old_text[4:4 + m.start()].rstrip("\n").split("\n")
    tail = old_text[4 + m.start():]
    block = yaml.safe_dump([entry], sort_keys=False, allow_unicode=True, width=10000).rstrip("\n").split("\n")
    idx = next((i for i, ln in enumerate(lines) if re.match(r"^checks[ \t]*:", ln)), None)
    if idx is None:
        lines += ["checks:"] + ["  " + b for b in block]
    else:
        rest = lines[idx].split(":", 1)[1].split("#")[0].strip()
        if rest == "[]":
            lines[idx:idx + 1] = ["checks:"] + ["  " + b for b in block]
        elif rest == "":
            end = idx + 1
            while end < len(lines) and (not lines[end].strip() or lines[end][0] in " -#"):
                end += 1
            while end > idx + 1 and not lines[end - 1].strip():
                end -= 1
            first = next((ln for ln in lines[idx + 1:end] if ln.lstrip().startswith("-")), "  -")
            pad = " " * (len(first) - len(first.lstrip()))
            lines[end:end] = [pad + b for b in block]
        else:
            return False
    path.write_text("---\n" + "\n".join(lines) + "\n" + tail, encoding="utf-8")
    try:
        meta, body = read_item(path)
        want = dict(old_meta, checks=list(old_meta.get("checks") or []) + [entry])
        ok = meta == want and body == old_body
    except Exception:  # noqa: BLE001
        ok = False
    if not ok:
        path.write_text(old_text, encoding="utf-8")
    return ok


def cmd_check(args):
    """Build a check entry stamped with the item's current content. With --write it is added
    to the item's file; without, it is printed for pasting."""
    led = Ledger(args.root, run_calc=False)
    iid = args.id
    kind = led.kind_of(iid)
    if kind is None:
        print("%r is not a claim or argument" % iid)
        return 1
    if args.type not in CHECKS_FOR[kind]:
        print("a %s takes these checks: %s" % (kind, ", ".join(sorted(CHECKS_FOR[kind]))))
        return 1
    log = led.logs.get(args.session)
    if not log:
        print("no log/%s.md: start a session first" % args.session)
        return 1
    if len(args.note.strip()) < 20:
        print("the note must say what was actually done (20+ characters)")
        return 1
    item = led.claims.get(iid) or led.arguments.get(iid)
    entry = {"type": args.type, "result": args.result, "of": led.review_stamp(iid),
             "session": args.session, "by": log.get("by"), "date": led.today.isoformat()}
    if args.fresh_context:
        entry["fresh_context"] = True
    entry["note"] = args.note.strip()
    tier = led._tier(entry, item)
    tier_text = "independence tier %d: %s" % (tier, [
        "same session as an author without a fresh context, counts for nothing",
        "fresh context inside an author's session",
        "another session",
        "another contributor and another session"][tier])
    if args.write and insert_check(led.root / led.paths[iid], entry):
        print("added a %s %s check to %s" % (args.type, args.result, led.paths[iid]))
        print(tier_text)
        return 0
    if args.write:
        print("# could not insert it safely; paste it by hand")
    text = yaml.safe_dump([entry], sort_keys=False, allow_unicode=True, width=10000)
    print("# paste under 'checks:' in %s (replace 'checks: []' if the list is empty)" % led.paths[iid])
    print(text.rstrip())
    print("# " + tier_text)
    return 1 if args.write else 0


def cmd_assess(args):
    """Record one estimate in assessments/<session>.yaml. The tool owns that file's layout."""
    led = Ledger(args.root, run_calc=False)
    iid, sid = args.id, args.session
    log = led.logs.get(sid)
    if not log:
        print("no log/%s.md: start a session first" % sid)
        return 1
    is_forecast = iid in led.forecasts
    c = led.claims.get(iid)
    if not is_forecast and not (c and c.get("kind") == "hypothesis"):
        print("assess works on hypotheses and forecasts; %r is neither" % iid)
        return 1
    lo = args.p if args.lo is None else args.lo
    hi = args.p if args.hi is None else args.hi
    if not (is_prob(args.p) and is_prob(lo) and is_prob(hi) and lo <= args.p <= hi):
        print("need 0 < lo <= p <= hi < 1. Certainty is not available: use 0.001 or 0.999 at most")
        return 1
    rationale = (args.rationale or "").strip()
    if not is_forecast and len(rationale) < 20:
        print("--rationale is required for a hypothesis (20+ characters): your reasons and the "
              "strongest case against your own number")
        return 1
    path = led.root / "assessments" / (sid + ".yaml")
    old_text = path.read_text(encoding="utf-8") if path.exists() else None
    if old_text is None:
        if not args.method or len(args.method.strip()) < 10:
            print("the first estimate of a session needs --method: say whether the estimates are "
                  "blind and who or what made them (a person, or an agent with a fresh context)")
            return 1
        data = {"session": sid, "by": log.get("by"), "date": str(log.get("date")),
                "method": args.method.strip(), "family": args.family or "unknown", "entries": []}
    else:
        try:
            data = load_yaml(old_text)
        except Exception as e:  # noqa: BLE001
            print("cannot parse %s: %s" % (led.rel(path), e))
            return 1
        if not isinstance(data, dict) or data.get("session") != sid \
                or not isinstance(data.get("entries"), list):
            print("%s is not a valid assessment file for this session" % led.rel(path))
            return 1
        if args.family and args.family != data.get("family", "unknown"):
            print("the assessor family is fixed for a session; start a new one to change it")
            return 1
        if args.method and args.method.strip() != data.get("method"):
            print("the method is fixed for a session; start a new one to change it")
            return 1
    mine = [e for e in data["entries"]
            if isinstance(e, dict) and iid in (e.get("claim"), e.get("forecast"))]
    if mine and not args.replace:
        print("%s is already assessed in this session. Pass --replace to change the estimate "
              "while the session is still yours to edit. Once it is merged, start a new session "
              "and use --supersedes %s" % (iid, sid))
        return 1
    data["entries"] = [e for e in data["entries"] if e not in mine]
    entry = {"forecast" if is_forecast else "claim": iid, "of": led.stamp(iid), "p": args.p}
    if args.lo is not None or args.hi is not None:
        entry["lo"], entry["hi"] = lo, hi
    if not is_forecast:
        entry["blind"] = not args.not_blind
    if rationale:
        entry["rationale"] = rationale
    if args.supersedes:
        entry["supersedes"] = args.supersedes
    data["entries"].append(entry)
    path.parent.mkdir(exist_ok=True)
    path.write_text("# Written by 'uq.py assess'. Do not edit by hand.\n" +
                    yaml.safe_dump(data, sort_keys=False, allow_unicode=True, width=100),
                    encoding="utf-8")
    after = Ledger(args.root, run_calc=False, strict_sessions=[sid])
    mine = [e for e in after.errors if e.startswith(led.rel(path) + ":")]
    fatal = [e for e in mine if "incoherent credences" not in e]
    if fatal:
        if old_text is None:
            path.unlink()
        else:
            path.write_text(old_text, encoding="utf-8")
        for e in fatal:
            print("error: " + e)
        print("nothing was recorded")
        return 1
    print("recorded %s in %s" % (iid, led.rel(path)))
    for e in mine:
        print("to fix before you finish: " + e.split(": ", 1)[1])
    return 0


def cmd_log(args):
    """Print the newest session logs, or only their Next sections."""
    led = Ledger(args.root, run_calc=False)
    # Random suffixes do not order sessions on a busy day. First-parent history
    # shows when each log reached this branch, including via merge commits.
    try:
        added = _git(led.root, "log", "--first-parent", "--format=", "--name-only",
                     "--diff-filter=A", "--", "log").splitlines()
    except (OSError, subprocess.CalledProcessError):
        added = []  # source archive without Git history
    order = {pathlib.PurePosixPath(path).stem: -i for i, path in enumerate(added)}
    stems = sorted(led.logs, key=lambda s: (str(as_date(led.logs[s].get("date")) or ""),
                                            order.get(s, 1), s),
                   reverse=True)[: max(args.n, 1)]
    for s in stems:
        meta = led.logs[s]
        body = meta.get("_body") or ""
        print("== %s by %s" % (s, meta.get("by")))
        if args.next:
            m = re.search(r"^## Next[ \t]*\n(.*?)(?=^## |\Z)", body, re.M | re.S)
            print(m.group(1).strip() if m else "(no Next section)")
        else:
            print(body)
        print()
    return 0


def _git(root, *argv, binary=False):
    out = subprocess.run(["git"] + list(argv), cwd=str(root), capture_output=True,
                         text=not binary, check=True)
    return out.stdout


def _materialise(root, ref, dest):
    with tarfile.open(fileobj=io.BytesIO(_git(root, "archive", "--format=tar", ref, binary=True))) as tar:
        try:
            tar.extractall(dest, filter="data")
        except TypeError:                   # Python without extraction filters
            tar.extractall(dest)


REVIEW_PATHS = ("tools", ".github", ".claude", ".agents", ".codex",
                "contributors", "constraints", "calc", "formal",
                "sources", "CLAUDE.md", "AGENTS.md", "CHARTER.md", "CONTRIBUTING.md", "CONTINUE.md",
                "FOCUS.md", "docs")


def guard_compare(base, head, changed, base_date, today):
    """Compare two loaded ledgers. Returns (problems, notes). 'changed' is a list of
    (status, path) from git, where status is A, M or D."""
    problems, notes = [], []
    new_sessions = {pathlib.PurePosixPath(p).stem for st, p in changed
                    if st == "A" and p.startswith("log/") and p.endswith(".md")}
    if len(new_sessions) > 1:
        problems.append("submit only one new session per change; review other sessions after merge")
    for st, path in changed:
        parts = pathlib.PurePosixPath(path).parts
        verb = {"A": "added", "D": "removed"}.get(st, "modified")
        if path == "STATE.md":
            problems.append("STATE.md is generated on the default branch; leave it out of the change")
        elif parts[0] in ("log", "assessments") and parts[-1] != "README.md":
            stem = pathlib.PurePosixPath(path).stem
            if st != "A":
                problems.append("%s: an existing session's file was %s; sessions write only their "
                                "own files and never rewrite them" % (path, verb))
            elif parts[0] == "assessments" and stem not in new_sessions:
                problems.append("%s: assessments for a session whose log this change does not add" % path)
        elif parts[0] in REVIEW_PATHS:
            notes.append("%s was %s: outside the ledger's data, a maintainer should read this change"
                         % (path, verb))
    for s in sorted(new_sessions):
        d = as_date((head.logs.get(s) or {}).get("date"))
        if d is None:
            continue
        if d < base_date - datetime.timedelta(days=1):
            problems.append("log/%s.md is dated before the commit this change starts from; "
                            "sessions cannot be backdated" % s)
        elif d > today + datetime.timedelta(days=1):
            problems.append("log/%s.md is dated in the future" % s)

    def added(old, new, label, iid):
        """Entries appended to a list. Reports anything that is not a pure append."""
        old = [x for x in old or []]
        new = [x for x in new or []]
        if new[:len(old)] != old:
            problems.append("%s: existing %s were changed, removed or reordered; they are "
                            "append-only" % (iid, label))
            return []
        return new[len(old):]

    stores = (("claims", True), ("arguments", True), ("forecasts", False), ("tasks", False))
    for name, checked in stores:
        old_store, new_store = getattr(base, name), getattr(head, name)
        for iid in sorted(set(old_store) - set(new_store)):
            if checked or name == "forecasts":
                problems.append("%s was removed. Preserve the history and correct or void the item" % iid)
            else:
                notes.append("%s was removed. Items are normally kept and corrected instead" % iid)
        for iid, item in sorted(new_store.items()):
            created = item.get("created") or {}
            if iid not in old_store:
                if created.get("session") not in new_sessions:
                    problems.append("%s is new but 'created' names session %r, which this change "
                                    "does not add" % (iid, created.get("session")))
                if checked:
                    for label in ("checks", "revisions"):
                        for x in item.get(label) or []:
                            if isinstance(x, dict) and x.get("session") not in new_sessions:
                                problems.append("%s: a new %s entry names session %r, which this "
                                                "change does not add" % (iid, label, x.get("session")))
                continue
            old = old_store[iid]
            if (old.get("created") or {}) != created:
                problems.append("%s: 'created' was changed; it is fixed once an item exists" % iid)
            changed_stamp = base.review_stamp(iid) != head.review_stamp(iid)
            if name == "claims" and old.get("kind") == "hypothesis" and base.stamp(iid) != head.stamp(iid):
                for child, h in old_store.items():
                    if h.get("given") == iid and new_store.get(child, {}).get("given") == iid and \
                            base.active_assessments(child):
                        problems.append("%s conditions existing assessments of %s. Create a new "
                                        "hypothesis ID for the new condition" % (iid, child))
            if not checked:
                if name == "forecasts" and changed_stamp:
                    problems.append("%s: the statement or date of a posted forecast was changed. "
                                    "Void it and post a new one" % iid)
                if name == "forecasts":
                    if any(item.get(k) != old.get(k) for k in ("resolution_source", "_body", "bears_on")):
                        problems.append("%s: posted resolution rules and links are fixed" % iid)
                    if old.get("status") != "open" and any(item.get(k) != old.get(k)
                            for k in ("status", "resolved_on", "resolution_note")):
                        problems.append("%s: a recorded forecast outcome was changed" % iid)
                continue
            new_revs = added(old.get("revisions"), item.get("revisions"), "revisions", iid)
            new_checks = added(old.get("checks"), item.get("checks"), "checks", iid)
            for label, entries in (("revisions", new_revs), ("checks", new_checks)):
                for x in entries:
                    if isinstance(x, dict) and x.get("session") not in new_sessions:
                        problems.append("%s: a new %s entry names session %r, which this change "
                                        "does not add" % (iid, label, x.get("session")))
            if changed_stamp and not new_revs:
                problems.append("%s: its checked content changed (the item, a source it cites or "
                                "the Lean code it rests on) but no entry was added to 'revisions'. "
                                "Whoever changes checked content becomes one of its authors" % iid)
    for e in head.errors:
        if "incoherent credences" in e:
            problems.append(e)
    return problems, notes


def cmd_guard(args):
    """Check a change (base..head) against the rules that keep history honest. For CI:
    run it from the base branch's copy of this tool so that a change cannot weaken its own check."""
    root = pathlib.Path(args.root)
    try:
        base_ref = _git(root, "merge-base", args.base, args.head).strip()
        diff = _git(root, "diff", "--name-status", "--no-renames", base_ref, args.head)
        base_date = datetime.date.fromisoformat(_git(root, "show", "-s", "--format=%cs", base_ref).strip())
    except Exception as e:  # noqa: BLE001
        print("guard could not compare %r with %r: %s" % (args.base, args.head, e))
        return 1
    changed = []
    for line in diff.splitlines():
        status, _, path = line.partition("\t")
        changed.append((status[:1], path))
    new_sessions = [pathlib.PurePosixPath(p).stem for st, p in changed
                    if st == "A" and p.startswith("log/") and p.endswith(".md")]
    with tempfile.TemporaryDirectory() as tmp:
        tmp = pathlib.Path(tmp)
        (tmp / "base").mkdir()
        (tmp / "head").mkdir()
        try:
            _materialise(root, base_ref, tmp / "base")
            _materialise(root, args.head, tmp / "head")
        except Exception as e:  # noqa: BLE001
            print("guard could not read the two versions from git: %s" % e)
            return 1
        base = Ledger(tmp / "base", run_calc=False)
        head = Ledger(tmp / "head", run_calc=False, strict_sessions=new_sessions)
        problems, notes = guard_compare(base, head, changed, base_date, datetime.date.today())
    for n in notes:
        print("note: " + n)
    for pr in problems:
        print("error: " + pr)
    print("guard: %d problems, %d notes, %d new sessions" % (len(problems), len(notes), len(new_sessions)))
    return 1 if problems else 0


def cmd_pool(args):
    led = Ledger(args.root, run_calc=False)
    print("Pooled credence: one voice per contributor (the median of each contributor's own "
          "estimates), then the median across contributors.")
    for cid in sorted(c for c, v in led.claims.items() if v["kind"] == "hypothesis"):
        pl = led.pool(cid)
        if pl:
            print("%-46s %7s  n=%d sessions=%d contributors=%d blind=%d  [%s .. %s] diverse_blind=%s" % (
                cid, fmt_p(pl["p"]), pl["n"], pl["sessions"], pl["contributors"], pl["blind"],
                fmt_p(pl["min"]), fmt_p(pl["max"]), pl["diverse"]))
        else:
            print("%-46s not assessed" % cid)
    return 0


def cmd_score(args):
    led = Ledger(args.root, run_calc=False)
    scores = {}
    for fid, f in led.forecasts.items():
        if f.get("status") not in ("yes", "no"):
            continue
        outcome = 1.0 if f["status"] == "yes" else 0.0
        resolved = as_date(f.get("resolved_on"))
        deadline = as_date(f.get("resolves_by"))
        predictions = {}
        for af in led.assessment_files:
            made = as_date(af.get("date"))
            if not made or not resolved or not deadline or made >= resolved or made > deadline:
                continue
            for e in af.get("entries") or []:
                if isinstance(e, dict) and e.get("forecast") == fid and e.get("p") is not None \
                        and e.get("of") == led.stamp(fid):
                    predictions.setdefault(af.get("by"), {}).setdefault(made, []).append(e["p"])
        # Score the original prediction once, even if the contributor revised it.
        for by, days in predictions.items():
            scores.setdefault(by, []).append((statistics.median(days[min(days)]) - outcome) ** 2)
    if not scores:
        print("No resolved forecasts yet. Nobody has a track record.")
        return 0
    print("Brier score per contributor, one first-day median per forecast (0 is perfect, "
          "0.25 is what always saying 50% earns)")
    for by, vals in sorted(scores.items(), key=lambda kv: statistics.mean(kv[1])):
        print("%-24s %.3f over %d forecasts" % (by, statistics.mean(vals), len(vals)))
    return 0


LOG_TEMPLATE = """---
session: {sid}
by: {by}
date: {date}
---

## Goal

What this session set out to do.

## Done

- Item ids touched and what changed.

## Found

Anything surprising, any claim that failed a check, any disagreement with earlier work.

## Not done

What was planned and left unfinished and why.

## Next

The most useful next steps for whoever picks this up.
"""


def cmd_session(args):
    root = pathlib.Path(args.root)
    led = Ledger(root, run_calc=False)
    if args.by not in led.contributors:
        print("no contributors/%s.yaml. Add that file first (it may hold role, joined, note)." % args.by)
        return 1
    today = datetime.date.today()
    logdir = root / "log"
    logdir.mkdir(exist_ok=True)
    for _ in range(20):
        sid = "%s-%s" % (today.strftime("%Y%m%d"), secrets.token_hex(3))
        path = logdir / (sid + ".md")
        try:
            with open(path, "x", encoding="utf-8") as fh:      # never overwrites a log
                fh.write(LOG_TEMPLATE.format(sid=sid, by=args.by, date=today.isoformat()))
        except FileExistsError:
            continue
        print(sid)
        print("created %s" % path.relative_to(root))
        return 0
    print("could not find an unused session id")
    return 1


TEMPLATES = {
    "question": """---
id: {id}
title: TODO one question, ending in a question mark
parent: {parent}
type: mixed            # empirical | formal | conceptual | evaluative | mixed
decidability: in-principle   # now | in-principle | no-known-method
status: posed
priority: 2
resolution: >
  TODO what observation, proof or agreement would count as an answer.
---

## Terms

Define every term that could be read two ways.

## Why it matters

## Known approaches

## Sub-questions still to pose
""",
    "record": """---
id: {id}
kind: record
question: {question}
statement: TODO what the source reports, in one sentence, with the numbers.
evidence:
  - source: TODO_source_key
    locator: TODO section, table or page
    quote: TODO exact words, if short
created: {{session: {session}, by: {by}, date: {date}}}
checks: []             # never typed by hand: use 'uq.py check --write'
---

Context a reader needs: design, sample, known criticisms, replications.
""",
    "computed": """---
id: {id}
kind: computed
question: {question}
statement: TODO the computed result, in one sentence, with the number.
calc: {{script: calc/TODO.py, key: TODO, value: 0.0, rel_tol: 0.05}}
depends_on: []         # records that supply the inputs
created: {{session: {session}, by: {by}, date: {date}}}
checks: []
---

What is computed, from which inputs and what the result does not show.
""",
    "hypothesis": """---
id: {id}
kind: hypothesis
question: {question}
statement: TODO a proposition that is either true or false.
evidence: []           # - {{item: r-some-record, direction: for, note: why it bears}}
cruxes:
  - TODO an observation or result that would move this substantially
created: {{session: {session}, by: {by}, date: {date}}}
checks: []
---

Definitions and scope. Do not write credences here. They go in assessments/.
""",
    "argument": """---
id: {id}
title: TODO
question: {question}
logic: TODO e.g. propositional, first-order, modal (frame conditions stated)
premises:
  - claim: h-TODO
conclusion: {{claim: h-TODO}}
formal: null           # {{file: formal/UQ/TODO.lean, theorem: UQ.todo}}
created: {{session: {session}, by: {by}, date: {date}}}
checks: []
---

## Informal statement

## How each premise maps to the formal text

## Known objections
""",
    "forecast": """---
id: {id}
question: {question}
statement: TODO By YYYY-MM-DD, something publicly checkable will have happened.
resolves_by: 2030-12-31
resolution_source: TODO where the answer will be looked up
bears_on: []           # - {{claim: h-some-hypothesis, if_yes: up}}
status: open
created: {{session: {session}, by: {by}, date: {date}}}
---

Exact resolution rules, including edge cases.
""",
    "task": """---
id: {id}
title: TODO
type: map              # pose | map | verify | red-team | assess | formalize | forecast | calc | synthesize | infra
targets: []
skill: null
status: open
priority: 2
created: {{session: {session}, by: {by}, date: {date}}}
---

## Definition of done
""",
}


def cmd_new(args):
    root = pathlib.Path(args.root)
    led = Ledger(root, run_calc=False)
    kind, iid = args.kind, args.id
    prefix = {"question": "q-", "argument": "arg-", "forecast": "fc-", "task": "t-",
              **CLAIM_KINDS}[kind]
    if not ID_RE.match(iid) or not iid.startswith(prefix):
        print("a %s id must be lower-case-with-hyphens and start with %r" % (kind, prefix))
        return 1
    if iid in led.paths:
        print("%s already exists at %s" % (iid, led.paths[iid]))
        return 1
    by = None
    if kind != "question":
        log = led.logs.get(args.session or "")
        if not log:
            print("pass --session with an id from 'uq.py session start'")
            return 1
        by = log.get("by")
    question = args.question or "q-TODO"
    if kind in CLAIM_KINDS:
        if question not in led.questions:
            print("pass --question with an existing question id")
            return 1
        folder = root / "claims" / led.root_question(question)[2:]
    else:
        folder = root / {"question": "questions", "argument": "arguments",
                         "forecast": "forecasts", "task": "tasks"}[kind]
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / (iid + ".md")
    path.write_text(TEMPLATES[kind].format(
        id=iid, question=question, parent=args.parent or "null", session=args.session, by=by,
        date=datetime.date.today().isoformat()), encoding="utf-8")
    print("created %s" % path.relative_to(root))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(prog="uq", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(DEFAULT_ROOT), help=argparse.SUPPRESS)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("validate", help="check everything; exit 1 on errors")
    how = p.add_mutually_exclusive_group()
    how.add_argument("--no-calc", action="store_true", help="skip running calc scripts")
    how.add_argument("--fresh", action="store_true",
                     help="rerun every calc script, also those unchanged since they last passed")
    p.add_argument("--lean", action="store_true",
                   help="also build formal/ and ask Lean which axioms each theorem uses")
    p.add_argument("--session", action="append", metavar="ID",
                   help="your session: its credences must be coherent (an error, not a warning)")
    p.add_argument("--numbers", action="store_true",
                   help="show credences in coherence messages (not before a blind assessment)")
    p.set_defaults(fn=cmd_validate)

    p = sub.add_parser("status", help="print the state of the ledger")
    p.add_argument("--write", action="store_true", help="write STATE.md")
    p.add_argument("--blind", action="store_true", help="hide every credence")
    p.add_argument("--no-calc", action="store_true")
    p.set_defaults(fn=cmd_status)

    p = sub.add_parser("gaps", help="what each item needs next")
    p.add_argument("--skill", help="only gaps a given skill closes")
    p.add_argument("--question", help="only items under this question or its sub-questions")
    p.add_argument("--not-by", help="hide items this contributor wrote or revised "
                                    "(nobody can independently check their own)")
    p.add_argument("--limit", type=int, default=40)
    p.add_argument("--no-calc", action="store_true")
    p.set_defaults(fn=cmd_gaps)

    p = sub.add_parser("compare", help="blind evidence map for a question and its subquestions")
    p.add_argument("question")
    p.set_defaults(fn=cmd_compare)

    p = sub.add_parser("brief", help="blind briefing for a hypothesis or forecast")
    p.add_argument("id")
    p.set_defaults(fn=cmd_brief)

    p = sub.add_parser("assess", help="record a credence in assessments/<session>.yaml")
    p.add_argument("id", help="a hypothesis or forecast")
    p.add_argument("--session", required=True)
    p.add_argument("--p", type=float, required=True, help="probability, strictly between 0 and 1")
    p.add_argument("--lo", type=float, help="lower end of your range")
    p.add_argument("--hi", type=float, help="upper end of your range")
    p.add_argument("--rationale", help="your reasons and the strongest case against your number")
    p.add_argument("--not-blind", action="store_true",
                   help="you have seen someone else's number for this hypothesis")
    p.add_argument("--supersedes", metavar="SESSION",
                   help="an earlier session of yours whose estimate this replaces")
    p.add_argument("--method", help="how this session's estimates are made (first estimate only)")
    p.add_argument("--family", help="base model family, human for unaided people, or unknown "
                   "(first estimate only, defaults to unknown)")
    p.add_argument("--replace", action="store_true",
                   help="replace this session's own estimate of the item (before it is merged)")
    p.set_defaults(fn=cmd_assess)

    p = sub.add_parser("stamp", help="content stamp of an item")
    p.add_argument("id")
    p.set_defaults(fn=cmd_stamp)

    p = sub.add_parser("check", help="record a check, stamped with the item's current content")
    p.add_argument("id")
    p.add_argument("--type", required=True, help="source-verified, recomputed, faithfulness or red-team")
    p.add_argument("--result", required=True, choices=sorted(RESULTS))
    p.add_argument("--session", required=True)
    p.add_argument("--note", required=True, help="what you actually did")
    p.add_argument("--fresh-context", action="store_true",
                   help="the check was done by a subagent that had not seen the item being written")
    p.add_argument("--write", action="store_true", help="add it to the item's file instead of printing it")
    p.set_defaults(fn=cmd_check)

    p = sub.add_parser("log", help="print the newest session logs")
    p.add_argument("--next", action="store_true", help="only the Next sections")
    p.add_argument("-n", type=int, default=5, help="how many logs (default 5)")
    p.set_defaults(fn=cmd_log)

    p = sub.add_parser("guard", help="(CI) check a change against the rules that keep history honest")
    p.add_argument("base", help="git ref the change starts from, e.g. origin/main")
    p.add_argument("--head", default="HEAD", help="git ref of the change (default HEAD)")
    p.set_defaults(fn=cmd_guard)

    p = sub.add_parser("pool", help="pooled credences")
    p.set_defaults(fn=cmd_pool)

    p = sub.add_parser("score", help="score resolved forecasts")
    p.set_defaults(fn=cmd_score)

    p = sub.add_parser("session", help="session bookkeeping")
    p.add_argument("action", choices=["start"])
    p.add_argument("--by", required=True, help="your handle: the name of your file in contributors/")
    p.set_defaults(fn=cmd_session)

    p = sub.add_parser("new", help="scaffold a new item")
    p.add_argument("kind", choices=sorted(TEMPLATES))
    p.add_argument("id")
    p.add_argument("--question")
    p.add_argument("--parent")
    p.add_argument("--session")
    p.set_defaults(fn=cmd_new)

    args = ap.parse_args(argv)
    if not is_ledger(args.root):
        return 1
    try:
        return args.fn(args)
    except BrokenPipeError:             # output piped into head or similar
        try:
            sys.stdout.close()
        except Exception:  # noqa: BLE001
            pass
        return 0


if __name__ == "__main__":
    sys.exit(main())
