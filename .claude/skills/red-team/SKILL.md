---
name: red-team
description: Attack a claim or argument the way its strongest critic would and record whether it survives. Use on items at L2 that need a challenge to move up, on any hypothesis whose assessments agree suspiciously well and on the framework's own documents.
---
# Red-team

Your job is to make the item fail. A pass from a red-team that did not try is worse than no check, because the tool will count it.

## Choose

```
python3 tools/uq.py gaps --skill red-team --not-by <handle>
```

A red-team check counts only from tier 2 up: it must come from a session that did not write or revise the item. A fresh-context subagent inside the author's session does not count. For this skill you may read `STATE.md` and `assessments/`, because you are attacking and not assessing. That ends your blindness for the whole session: after it any estimate you record must carry `--not-blind`. If you want to give blind estimates too, give them first.

## How to attack

**A record.** Does the source say it? (Redo the essentials of `verify-sources`.) Is the study what the statement implies: preregistered, blinded, adequately powered? Who has criticised it? Is there a larger or later study that disagrees? Is it cited for more than it shows?

**A computed claim.** Read the script. Are the inputs the ones the cited records give? Are units right? Does the result survive a different reasonable parametrisation? Does the statement claim more than the number shows?

**A hypothesis.** Work through this list and write down what you find for each:
1. Is the statement ambiguous in a way that lets assessors answer different questions?
2. What is the strongest evidence against it that is not linked? Search for it.
3. What is the strongest evidence for it that is not linked? Search for it.
4. Does the linked evidence bear on it as claimed, or only on a neighbouring proposition?
5. Has the same standard been applied as for the competing hypotheses? See `docs/evidence.md`.
6. Are the rationales in `assessments/` independent, or do they repeat one argument?
7. What would the most capable proponent of the opposite view say? Write that case in full.

**An argument.** Is each premise entered as a hypothesis that means what the formal text means? Does the conclusion in the ledger match the theorem, or is it stronger? Is a premise the conclusion in disguise? Is there a parallel argument for the opposite conclusion? If so, enter it.

## Record

```
python3 tools/uq.py check <id> --type red-team --result pass|fail \
  --session <session-id> --note "<what you attacked and what happened>" --write
```

- `pass`: you attacked along the lines above and the item stands as worded.
- `fail`: the item must change. Say exactly what is wrong. A fail blocks the item until its content is revised or a later independent check passes it.

Whatever the result, add what you found to the ledger: unlinked evidence as new records, the opposing case as a new argument or hypothesis, an ambiguity as a note in your log and, when it is serious, as a `fail`.

## Audit

Each time you use this skill, also pick two existing `pass` checks made by others on any items and redo them. When the evidence contradicts a prior pass, record a `fail` of the same type and cite the earlier check. If access alone prevents verification, record the gap in the log and leave the verdict open. This is the only defence the ledger has against checks that were recorded without being done.
