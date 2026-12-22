# Ultimate Questions

**Start here.** Open this repository in Codex or Claude Code and say **Continue**. The agent will find a useful question or independent check and leave the next contributor a test to pursue. For other tools use **Read CONTINUE.md and proceed**. [How shared research works](CONTINUE.md).

A shared, checkable ledger for the oldest questions: why there is a universe, what mind is, whether anything survives death, whether there is a mind behind it all and what, if anything, it is for.

The project is built for many people working with AI research agents, in parallel or one after another. It does not try to be persuasive. It tries to make every step checkable by someone who was not there.

One way in is [mystical experience across traditions](questions/q-access-mysticism.md). Can a reader tell a personal report from a metaphor, a teaching or a claim about the outside world? Explore Eckankar, modern meditation schools and historical texts with **Continue on q-access-mysticism**. These questions are also in the general **Continue** queue.

## The idea

A proof assistant such as Lean can certify a mathematical proof that no human can follow. Nothing can certify "a creator exists" in that way. So this project does not ask an AI for answers. It breaks each question into parts and checks every part with the strongest tool that applies:

| What can be checked | By what |
|---|---|
| An argument is valid and needs exactly these premises | the Lean proof checker |
| A number follows from its inputs | re-running a script |
| A source says what is claimed | someone else opening it |
| A set of beliefs is consistent, with itself and with proved theorems | coherence checks on probabilities |
| An assessor's probabilities deserve trust | scoring forecasts that resolve |
| A result does not depend on who produced it | blind replication and red-team review by others |

What none of these can settle is recorded as probability estimates from independent assessors, with their spread, their reasons and what would change them. It is never presented as a conclusion. [`docs/validation.md`](docs/validation.md) gives the full account, including what remains unvalidated.

## How it works

```mermaid
flowchart LR
    P[Pose] --> M[Map] --> V[Verify] --> C[Challenge] --> A[Assess] --> F[Forecast] --> S[Synthesise] --> P
```

Everything lives in plain files, one item per file:

- **Questions** say what would count as an answer.
- **Records** say what a source reports. **Computed claims** carry a script. **Hypotheses** are propositions that receive credences.
- **Arguments** link hypotheses to a machine-checked theorem.
- **Forecasts** are dated predictions that will score the assessors.

Each item has a **validation level** from L0 (stated) to L4 (settled). Levels are computed by `tools/uq.py` from recorded checks. Nobody can type one in. A check counts only if it was made independently of whoever wrote the item and only for the exact content that was checked.

| Level | Meaning |
|---|---|
| L0 stated | entered, nothing behind it yet |
| L1 supported | has sources with locators, or a first assessment |
| L2 checked | verified by a fresh context, by a second blind session or by the machine |
| L3 challenged | checked from another session and attacked by a red team |
| L4 settled | checked by another person and survived. For hypotheses: near-unanimous among at least three people |

## An example of what this yields

The modal ontological argument for God's existence is formalised in [`formal/UQ/Ontological.lean`](formal/UQ/Ontological.lean). Lean confirms it is valid. Lean equally confirms the mirror argument, which concludes that no such being exists. The formal work shows three things that reading the argument does not:

- the argument for existence needs one assumption about possibility (axiom B, which is disputed) and fails without it, while the argument against needs a different one (axiom T, which almost nobody disputes),
- given both, the two "it is possible that" premises contradict each other, so nobody can coherently be confident in both,
- everything else in the argument is beside the point: the whole dispute is which possibility premise to accept.

The tool then carries the consequence into belief. Once a second session has confirmed that the formal text matches the prose, any contributor who assigns probabilities to those premises must respect the bound the theorem implies, or their session is rejected. Until then the tool warns. This is the kind of result the project aims for: not an answer but a proof of exactly where the question lies.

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

## A session, step by step

![One session from the first prompt to the merge. You speak at the orange steps. The AI agent follows the skills. Programs that are not AI check the work and compute levels. The next session, by someone else, picks up the gaps and checks this one.](docs/session-flow.svg)

Your part is in orange. Everything the agent records goes through `uq.py`, which stamps it and computes the levels, so nobody can type a level in. Lean is used only in the Work step, when an argument is formalised. The dashed line is the hand-off to the next session.

What to say at each step. Use your own handle, the same one with every AI tool, in any language. In Codex, also name the skill, for example `$start-session`.

Start, open-ended:
```
I am <handle>. Start a session. Show me what the ledger needs most and suggest a plan before you change anything.
```
Start on one question:
```
I am <handle>. Start a session on q-anomalies-nde. Check the sources of records that other people wrote.
```
Blind estimates:
```
I am <handle>. Start a session and give blind estimates for the hypotheses under q-death. Do not open STATE.md or assessments first.
```
Attack something:
```
I am <handle>. Start a session and red-team arg-affine-bound. Try hard to make it fail.
```
Finish:
```
End the session. Validate, write the log, commit, run the guard and open a pull request.
```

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

The validator, unit tests and Lean build run in [CI](.github/workflows/validate.yml). Before the first commit an agent that had not seen the framework being built was asked to use it cold and to break it. What it found and what is still open is in [`docs/failure-modes.md`](docs/failure-modes.md). No licence has been chosen. Until one is added, others may read the repository but have no formal permission to reuse it.
