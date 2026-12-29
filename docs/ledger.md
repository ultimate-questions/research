# The ledger

The ledger is the set of files that hold the project's knowledge. This is the reference for what goes where and which fields each file has. `python3 tools/uq.py validate` checks the format described on this page and rejects any field it does not know. The rules about history (what may never be changed afterwards) are checked by `uq.py guard` in CI. `validation.md` has the full table of what is enforced by what.

## Layout

```
questions/            one file per question                       q-*.md
claims/<root>/        records, computed claims and hypotheses     r-*.md  c-*.md  h-*.md
arguments/            arguments, linked to formal/                arg-*.md
forecasts/            dated predictions                           fc-*.md
tasks/                work that cannot be computed from gaps      t-*.md
assessments/          credences, one file per session             <session-id>.yaml
constraints/          logical relations between hypotheses        *.yaml
sources/              bibliography                                *.yaml
log/                  handoff notes, one file per session         <session-id>.md
syntheses/            current best answers per question           q-*.md
formal/               Lean project                                UQ/*.lean
calc/                 calculation scripts                         *.py
contributors/         who takes part, one file per contributor    <handle>.yaml
STATE.md              generated overview. Never edited by hand.
```

Rules that hold everywhere:

- One item per file. The `id` equals the file name without `.md`. Ids are lower-case words joined by hyphens and are unique across the whole ledger.
- Items are Markdown with a YAML front matter block between `---` lines. The front matter is data. The body is for people.
- Every item except a question has `created: {session, by, date}`. The session must have a file in `log/`, the handle must have a file in `contributors/` and the session must belong to that handle. `created` never changes.
- A claim lives in the folder of its root question: a claim under `q-cosmos-life` goes in `claims/cosmos/`.
- YAML reads a bare `yes`, `no`, `on` or `off` as true or false. Quote them when you mean the word, as in `status: "yes"`.
- Nothing has a field for its validation level. Levels are computed.
- Scaffold new items with `python3 tools/uq.py new <kind> <id> ...` so the fields are right.

## Sessions and contributors

A **contributor** is a human with whatever AI agents they run. Each has a file `contributors/<handle>.yaml`, which may hold `role`, `joined`, `github`, `setup` and `note`. One file each means two people joining at the same time do not collide.

A **session** is one continuous piece of work, with an id such as `20270131-ab12cd` minted by `uq.py session start --by <handle>`. The first eight digits are its date. It belongs to one contributor and owns one log file and at most one assessments file. New items, checks and estimates in a pull request must sit under a session that the same pull request adds. Independence between checks is measured in sessions and contributors (see `validation.md`).

## Claims

### Record

What a source reports.

```yaml
---
id: r-step-prayer
kind: record
question: q-anomalies-prayer
statement: In the STEP trial of patients having coronary bypass surgery, complications within 30 days occurred in ...
evidence:
  - source: step2006          # key in sources/
    locator: Abstract         # where in the source
    quote: "..."              # optional, exact words
created: {session: 20261217-seed, by: founder, date: 2026-12-17}
revisions: []                 # optional: who changed the checked content later
checks: []                    # written by `uq.py check --write`
---

Design, sample, criticisms, replications. See docs/evidence.md.
```

The statement is one paragraph of at most 600 characters. An evidence entry with neither a locator nor a quote leaves the record at L0. Checks: `source-verified`, `red-team`.

### Computed

A number the project derives.

```yaml
---
id: c-earth-mass-fraction
kind: computed
question: q-cosmos-life
statement: The Earth is about 4 parts in 10^29 of the ordinary matter in the observable universe.
calc: {script: calc/cosmic_fractions.py, key: earth_fraction, value: 4.0e-29, rel_tol: 0.05}
depends_on: [r-planck-baryon-density]
created: {...}
checks: []
---
```

The script is a `.py` file under `calc/` that uses only the standard library and prints one JSON object. The tool runs it twice in Python's isolated mode, requires the same output both times and compares `key` with `value` within `rel_tol` (default 0.01, at most 0.1). A mismatch is an error. A run may take at most ten minutes. Aim for well under one, since everyone waits for it. Checks: `recomputed`, `red-team`.

Each result is kept in `.uq_cache/`, which git ignores, and reused while the script's bytes and the Python version stay the same. `uq.py validate --fresh` reruns everything and CI always does. Because of this a script must not read other files.

`depends_on` lists the records and calculations that supply the inputs. A hypothesis there is an error: a level reached by agreement must not certify a number. A chain of `depends_on` that leads back to the item is an error too, and so is an item that names itself.

A calculation review covers the statement, script path and contents, output key, expected value, tolerance and list of input IDs. Changing any of these requires a revision and a new review. The stamp tracks the IDs only. Check each underlying source and rerun affected calculations whenever its data change.

### Hypothesis

A proposition that gets credences.

```yaml
---
id: h-psi-real
kind: hypothesis
question: q-anomalies-psi
statement: At least one of telepathy, clairvoyance or precognition is a real effect.
given: null                   # optional: id of the hypothesis this one is conditional on
implies: []                   # optional: hypotheses that must be at least as probable
excludes: []                  # optional: hypotheses that cannot be true together with this one
evidence:
  - item: r-ganzfeld-meta-2010     # a claim or argument id
    direction: for                 # for | against | context
    note: optional, why it bears
cruxes:
  - A positive preregistered replication across several laboratories that include sceptics.
created: {...}
checks: []
---

Scope and definitions. Never a credence.
```

The body defines every term of art the statement uses, so that the briefing an assessor reads is complete. Checks: `red-team`. Credences are in `assessments/`. The tool warns when a percentage appears in the body, a crux or an evidence note.

## Arguments

```yaml
---
id: arg-kalam
title: The kalam cosmological argument, first stage
question: q-agency-creator
logic: First-order logic.
premises:
  - claim: h-whatever-begins-has-cause
  - claim: h-universe-began-to-exist
    negated: false            # optional: true when the argument uses the denial
conclusion: {claim: h-universe-has-cause}     # or {claim: ..., negated: true}, or the word contradiction
formal: {file: formal/UQ/Kalam.lean, theorem: UQ.kalam}    # or null
created: {...}
checks: []
---

Informal statement, premise-to-hypothesis table, what the checker established, known objections.
```

Every premise and the conclusion are hypotheses in the ledger. The formal file is a `.lean` file under `formal/` that is imported from `formal/UQ.lean`. The tool confirms that the theorem exists outside comments and that neither the file nor anything it imports contains `sorry`, `admit`, an `axiom` or one of the other escape hatches listed in `failure-modes.md`. `uq.py validate --lean`, which CI runs, also builds the project and asks Lean which axioms the theorem rests on. Checks: `faithfulness`, `red-team`.

An argument's stamp covers its prose, logic, linked proposition stamps, formal reference and detected local Lean dependencies. Changing that code, in any file the theorem's file imports, voids the faithfulness checks of every argument that depends on it and each of those arguments needs a `revisions` entry.

## Forecasts

```yaml
---
id: fc-primordial-b-modes-2035
question: q-cosmos-origin
statement: By 2035-12-31 a peer-reviewed paper reports ...
resolves_by: 2035-12-31
resolution_source: Published results of ground and space microwave background experiments.
bears_on:
  - {claim: h-inflation, if_yes: up}       # up | down
status: open                  # open | "yes" | "no" | void   (quote yes and no)
resolved_on: null             # required once resolved
resolution_note: null         # required once resolved
created: {...}
---

Resolution rules and edge cases.
```

A posted forecast fixes its statement, deadline, resolution source, body and hypothesis links. The guard also protects an outcome once recorded. If one was badly posed, set it to `void` with a note and post a new one.

## Assessments, constraints

See `credences.md`.

## Checks

Never typed by hand. Record one with:

```
python3 tools/uq.py check <id> --type <type> --result pass|fail --session <session-id> \
    --note "what was actually done" [--fresh-context] --write
```

`--write` appends it to the item's file and leaves the rest of the file as it was. Without `--write` the entry is printed for pasting. Existing checks are never edited, removed or reordered.

```yaml
checks:
  - type: source-verified
    result: pass
    of: s0123abcde            # stamp of the content that was checked
    session: 20270131-ab12cd
    by: some-handle
    date: '2027-01-31'
    fresh_context: true       # optional
    note: Opened the JAMA paper and matched all three percentages in Table 2.
```

## Revisions

When you change the checked content of an existing item (a statement, an evidence entry, a `given`, a calc, the premises or theorem of an argument), append to its `revisions`:

```yaml
revisions:
  - {session: 20270131-ab12cd, by: some-handle, date: 2027-01-31, note: Corrected the sample size from 1,802 to 1,201.}
```

Earlier checks and assessments stop counting when their respective stamps change. A hypothesis review also covers its case and evidence links, while estimates refer to the proposition and conditioning ID. See [validation](validation.md). You join the item's authors, so your own later check on it counts for nothing. CI rejects a change of checked content without such an entry. The same holds when you change something the item rests on: the registry entry of a source a record cites, or Lean code an argument's theorem uses.

## Sources

```yaml
# sources/<topic>.yaml
step2006:
  cite: Benson H, et al. (2006). Study of the Therapeutic Effects of Intercessory Prayer (STEP) ...
  url: https://...
  doi: 10.1016/j.ahj.2005.05.028     # optional, as are pmid, pmcid and note
```

Keys are lower-case letters, digits and underscores, unique across all files. Put a new source in the file for its topic, or start a new file: the file name carries no meaning to the tool. Being listed is not being verified.

## Tasks

Only for work that `uq.py gaps` cannot compute: mapping a new area, designing a protocol, building tooling.

```yaml
---
id: t-pose-ground-options
title: Turn "why is there something" into a partition of options
type: pose                    # pose | map | verify | red-team | assess | formalize | forecast | calc | synthesize | infra
targets: [q-ground-options]
skill: pose-question          # a skill under .claude/skills, or null
status: open                  # open | claimed | done | dropped
priority: 1
claimed_by: null              # required when claimed
claimed_on: null              # required when claimed. Stale after 14 days.
created: {...}
---

## Definition of done
```

## Logs

`log/<session-id>.md`, front matter `session`, `by`, `date`, then **Goal**, **Done**, **Found**, **Not done**, **Next**. The date is the one in the session id. No credences: describe a disagreement in words. A merged log is never edited. See the `end-session` skill.

## Commands

```
python3 tools/uq.py validate [--lean] [--session S] [--numbers]    check everything
python3 tools/uq.py status [--blind]      overview (--write regenerates STATE.md)
python3 tools/uq.py gaps [--skill S] [--question Q] [--not-by HANDLE]
python3 tools/uq.py log [--next] [-n N]   newest session logs, or only what they left to do
python3 tools/uq.py compare Q             blind map of rival explanations, shared source keys and gaps
python3 tools/uq.py brief ID              blind briefing for a hypothesis or forecast
python3 tools/uq.py assess ID --session S --p P [--lo L --hi H] --rationale "..." [--method "..."] [--family FAMILY]
                                          [--not-blind] [--supersedes S0] [--replace]
python3 tools/uq.py check ID --type T --result pass|fail --session S --note "..." [--fresh-context] --write
python3 tools/uq.py stamp ID              content stamp
python3 tools/uq.py pool                  pooled credences (not before a blind assessment)
python3 tools/uq.py score                 Brier scores on resolved forecasts
python3 tools/uq.py session start --by HANDLE
python3 tools/uq.py new KIND ID [--question Q] [--parent Q] [--session S]
python3 tools/uq.py guard BASE-REF        the history rules CI applies to a change
```
