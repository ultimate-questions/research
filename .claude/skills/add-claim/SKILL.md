---
name: add-claim
description: Add records (what a source reports) and hypotheses (propositions that get credences) to the ledger and link evidence to hypotheses. Use when mapping a question, migrating material from the legacy report or entering the result of a literature search.
---
# Add a claim

Three kinds of claim exist and they are validated differently. Choosing the right kind is most of the work.

| Kind | It says | Validated by |
|---|---|---|
| `record` (`r-`) | "Source S reports X." | someone else opening S |
| `computed` (`c-`) | "This calculation gives X." Use the `add-calc` skill. | re-running the script |
| `hypothesis` (`h-`) | "X is the case." | blind assessments, red-team review, coherence |

"The STEP trial found complications in 59 percent of the patients who knew they were prayed for" is a record. "Intercessory prayer has no medical effect" is a hypothesis. Never merge the two.

## Records

1. `python3 tools/uq.py new record r-<study>-<topic> --question <q-id> --session <session-id>`
2. **Open the source.** Do not cite from memory or from a summary of a summary. If you cannot open it, leave out `locator` and `quote`, say so in the body and let the record sit at L0.
3. **Statement**: one sentence, what the source reports, with its numbers as the source gives them. No interpretation and no causal language the source does not use. If you opened only the abstract, state only what the abstract says.
4. **Evidence**: `source` is a key in `sources/`. Add a new source to `sources/<topic>.yaml` as `key: {cite: ..., url: ...}`, with `doi`, `pmid` or `pmcid` when they exist and a `note` when the link is behind a paywall or a bot check (keys are lower-case letters, digits and underscores). `locator` says where in the source every part of the statement is found (section, table, page) and which version you opened. `quote` holds the exact words when they are short. A quote must be copied, never reconstructed.
5. **Body**: what a reader needs to weigh it: design, sample size, preregistration, blinding, who ran it, known criticisms, replications and failures to replicate. Follow `docs/evidence.md` and apply the same standard whichever side the result favours. Facts in the body need a source as much as the statement does. Mark anything you did not open as unchecked.

## Hypotheses

1. `python3 tools/uq.py new hypothesis h-<topic> --question <q-id> --session <session-id>`
2. **Statement**: a proposition that is either true or false as worded. Name the scope ("in this life", "by a natural process", "in the Milky Way now"). Define in the body any term an assessor could read two ways.
3. **Cruxes**: what observation or result would move a reasonable person substantially. A hypothesis with no conceivable crux should say so explicitly. That is information.
4. **Evidence**: link records, computed claims and arguments with `direction: for | against | context` and a note on why it bears. Link what cuts against the hypothesis as diligently as what supports it.
5. **Logical links**: `given:` for a conditional hypothesis, `implies:` and `excludes:` for relations to other hypotheses. These become coherence checks.
6. **No credences in the file**, the body included. They go in `assessments/` through the `assess-blind` skill, so that later assessors can stay blind.

## Changing an existing claim

If you change a statement, evidence entry, `given` or calc of an existing item, add an entry to its `revisions:` list (`session`, `by`, `date`, `note`). Checks and assessments made against the old wording stop counting automatically and CI rejects a changed item with no new revision. For a hypothesis that already has assessments, prefer adding a new hypothesis over rewording the old one.

## Finish

`python3 tools/uq.py validate --session <session-id>`, then note the new ids in your session log. Your records now need a `source-verified` check. You cannot give it yourself: dispatch the `fact-checker` subagent (see `verify-sources`) or leave them for another session.
