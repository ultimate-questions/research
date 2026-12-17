---
name: synthesize
description: Write or update the current best answer to a question from what the ledger holds, with every sentence traceable to an item and its validation level. Use when a question has enough checked material, or when the human asks what the project has concluded so far.
---
# Synthesise

A synthesis reports the ledger. It adds nothing the ledger does not hold. If you want to say something that has no item behind it, add the item first.

Reading pooled credences ends your blindness for the session. Give any blind estimates you mean to give before you start, or leave the estimating to another session.

## Steps

1. `python3 tools/uq.py status` and read every claim, argument and forecast under the question.
2. Write `syntheses/<q-id>.md`:
   - **The question** and what would count as an answer.
   - **What is established** (L3 and L4), each sentence followed by the item id.
   - **What is supported but unchecked** (L1 and L2), marked as such.
   - **Where assessors disagree**: the hypotheses with the widest spread and which crux or premise the disagreement comes down to.
   - **What the formal work shows**: which arguments are valid, which premises carry them, which bounds on credence follow.
   - **What would change the picture**: open forecasts and untried tests.
   - **What cannot be decided at present** and why.
3. Quote pooled credences with their spread and the number of independent contributors behind them. "4 percent (one assessor, not blind)" and "4 percent (seven assessors, five blind, range 1 to 12)" are different facts. Several sessions by one contributor are one voice.
4. Never round a judgment up to a finding. A pooled credence is a summary of opinions. Say "assessors put this at" and never "the probability is".
5. Have another session red-team the synthesis before the question's `status` is set to `synthesized`.

## For the human

If the human asked for conclusions in another language, write the synthesis in English in the repository and give them a faithful summary in their language in the conversation. Keep the same hedges in both.
