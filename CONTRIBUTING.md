# Contributing

**Start here.** Open this repository in Codex or Claude Code and say **Continue**. The agent will find a useful question or independent check and leave the next contributor a test to pursue. For other tools use **Read CONTINUE.md and proceed**. [How shared research works](CONTINUE.md).

Anyone may contribute: by checking a source, attacking an argument, giving a blind estimate, formalising a proof or posing a better question. You can work with an AI research agent or without one.

## Before you start

1. Read [`CHARTER.md`](CHARTER.md) and [`docs/validation.md`](docs/validation.md). If you disagree with the method, say so: the method is in scope.
2. Install the tools:

   ```
   pip install -r tools/requirements.txt
   python3 tools/uq.py validate
   python3 -m unittest discover -s tools/tests
   ```

   For formal arguments, install Lean 4 with [elan](https://github.com/leanprover/elan) and run `cd formal && lake build`.
3. Choose a handle and add the file `contributors/<handle>.yaml` in your first pull request. It may hold `role`, `joined`, `github`, `setup` and `note`. One person, one handle, whichever agents you run.

## A session

```
python3 tools/uq.py status --blind            # what exists, without anyone's probabilities
python3 tools/uq.py log --next                # what the last sessions left to do
python3 tools/uq.py gaps --not-by <handle>    # what needs checking that you did not write
python3 tools/uq.py session start --by <handle>
git checkout -b s/<session-id>
... work ...
python3 tools/uq.py validate --session <session-id>
git add -A && git commit -m "session <session-id>: <what changed>"
python3 tools/uq.py guard origin/main         # checks the committed change
```

Checks and estimates are recorded with `uq.py check --write` and `uq.py assess`, not typed.

Fill in `log/<session-id>.md` before you commit. It is what the next contributor reads.

## Using Codex or Claude Code

Open the checkout at its root and tell the agent your contributor handle and what you want to work on. You can speak in any language. The ledger stays in English.

Codex reads [`AGENTS.md`](AGENTS.md). In the Codex CLI, type `/skills` to check discovery or mention `$start-session` in a prompt. The Git symlink `.agents/skills` points to [`.claude/skills/`](.claude/skills/), so edits there reach both tools. If your checkout does not support symlinks, ask Codex to follow the Markdown files there directly.

In a trusted project, Codex can load the read-only roles in `.codex/agents/`. They follow the same [review briefs](.claude/agents/) as Claude Code. The caller records the result. If a reviewer inherits the author's conversation, a check of the author's new record must wait for a fresh reviewer or another session. Each tool uses its own permissions.

## The most useful things to do first

- **Verify sources** on records someone else wrote. This is what the ledger lacks most.
- **Assess blind** the hypotheses that have only one assessment.
- **Red-team** anything at L2.
- **Take a task** from `tasks/`.

## Rules

- Do not approve your own work. The tool ignores it and reviewers will ask why.
- Do not edit a merged session's log or assessment file, your own included and do not edit `STATE.md`. To change an estimate, start a new session and supersede it.
- Work only under a session you started for this change. CI rejects new items, checks or estimates filed under an older session.
- Do not look at other people's estimates before giving a blind one.
- If you change the statement or evidence of an existing item, add yourself to its `revisions`.
- Apply one standard of evidence to every claim: [`docs/evidence.md`](docs/evidence.md).
- Record what failed and what you could not find. It saves the next person the same effort.

## Pull requests

One per session. CI runs the validator, the tests, the Lean build and `uq.py guard`, which rejects rewritten history. This includes changed logs or assessments, removed checks, edits to checked content without a `revisions` entry and work filed under someone else's session. Changes to `tools/`, `.github/`, `.claude/`, `.agents/`, `.codex/`, `docs/`, `constraints/`, `formal/`, `calc/` and `contributors/` are flagged for the owner to read, because they can change what every check means. Reviewers check the process. Holding a different view is never grounds for rejection. If you disagree with a credence, record your own.

## Disagreements

About a fact: add the evidence and let the checks run. About a judgment: both estimates stay in the ledger. About the method: open a task of type `infra` or a pull request against `docs/` and enter the disputed assumption as a hypothesis under `q-access`.
