---
name: end-session
description: Close a work session. Use before the final commit of every session. Validates the ledger, writes the handoff log that the next contributor will read, releases tasks and reports honestly to the human.
---

# End a session

The log you write here is the only memory the next agent has of your session. Write it for a reader who knows the framework and nothing about what you did.

## Steps

1. **Validate.**

   ```
   python3 tools/uq.py validate --session <session-id>
   python3 tools/uq.py validate --lean --session <session-id>    # if you changed formal/ or an argument
   python3 -m unittest discover -s tools/tests                   # if you changed tools/
   ```

   Fix every error. `--session` makes incoherent credences in your own session an error, which is what CI will do. Read every warning. A warning that a check "no longer counts" means you changed something that had been checked. That is allowed. It needs a `revisions` entry on the item and a line in the log.

2. **Fill in `log/<session-id>.md`.** Five sections:
   - **Goal**: what you set out to do.
   - **Done**: item ids touched and what changed.
   - **Found**: what surprised you, which claims failed a check, where you disagree with earlier work.
   - **Not done**: what you planned and did not finish and why. Include searches that found nothing and sources you could not open. A dead end that is written down is not repeated.
   - **Next**: the most useful next steps, as concretely as you can. The next session reads this section with `uq.py log --next`.

   No credences in the log, yours or anyone's. Blind assessors read logs. Describe a disagreement in words ("my estimate for h-x is far below the pool because I weigh r-y differently") and leave the numbers in `assessments/`.

3. **Settle tasks.** Finished: `status: done`. Not finished: back to `status: open` with `claimed_by` and `claimed_on` removed and a line in the task body saying how far you got.

4. **Leave `STATE.md` alone.** It is regenerated on the default branch. If you ran `status --write` locally, discard the change with `git checkout STATE.md` before committing.

5. **Commit and run the guard.**

   ```
   git add -A
   git commit -m "session <session-id>: <what changed>"
   python3 tools/uq.py guard <default-branch>
   ```

   `git add -A` matters: new files are not picked up otherwise. The guard applies the rules CI will apply: nothing merged was rewritten, your new work sits under your new session and changed content carries a `revisions` entry. Fix what it reports and commit again. Its notes are for the reviewer and do not need fixing.

   Push the branch if there is a remote. Open a pull request only if the human asked for one.

6. **Report to the human** in their language:
   - what was added or changed,
   - what was found,
   - what is still unverified and which of your own additions nobody independent has checked,
   - what you would do next.

   Say plainly when a result is your judgment and not a finding. Report levels from `uq.py gaps` or `uq.py status --blind` and not from memory.
