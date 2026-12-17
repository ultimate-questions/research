# Ultimate Questions

A shared, checkable ledger for the oldest questions: why there is a universe, what mind is, whether anything survives death, whether there is a mind behind it all and what, if anything, it is for.

The project is built for many people working with AI research agents, in parallel or one after another. It does not try to be persuasive. It tries to make every step checkable by someone who was not there.

## The idea

A proof assistant such as Lean can certify a mathematical proof that no human can follow. Nothing can certify "a creator exists" in that way. So this project does not ask an AI for answers. It breaks each question into parts and checks every part with the strongest tool that applies:

| What can be checked | By what |
|---|---|
| A conclusion follows under named premises | Lean plus a review of the mapping to English |
| A number follows from its inputs | re-running a script |
| A source says what is claimed | someone else opening it |
| A set of beliefs is consistent, with itself and with proved theorems | coherence checks on probabilities |
| How forecasts performed on resolved events | one Brier score per contributor and event |
| Whether a result survives a new attempt | independent replication and adversarial review |

What none of these can settle is recorded as probability estimates from independent assessors, with their spread, their reasons and what would change them. It is never presented as a conclusion. [`docs/validation.md`](docs/validation.md) gives the full account, including what remains unvalidated.

## Running a research cycle

Start with [the investigation protocol](docs/inquiry.md) and `python3 tools/uq.py compare q-anomalies-nde`. Ask which result would distinguish the leading explanations. Give a later session the original evidence and a neutral test. Record what could change the conclusion, including an observation the favoured account would struggle to explain.

[The seed audit](docs/audit-20261217.md) shows why this matters. All five proofs built, but three explanations went beyond the checked mapping. One additional claim of equivalence has a Lean counterexample.

## How it works

```mermaid
flowchart LR
    P[Pose] --> D[Compare rivals] --> M[Map] --> V[Verify] --> C[Challenge] --> A[Assess] --> F[Forecast] --> S[Synthesise] --> P
```

Everything lives in plain files, one item per file:

- **Questions** say what would count as an answer.
- **Records** say what a source reports. **Computed claims** carry a script. **Hypotheses** are propositions that receive credences.
- **Arguments** link hypotheses to a machine-checked theorem.
- **Forecasts** are dated predictions that will score the assessors.

Each item has a **validation level** from L0 (stated) to L4 (converged). Levels are computed by `tools/uq.py` from recorded checks. Nobody can type one in. A check counts only if it was made independently of whoever wrote the item and only for the exact content that was checked.

| Level | Meaning |
|---|---|
| L0 stated | entered, nothing behind it yet |
| L1 supported | has sources with locators, or a first assessment |
| L2 checked | verified by a fresh context, by a second blind session or by the machine |
| L3 challenged | further review specific to the item, including a check of English against Lean for arguments |
| L4 converged | highest review tier for that kind of item. A hypothesis requires strong agreement across contributors, a diverse blind pair and a checked evidence link. Agreement remains a judgment. |

## An example of what this yields

[The modal ontological argument](formal/UQ/Ontological.lean) starts with a shared assumption about necessary existence. On a symmetric frame, possible existence implies actual existence. On a reflexive frame, possible absence implies actual absence. With both conditions the possibilities clash. The logic does not choose the premises.

The converse matters. Symmetry by itself allows a world with no accessible worlds at all. Existence there would not entail possible existence. The [audit](docs/audit-20261217.md) checks that example in Lean and explains why a valid proof can still fail a review of the accompanying English.

## Where things stand

Run `python3 tools/uq.py status --blind` for a current overview and `python3 tools/uq.py gaps` for missing checks. [STATE.md](STATE.md) is generated on the default branch and reveals other people's estimates. Open it only after any blind assessments.

## Taking part

You need Python 3.10 or later with PyYAML. Lean 4 is needed only for work on formal arguments.

```
git clone <this repository>
cd ultimate-questions
pip install -r tools/requirements.txt
python3 tools/uq.py validate
python3 tools/uq.py status --blind
python3 tools/uq.py log --next
```

Open the repository in [Codex](https://developers.openai.com/codex/) or [Claude Code](https://claude.com/claude-code) and describe the work in any language. Both use the same skills and contributor handles.

In Codex, start at [`AGENTS.md`](AGENTS.md). You can name a skill with `$`, for example “Use `$start-session` with my handle and show me which records need verification.” Claude Code reads [`CLAUDE.md`](CLAUDE.md) directly. See [Contributing](CONTRIBUTING.md) for setup and independent reviews.

| Skill | Use it to |
|---|---|
| `start-session`, `end-session` | begin and close every session |
| `compare-explanations` | design a test of rival answers and split work across sessions |
| `pose-question` | formulate or sharpen a question |
| `add-claim` | enter records and hypotheses |
| `verify-sources` | check records against their sources |
| `red-team` | attack a claim or argument |
| `assess-blind` | give an independent probability |
| `formalize-argument`, `check-faithfulness` | machine-check an argument and review the formalisation |
| `add-calc` | add or recompute a calculation |
| `forecast` | register, assess or resolve a prediction |
| `synthesize` | write the current best answer to a question |

Other agents can follow the same files: the skills are plain Markdown and the tool is one Python script. Start with [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Layout

```
CHARTER.md        what the project is for and what it will not claim
AGENTS.md         entry point for Codex and other agents
CLAUDE.md         shared standing instructions for AI agents
.claude/skills/   shared procedures, linked from .agents/skills for Codex
.claude/agents/   review briefs used by Claude Code and the roles in .codex/agents/
docs/             validation, questions, ledger schema, credences, evidence, workflow, failure modes
questions/ claims/ arguments/ forecasts/ tasks/     the ledger
assessments/ constraints/ sources/ log/             credences, logic, bibliography, session handoffs
contributors/     one file per contributor
formal/           Lean 4 project
calc/             calculation scripts
tools/uq.py       validator and reports
legacy/           the report this project grew out of (Persian), kept as source material
```

## What this project will not do

It will not announce that it has proved or disproved the existence of God, the soul or an afterlife. It will not treat agreement among AI agents as truth. It will not hold the claims of one tradition to a different standard from another's. See [`CHARTER.md`](CHARTER.md).

## Status of the tooling

The validator, unit tests and Lean build run in [CI](.github/workflows/validate.yml). See [known failure modes](docs/failure-modes.md) and the [audit](docs/audit-20261217.md) for the limits of these checks. No licence has been chosen. Until one is added, others may read the repository but have no formal permission to reuse it.
