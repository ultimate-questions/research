---
name: formalize-argument
description: Turn a philosophical or scientific argument into a machine-checked Lean theorem whose hypotheses are ledger claims. Use for any deductive argument that bears on a root question and to find out exactly which premises an argument needs.
---
# Formalise an argument

A proof checker cannot tell you whether a premise about God or consciousness is true. It checks a particular derivation under stated assumptions. To show an assumption is necessary, test its removal and look for a countermodel. That moves the whole dispute into the premises, where it belongs.

## Rules for the formal text

- **Premises are hypotheses of the theorem**, never global `axiom`s. The checker then shows a result of the form "if these, then that" and nothing can be smuggled in. The tool rejects `axiom`, `opaque`, `unsafe`, `sorry`, `admit`, `native_decide` and `import Lean`, in the file and in every project file it imports. With `--lean` it also asks Lean which axioms the theorem rests on and accepts only `propext`, `Classical.choice` and `Quot.sound`.
- **Keep it small.** Use plain Lean 4 without Mathlib unless the argument needs real mathematics. Builds must stay fast enough for every contributor to run.
- **State the logic.** For modal arguments use the embedding in `formal/UQ/Modal.lean` and take frame conditions as explicit hypotheses, so the theorem shows which modal system it needs.
- **Look for the mirror.** For every argument, try to prove the opposite conclusion from a premise of the same kind. If it goes through, enter it as an argument too.
- **Probe each premise.** Try to prove the theorem without it, or give a countermodel showing it is needed. `formal/UQ/Ontological.lean` has an example.

## Steps

1. Write the argument informally: numbered premises, conclusion.
2. Add `formal/UQ/<Name>.lean`, import it from `formal/UQ.lean` and build:

   ```
   cd formal && lake build
   ```

3. Enter every premise as a hypothesis (`add-claim`), one per theorem hypothesis, worded so that it means what the formal text means. Put the definition of every technical term in the hypothesis body. Reuse existing hypotheses only where they fit exactly.
4. `python3 tools/uq.py new argument arg-<name> --question <q-id> --session <session-id>` and fill in `premises`, `conclusion`, `logic` and `formal: {file: formal/UQ/<Name>.lean, theorem: UQ.<theorem>}`. Use `negated: true` when the argument uses or concludes the denial of a hypothesis. Use `conclusion: contradiction` when the theorem shows the premises cannot all hold.
5. In the body, give the table that maps each ledger premise to the Lean hypothesis and say what the checker did and did not establish. Frame conditions and other assumptions of the theorem that are not ledger premises must be named there.
6. `python3 tools/uq.py validate --lean --session <session-id>`

## What you get

- The argument reaches L2 (machine-checked). L3 needs a `faithfulness` check from another session: someone must confirm that the Lean statement means what the English says. The tool cannot check that the ledger's premises are the theorem's hypotheses. Only that review does.
- Until L3 the credence bound is a warning. From L3 it is enforced: nobody may give the conclusion less than one minus the sum of their doubts about the premises.

## Changing a formal file

A change to the code of a Lean file, or of a file it imports, changes the stamp of every argument that cites it. Their checks stop counting and CI asks for a `revisions` entry on each. Recheck the argument when its English explanation or any linked proposition changes too. The static hash ignores comments and normalises whitespace.

## Not everything is deductive

Fine-tuning, the evidential problem of evil and inference to the best explanation are probabilistic. Do not force them into Lean. Model them as explicit likelihoods with the `add-calc` skill, so that each number is a hypothesis someone can attack.
