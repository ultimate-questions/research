---
name: pose-question
description: Formulate a question for the ledger or sharpen an existing one. Use when the human raises a new topic, when a question is too vague to gather evidence for, or when a question needs splitting into parts that can each be answered or shown unanswerable.
---
# Pose a question

Most of the difficulty in this project is in the questions. A question enters the ledger only when it says what would count as an answer.

## Steps

1. **Look for it first.** `grep -ril "<keywords>" questions/`. If it exists, improve that file. Do not create a near-duplicate.

2. **Scaffold.** `python3 tools/uq.py new question q-<root>-<topic> --parent q-<root>`. A new root question has no parent. Say in your log why the existing roots do not cover it.

3. **Write the title as one question** a careful reader could not take two ways. If it contains "and", it is probably two questions.

4. **Define terms** in the body under `## Terms`. Every word that different traditions use differently needs a definition here: "God", "soul", "exists", "universe", "nothing", "meaning", "consciousness". If two readings both matter, pose two questions.

5. **Classify it.**
   - `type`: `empirical` (observation decides), `formal` (proof decides), `conceptual` (analysis of terms decides), `evaluative` (about what is good or what to do), `mixed`.
   - `decidability`: `now` (the test can be run with present means), `in-principle` (a test is conceivable), `no-known-method`.

6. **Write `resolution`.** What observation, proof or agreement would settle it. For `no-known-method`, say so plainly and then say what progress would look like: options enumerated, arguments formalised, premises assessed, residual disagreement located. "Nothing could count" is a finding. Record it and set `status: ill-posed` only if the terms themselves cannot be defined.

7. **Split until every leaf is workable.** A leaf is workable when an agent could do something useful about it in one session: gather records, formalise an argument, register a forecast.

8. **Enter the candidate answers** as hypotheses with the `add-claim` skill. Use `compare-explanations` to look for cases where two answers hold and cases where none do. Document why overlap is impossible and every case covered under the same condition before adding a `partition` in `constraints/`. “Other” cannot solve overlap. A constraint binds every assessor from then on, so reviewers read every change under `constraints/`.

9. **Validate.** `python3 tools/uq.py validate --session <session-id>`

## Traps

- A question that presupposes its answer ("Why did God create the universe?"). Pose it conditionally ("If a creator exists, why did it create?") and model the condition with `given:`.
- Mixing "is it true" with "would it be good if it were true".
- Treating a question as unanswerable because it is old. Check whether a new instrument or a formal method changes its decidability.
