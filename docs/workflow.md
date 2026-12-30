# Workflow

How work moves through the project and how many people with many agents can do it at once without getting in each other's way.

## The loop

```mermaid
flowchart LR
    P[Pose<br/>a question] --> D[Compare<br/>rivals and tests] --> M[Map<br/>records, hypotheses,<br/>arguments]
    M --> V[Verify<br/>sources, calculations,<br/>proofs]
    V --> C[Challenge<br/>red-team,<br/>faithfulness]
    C --> A[Assess<br/>blind credences,<br/>coherence]
    A --> F[Forecast<br/>what would differ<br/>if it were true]
    F --> S[Synthesise<br/>what the ledger<br/>supports]
    S --> P
    C -.fails.-> M
    A -.disagreement.-> C
    F -.resolves.-> A
```

Each box is a skill. No session has to walk the whole loop. Most sessions do one box for a handful of items and the ledger records what is left.

## One session

1. `start-session`: orient blind, choose work, mint a session id, branch.
2. Use [compare-explanations](../.claude/skills/compare-explanations/SKILL.md) to plan a new investigation. Follow [the protocol](inquiry.md) and do the work with the matching skill.
3. `end-session`: validate, write the log, commit.

A session should be small enough to finish. Ten records verified and logged are worth more than a hundred half-entered.

## Working in parallel

The ledger is built so that parallel sessions rarely touch the same file.

- **One item per file.** Two sessions adding claims never conflict.
- **Per-session files.** Each session writes only its own `log/<id>.md` and `assessments/<id>.yaml`. Each contributor has their own file under `contributors/`.
- **`STATE.md` is generated** on the default branch and left out of pull requests.
- **Checks are appended** to an item's `checks:` list with `uq.py check --write`. Two sessions checking the same item will conflict in git. The conflict is trivial (keep both entries) and it is rare if work is chosen with `gaps` and tasks are claimed.
- **Work is announced.** Each session pushes its branch with one line saying what it is on before it starts. `python3 tools/next_work.py --active` lists them all. See [CONTINUE.md](../CONTINUE.md).
- **Tasks are claimed** by setting `status: claimed` and pushing that change first. A claim older than 14 days is stale and anyone may take it over.

Branch per session: `s/<session-id>`. One pull request per session.

### Dividing the work

Roles are a way to split work, not fixed identities. Independence comes from who did what, which the tool tracks.

| Role | Skill | Needs |
|---|---|---|
| Investigator | `compare-explanations` | a question, a rival and a way to tell them apart or state the limit |
| Mapper | `pose-question`, `add-claim` | curiosity and a library |
| Verifier | `verify-sources`, `add-calc` (recompute) | must not have written the item |
| Formaliser | `formalize-argument` | Lean installed |
| Faithfulness reviewer | `check-faithfulness` | another session than the formaliser |
| Red team | `red-team` | another session than the authors |
| Assessor | `assess-blind` | must not have seen other estimates |
| Forecaster | `forecast` | |
| Synthesiser | `synthesize` | a question with checked material |

The natural division between contributors: one maps an area, others verify and attack it, all assess it blind. The top level needs a second contributor for a record, a calculation or an argument and three contributors for a hypothesis, so nothing reaches it inside one person's work however many sessions that person runs.

### Running several agents yourself

One person can run several sessions at once, each in its own checkout or worktree and each with its own session id. They count as different sessions (tier 2) and the same contributor. Give them different boxes of the loop. Do not have one session assess blind what a sibling session is mapping at the same moment unless the mapper has already committed.

## Working in series

For same-day handoffs, `log --next` uses the order logs entered the current branch. Without Git history it falls back to session IDs, whose suffixes are random. Use the session ID to locate a specific plan.

The handoff between sessions is the log. A new session reads the `## Next` sections of recent logs (`python3 tools/uq.py log --next`) before choosing work and writes its own before finishing. Nothing else carries over, so anything not written in the ledger or the log is lost.

## How a claim climbs

```mermaid
flowchart TB
    L0[L0 stated] -->|evidence with locator,<br/>or first assessment| L1[L1 supported]
    L1 -->|checked by a fresh context,<br/>or a second blind session,<br/>or the machine| L2[L2 checked]
    L2 -->|checked from another session,<br/>red-teamed| L3[L3 challenged]
    L3 -->|independent review and<br/>requirements for the item kind| L4[L4 converged]
    L2 -.edited.-> L1
    L3 -.edited or failed.-> L1
    L4 -.edited or failed.-> L1
```

`python3 tools/uq.py gaps` lists, for every item, exactly what it needs for the next level and which skill provides it.

## Review and merging

A pull request is merged when:

- `validate --lean` and the tests pass in CI,
- `guard` passes in CI: no merged log or assessments file is changed, checks and revisions are only appended, new work sits under a session the pull request adds, changed content carries a `revisions` entry and `STATE.md` is untouched,
- a human has read it, including every file `guard` flags with a note. The reviewer should be a different contributor from the author where the project has more than one.

Review checks process, not conclusions. A pull request is not rejected because a reviewer disagrees with a credence. The reviewer records their own.

## For the owner

- Set the focus by editing the `Focus:` lines in [FOCUS.md](../FOCUS.md). Every tool follows them. `priority` on questions and tasks only orders work of the same kind inside or outside the focus.
- Decide which models may contribute by editing [tools/models.json](../tools/models.json). Update the start commands in the README, `CONTRIBUTING.md` and the homepage with it. The dashboard reads them from the file.
- Invite contributors by adding `contributors/<handle>.yaml`, or let them add it in their first pull request.
- Protect the default branch and require CI to pass. `.github/workflows/state.yml` regenerates `STATE.md` by pushing to the default branch as the Actions bot. Either let that bot bypass the protection or delete the workflow and run `python3 tools/uq.py status --write` yourself after merging.
- Read every change to `tools/`, `.github/`, `.claude/`, `.agents/`, `.codex/`, `docs/`, the agent instructions and the charter yourself. `guard` prints a note for each. These files decide what every check means.
- Read `log/` now and then. The **Found** sections are where the project's surprises are.
