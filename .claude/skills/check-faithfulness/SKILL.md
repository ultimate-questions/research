---
name: check-faithfulness
description: Check that a formalised argument says in Lean what its ledger entry says in English. Use on arguments at L2 written by another session. This is the weak joint of every formal argument about the world.
---
# Check faithfulness

The proof checker guarantees that the theorem follows from its hypotheses. It guarantees nothing about whether those hypotheses mean what the English premises mean and the tool does not check that the premises listed in the ledger are the ones the theorem takes. That gap is yours to check.

## Choose

```
python3 tools/uq.py gaps --skill check-faithfulness --not-by <handle>
```

You must be in a different session from everyone who wrote or revised the argument.

## Steps

1. **Read the Lean theorem first, without the English.** Write down in plain words what each hypothesis and the conclusion say. To see the statement as Lean elaborated it, put `#check @UQ.<theorem>` in a scratch file inside `formal/`, run `lake env lean <file>` and delete the file.
2. **Now read the argument file and the premise hypotheses.** Compare your reading with theirs, premise by premise.
3. **Look for these mismatches:**
   - A quantifier that is wider or narrower than the English ("every thing" against "every thing in the universe").
   - A definition that builds the conclusion into a term.
   - A modal operator read as metaphysical in English and as something weaker or stronger in the embedding.
   - A premise in the ledger that the theorem does not use, or a theorem hypothesis with no ledger premise. Frame conditions count: an assumption such as symmetry of the accessibility relation is a premise and the ledger must say who carries it.
   - A conclusion in the ledger that is stronger than the theorem's goal ("a cause" against "a personal creator").
   - Vacuity: can the hypotheses be satisfied at all? Try to build a small model. If they are inconsistent the theorem proves nothing.
   - Any extra implication or equivalence in the explanation. Try empty domains where allowed, empty relations and singletons. A valid implication does not establish its converse. Check each use of “only”, “must” and “equivalent”.

4. **Build it yourself.** `python3 tools/uq.py validate --lean` with Lean on your path. It builds the project and asks Lean which axioms each cited theorem rests on.
5. **Record.**

   ```
   python3 tools/uq.py check <arg-id> --type faithfulness --result pass|fail \
     --session <session-id> --note "<what you compared and what you found>" --write
   ```

A `fail` here is valuable. Say which premise drifts and propose the wording that would match the formal text.
