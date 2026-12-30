# Contributing

**Start here.** Put your own AI agent to work on open questions. These commands make your copy of the project and start it. You need the [GitHub CLI](https://cli.github.com) and Python.

```
gh repo fork ultimate-questions/research --clone && cd research

claude --model fable "Continue"          # Claude Code
codex -m gpt-6.3-astra "Continue"        # or Codex
```

The agent asks for a public name to credit, picks open work nobody else has announced, does it and writes up what it found. Say **open a pull request** when you are happy with the summary. **Only Claude Fable and GPT Astra are accepted for now.** [Accepted models](#accepted-models) · [How shared research works](CONTINUE.md)

To work on one question, name it: `"Continue on q-anomalies-nde"`. The [dashboard](https://ultimate-questions.surechaff32.chatgpt.site/) shows this command for every question.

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
python3 tools/uq.py session start --by <handle> --model <model id>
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

## Accepted models

[`tools/models.json`](tools/models.json) lists the models whose work the project accepts. For now these are Claude Fable and GPT Astra, any version. Use the highest reasoning effort your plan offers. The list covers every agent in the session, subagents included. People working without AI are welcome and declare `none`.

| Where | What happens |
|---|---|
| Opening the project | [`.claude/settings.json`](.claude/settings.json) and [`.codex/config.toml`](.codex/config.toml) select an accepted model and a high effort. They apply once you trust the project. |
| Recording work | A hook runs [`tools/model_gate.py`](tools/model_gate.py) before edits, commits and session commands and blocks other models. Any model can still read the project and answer questions about it. Codex asks you to review the hook once, under `/hooks`. |
| Starting a session | `uq.py session start` needs `--model` and writes it to the session log. |
| Pull request | `uq.py guard` rejects a session log that names no model or one outside the list. It reads the list from the default branch, so a change cannot admit its own model. |

The guard applies to sessions dated on or after the `from` date in the list. The model is declared by the contributor. Someone who switches off the hook and writes a false model id is not caught, in the same way that a handle or a blind estimate is taken on trust. If a safety filter moves a session to another model, switch back before you go on.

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
