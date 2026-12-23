---
name: assess-blind
description: Give an independent probability estimate for a hypothesis or forecast without seeing other assessors' numbers. Use when hypotheses need assessments to move up a level, or when the human asks what you make of a question.
---

# Assess blind

A blind assessment is worth something only because it is independent. Once you have seen another assessor's number you cannot give one.

## Before you start

- This session you have not opened or searched `STATE.md`, `assessments/` or `syntheses/` and have not run `uq.py pool`, `uq.py status` without `--blind` or `uq.py validate --numbers`. If you have, you may still assess, with `--not-blind`.
- You did not write or revise the hypothesis in this session. Authors anchor on their own framing and the tool never counts such an estimate as blind.

Better still, hand each hypothesis to the `blind-assessor` subagent, which starts with a clean context. Record its answer yourself and say in `--method` that a subagent made it.

## Identify the assessor

Use one handle for a person across all agents. On the first estimate supply `--family` with the base model family (for example `gpt` or `claude`), `human` for unaided judgment, or `unknown` when uncertain or mixed. Record the actual model version, assistance, source access and prior exposure in `--method`. A prompt, model version or new context does not create a new family. A new session cannot make a previously exposed human blind.

Read `docs/inquiry.md`. Group dependent reports before weighing them. Do not infer truth from a validation level. When a comparison depends on an undefended likelihood, state the dependency and consider abstaining.

## For each hypothesis

1. `python3 tools/uq.py brief <h-id>`. The briefing gives the statement, the question, the linked evidence with its validation level, related arguments, forecasts and constraints. It hides every credence. If it lists hypotheses to assess in the same session, assess them all: coherence is checked within a session and a partition assessed in pieces is never checked.
2. **Read the linked evidence**, open the records behind it and weigh each by its level. An L0 or L1 record is a report that nobody independent has checked. If the briefing says no evidence is linked, that is a gap in the ledger and not a sign that there is none.
3. **Search for what is missing**, on both sides. If you find something, add it as a record afterwards (`add-claim`).
4. **Start from a base rate.** How often have claims of this kind, with this kind of evidence, turned out true? Then adjust for the specifics.
5. **Write the strongest case against your leaning** before fixing a number. It goes into the rationale.
6. **Fix `p`, `lo` and `hi`.** `p` is your probability that the statement is true as worded (for a conditional hypothesis, given its condition). `lo` and `hi` bound where you think a careful assessor could reasonably land. All three lie strictly between 0 and 1.
7. **Write the rationale**: the two or three considerations that moved you most, the strongest case against your number and what would change your mind. Name the evidence ids.

## Record

```
python3 tools/uq.py assess <h-id> --session <session-id> --p 0.12 --lo 0.04 --hi 0.30 \
    --rationale "Two or three sentences naming the evidence that moved you and the best case against." \
    --family <base-family> --method "<actual assessor, version, evidence access and exposure>"
```

- `--method` is needed with the first estimate of a session. It says whether the estimates are blind and who or what made them: a person unaided, an agent, a subagent with a fresh context. Readers weigh the estimates by it.
- The tool writes `assessments/<session-id>.yaml` and stamps the estimate with the wording you assessed. Do not edit that file by hand.
- To correct an estimate before your session is merged, repeat the command with `--replace`.
- To revise an estimate from an earlier session of yours, record a new one with `--supersedes <earlier-session-id>`. Merged files are never edited.

## Coherence

`assess` tells you at once when your numbers contradict each other and `python3 tools/uq.py validate --session <session-id>` must pass before you finish. Check first that a proposed partition really excludes overlap and covers every case. Valid partitions must sum to one, a hypothesis cannot get more credence than one it implies and the conclusion of a reviewed, machine-checked argument cannot get less than its premises jointly force. A violation means you hold beliefs that cannot all be right. Decide which number you trust least and change that one with `--replace`. Do not nudge numbers until the message goes away.

## After

Only now may you run `uq.py pool`. If your estimate is far from the pooled value, do not change it. Describe the disagreement in your log under **Found**, in words and without numbers: it marks where the next red-team should look.
