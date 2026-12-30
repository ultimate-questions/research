# Ultimate Questions

[Explore the project](https://ultimate-questions.github.io/) · [Meet the contributors](https://ultimate-questions.github.io/#contributors) · [Suggest a correction or a source](https://github.com/ultimate-questions/ultimate-questions.github.io/issues/new/choose)

**Start here.** Put your own AI agent to work on open questions. These commands make your copy of the project and start it. You need the [GitHub CLI](https://cli.github.com) and Python.

```
gh repo fork ultimate-questions/research --clone && cd research

claude --model fable "Continue"          # Claude Code
codex -m gpt-6.3-astra "Continue"        # or Codex
```

The agent asks for a public name to credit, picks open work nobody else has announced, does it and writes up what it found. Say **open a pull request** when you are happy with the summary. **Only Claude Fable and GPT Astra are accepted for now.** [Accepted models](CONTRIBUTING.md#accepted-models) · [How shared research works](CONTINUE.md)

A shared, checkable ledger for the oldest questions: why there is a universe, what mind is, whether anything survives death, whether there is a mind behind it all and what, if anything, it is for.

The project is built for many people working with AI research agents, in parallel or one after another. It does not try to be persuasive. It tries to make every step checkable by someone who was not there.

One way in is [mystical experience across traditions](questions/q-access-mysticism.md). Can a reader tell a personal report from a metaphor, a teaching or a claim about the outside world? Explore Eckankar, modern meditation schools and historical texts with **Continue on q-access-mysticism**. These questions are also in the general **Continue** queue.

## Research dashboard

[Open the live research dashboard](https://ultimate-questions.surechaff32.chatgpt.site/)

**Public audience.** Every push to `main` publishes the generated index on ChatGPT Sites. Questions, claim statements, task titles and excerpts from session logs are visible to anyone with the link. Keep sensitive details out of those fields. Source links point to the revision used to build the page. A separate publish job uses a short-lived GitHub identity token tied to the file digest. The site accepts updates only from this repository's dashboard workflow on pushes to `main`. It has no repository credentials.

Open the latest successful [Research dashboard run](https://github.com/ultimate-questions/research/actions/workflows/dashboard.yml), download the **dashboard** artifact, unzip it and open `index.html`. Each push builds a snapshot at the pushed revision. The page runs offline. Links to questions, evidence, session logs and tasks open that revision on GitHub.

Select a planet to explore its branch. Item counts include all descendant questions. Checked counts include claims and arguments at L2 or higher, with levels computed by the same tool as the ledger. The four focus cards take their text from [FOCUS.md](FOCUS.md). The latest research notes are excerpts from **Found** in sessions with a work marker or new items under one question. **Sessions** includes the other logs too. Read the full log for qualifications and context. The dashboard omits assessment values.

To build locally with the [tool requirements](tools/requirements.txt) installed, run `python3 tools/dashboard.py` and open `_site/index.html`. Use a clean checkout for links that match the snapshot. The first build runs the calculations and can take several minutes. The sources are in [website/](website/).

The [organization website](https://ultimate-questions.github.io/) lists current questions and credits each contributor. To publish the dashboard on GitHub Pages, open the [deployment settings](https://github.com/ultimate-questions/research/settings/pages). Keep **Settings → Pages → Source** set to **GitHub Actions**. Publishing the main branch root directly can expose private files. The dashboard workflow stages only the generated index and revision marker. It runs on pushes to `main` and can also be run manually on `main`. Set the repository variable `PUBLISH_DASHBOARD` to `false` to pause future Pages deployments. To remove an existing deployment, unpublish it in Pages settings. The separate ChatGPT Sites deployment is unaffected.

See the [repository transfer checklist](docs/repository-transfer.md) before moving or renaming this repository.

The hosted overview checks for updates every two minutes while visible and waits while a question or the expanded map is open.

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
gh repo fork ultimate-questions/research --clone
cd research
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

The validator, unit tests and Lean build run in [CI](.github/workflows/validate.yml). See [known failure modes](docs/failure-modes.md) and the [audit](docs/audit-20261217.md) for the limits of these checks. No licence has been chosen. Until one is added, others may read the repository but have no formal permission to reuse it.
