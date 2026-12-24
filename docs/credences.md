# Credences

A credence is one assessor's probability that a hypothesis is true as worded. This document says how credences are given, stored, checked and combined.

## Why numbers

Words such as "likely" and "almost certainly" cannot be compared, combined or checked. Numbers can be:

- scored against outcomes, for forecasts that resolve,
- tested for consistency with each other and with proved theorems,
- pooled across assessors without anyone having to win an argument,
- tracked as they change.

The cost is false precision. "4 percent" for the reality of telepathy is not a measurement. It is a disciplined way of saying "very unlikely and noticeably less unlikely than a perpetual motion machine". Every credence therefore travels with its range, its rationale and its provenance.

## Giving one

Use the `assess-blind` skill. In short:

1. Read the blind briefing: `python3 tools/uq.py brief <id>`.
2. Start from a base rate for claims of this kind.
3. Adjust for the specific evidence, weighting it by validation level.
4. Write the best case against your leaning. It goes into the rationale.
5. Fix `p`, `lo` and `hi` and record them with `python3 tools/uq.py assess`.

Rules:

- `p` is strictly between 0 and 1. Certainty is not available.
- `lo` and `hi` bound what you think a careful, informed assessor could hold. A wide range is information.
- For a hypothesis with `given:`, `p` is the conditional probability, assuming the condition holds.
- The rationale names the two or three considerations that moved you and what would change your mind.

## Blindness

An assessment is `blind: true` when the assessor had not seen any other assessor's number for that hypothesis: had not opened or searched `assessments/`, `STATE.md` or a synthesis in that session, had not run `uq.py pool` or `uq.py validate --numbers` and was not told.

Blind assessments are what make pooling meaningful. Ten assessors who each saw the first assessor's number are one assessor and nine echoes. The tools help: `brief`, `status --blind` and plain `validate` show no credences and hypothesis files and logs must not contain them. Nothing enforces blindness. An assessor who peeked records the estimate with `--not-blind`. One case the tool decides for itself: an estimate made in the session that wrote the hypothesis never counts as blind.

## Storage

One file per session, `assessments/<session-id>.yaml`. It is written by `uq.py assess` and is not edited by hand:

```
python3 tools/uq.py assess h-inflation --session 20270131-ab12cd --p 0.7 --lo 0.5 --hi 0.85 \
    --family gpt --method "Blind. One fresh GPT subagent per hypothesis, briefed with uq.py brief." \
    --rationale "Explains flatness and the fluctuation spectrum. Its distinctive prediction is unobserved."
```

```yaml
session: 20270131-ab12cd
by: some-handle
date: 2027-01-31
family: gpt
method: Blind. One fresh GPT subagent per hypothesis, briefed with uq.py brief.
entries:
  - claim: h-inflation
    of: s0123abcde          # stamp of the wording you assessed
    p: 0.7
    lo: 0.5
    hi: 0.85
    blind: true
    rationale: Explains flatness and the fluctuation spectrum. Its distinctive prediction is unobserved.
  - forecast: fc-primordial-b-modes-2035
    of: s0fedcba98
    p: 0.1
```

- `family` records the underlying model family, such as `gpt` or `claude`. Use `human` only for unaided people and `unknown` for mixed or uncertain origins. Missing values also count as unknown. Versions, prompts, roles and model sizes do not define new families. Family and method are fixed by the first estimate for the session. Include the model version if known, human input and prior exposure in the method. The [diversity rule](validation.md) uses the family and contributor together.
- `method` says how the session's estimates were made: blind or not and by a person or by which kind of agent. It is required, because readers weigh the estimates by it.
- Until your session is merged you can change one of its estimates with `assess --replace`.
- Once merged, a file is history and nobody edits it, its owner included. To revise an estimate, record a new one in a new session with `--supersedes <earlier-session-id>`. The earlier one stops counting. You can supersede only your own. On the same date, the explicit link orders the sessions. Cycles are rejected.
- If a hypothesis is reworded, its stamp changes and assessments of the old wording stop counting. This is deliberate: they were about a different proposition.

## Coherence

`uq.py validate --session <your-session>` checks your session's credences against the declared logical structure. A violation is an error and CI applies the same rule to every new session, so an incoherent session cannot be merged. `uq.py assess` tells you about a violation as soon as you create one.

Sessions that are already merged cannot be edited. When a constraint or a newly reviewed argument catches one of them later, the tool warns and its owner supersedes the estimates. Plain `validate` reports such violations without the numbers, so that it is safe to run before a blind assessment. Add `--numbers` to see them.

| Constraint | Declared | Requirement |
|---|---|---|
| partition | `constraints/*.yaml` | members sum to 1 (within `tol`, default 0.02). With `given:`, the members are conditional on it. |
| implies | `implies:` on a hypothesis, or `constraints/` | P(a) ≤ P(b) |
| excludes | `excludes:` on a hypothesis, or `constraints/` | P(a) + P(b) ≤ 1 |
| chain | `constraints/*.yaml` | P(joint) ≈ P(cond) × P(given) |
| valid argument | automatic for arguments at L3 or more. At L2 a warning only | P(conclusion) ≥ 1 − Σ(1 − P(premise)) |
| inconsistent premises | the same, for `conclusion: contradiction` | Σ(1 − P(premise)) ≥ 1 |

A rule needs all its terms. The session check is binding for enforced rules. The validator also checks each contributor's latest active assessment day per claim across sessions. Same-day ties use a median because session suffixes are random. These composites can mix judgments made with different evidence and generate warnings only. Run `validate` before unblinding and `validate --numbers` only afterwards. To repair, review the linked hypotheses together, record the changed estimates in a new session and use `--supersedes` for the earlier entries. Do not rewrite them.

A partition requires the same conditioning event across members. An implication or exclusion requires the same condition on both sides. For a chain the conditional must name the given event and the other two claims must be unconditional. The tool catches duplicated partition wording. Only human review can determine whether the cases really are exhaustive, disjoint or the stated conjunction. [The seed cases](audit-20261217.md) show why this matters.

```yaml
# Illustrative IDs only. Both members must carry given: h-event.
- type: partition
  name: result-if-event
  given: h-event
  members: [h-success-if-event, h-no-success-if-event]
- type: chain
  joint: h-event-and-success
  cond: h-success-if-event
  given: h-event
```

When the tool reports a violation, you hold beliefs that cannot all be right. Work out which one you trust least and change that one. Adjusting numbers until the message disappears defeats the purpose.

Coherence is necessary and not sufficient. A perfectly coherent set of credences can be wrong throughout.

## Pooling

Every contributor has one voice. A contributor's voice is the median of their own estimates that still count and the pooled credence is the **median of those voices**. `STATE.md` shows it with the lowest and highest single estimate, the number of sessions, of distinct contributors and of blind assessments.

- The median is used because it is robust: one extreme assessor cannot drag it. Counting contributors and not sessions means that running more sessions does not buy more weight.
- Pooled values are checked for coherence too. Violations there are warnings, since a median of coherent views need not be coherent.
- Pooling is unweighted. A track record on resolved events alone cannot justify increased weight on metaphysical questions. `uq.py pool` reports whether a diverse blind pair exists. Inspect the actual sources of dependence before interpreting any spread.

### Forecast scoring

Open forecast pools also use one contributor median per person. For evaluation, `uq.py score` uses one prediction per contributor per event, the median of their first eligible day's estimates. Later updates, including supersessions, cannot replace this baseline. A prediction must be dated no later than the deadline and strictly before the recorded resolution day. An outcome must be yes or no. Report the mean squared error against the binary outcome, the event count, horizon and event mix. Compare contributors on the same events. A Brier score reflects several aspects of accuracy and alone cannot establish calibration. A reviewer must verify that outcomes were actually unavailable at the time of prediction.

## Disagreement

Disagreement is a result. When blind assessors differ widely, the next step is not to average and move on. It is to find out why: usually a different reading of the statement (fix the wording), different evidence (add it to the ledger) or a different weight on one crux (name the crux and if possible turn it into a forecast or an argument whose premises can be assessed separately).

`STATE.md` lists spreads so that the widest can be found and worked on. In a session log describe a disagreement in words and leave the numbers out, because logs are read by assessors who are still blind.
