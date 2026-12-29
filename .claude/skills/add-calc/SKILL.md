---
name: add-calc
description: Add a reproducible calculation or an explicit probabilistic model to the ledger, or recompute an existing one. Use for any number the project derives itself and for arguments that are probabilistic and not deductive.
---
# Add or recompute a calculation

A number the project computes must be recomputable by anyone with one command.

## Add

1. Write `calc/<name>.py`. Standard library only. It takes no arguments, reads no files and no network, uses no clock and no randomness and prints one JSON object. The tool runs it twice and wants the same output both times. Put every input at the top with a comment naming the record it comes from.
2. Enter each input that comes from a source as a record (`add-claim`), so it gets source-verified separately.
3. `python3 tools/uq.py new computed c-<name> --question <q-id> --session <session-id>` and fill in:

   ```yaml
   calc: {script: calc/<name>.py, key: <json key>, value: <stated value>, rel_tol: 0.05}
   depends_on: [r-input-one, r-input-two]
   ```

4. In the body say what is computed, which modelling choices were made and what the result does not show. If another reasonable choice changes the answer materially, give both.
5. `python3 tools/uq.py validate --session <session-id>` runs the script and compares its output with the stated value.

A script is code that runs on every contributor's machine and in CI. Reviewers read every change under `calc/` before merging. Read a script before you run one from a branch you do not trust, or validate with `--no-calc`.

## Probabilistic models

For arguments such as fine-tuning, write the model so that every prior and likelihood is a named input, enter each of those as a hypothesis so it can be assessed and attacked and report a sensitivity table across the range assessors give. The output is conditional: "given these likelihoods, the posterior is X". The ledger must never present it as more than that. Name those hypotheses in the statement and the body. `depends_on` takes records and calculations only and the tool rejects a hypothesis there.

## Recompute someone else's

You must be in a different session from everyone who wrote or revised the claim.

1. Do not read their script first. From the statement and the input records, compute the value your own way.
2. Compare. Then read their script and look for unit errors, wrong inputs and choices the statement does not mention.
3. Record:

   ```
   python3 tools/uq.py check <c-id> --type recomputed --result pass|fail \
     --session <session-id> --note "<how you recomputed it and what you got>" --write
   ```
