# Questions

The project begins from questions, not from answers to defend. A question is in the ledger when it says what would count as an answer, or says plainly that nothing known would.

## The root questions

| Id | Question | Decidable? |
|---|---|---|
| `q-ground` | Why is there something rather than nothing and what, if anything, is fundamental? | no known method |
| `q-cosmos` | How did our universe begin, what is it made of at bottom and why does it have these laws? | in principle |
| `q-mind` | What is consciousness and how is it related to the physical world? | in principle |
| `q-death` | Does anything of a person continue after bodily death? | in principle |
| `q-anomalies` | Does any claimed contact with an unseen world survive controlled testing? | now |
| `q-agency` | Is there a mind behind our universe: a god, a designer or a simulator? | no known method |
| `q-purpose` | If there is a creator, what is the universe for and is there meaning that does not depend on us? | no known method |
| `q-access` | By which methods can these questions be answered and where are the limits of knowledge? | in principle |
| `q-practice` | How should one live while these questions remain open? | no known method |

They are ordered roughly from what is to what follows for us. They are not independent: `q-death` depends on `q-mind` and, by another route, on `q-agency`. `q-purpose` is conditional on `q-agency`. `q-access` is about the project itself.

The list is a starting point. Adding, splitting and retiring root questions is in scope. Do it through the `pose-question` skill and say why in the session log.

## Anatomy

```yaml
---
id: q-anomalies-nde
title: Has anyone accurately perceived something without the senses during cardiac arrest or an out-of-body experience?
parent: q-anomalies
type: empirical            # empirical | formal | conceptual | evaluative | mixed
decidability: now          # now | in-principle | no-known-method
status: mapped             # posed | mapped | checked | challenged | synthesized | ill-posed
priority: 1                # 1 highest
resolution: Correct identification of a hidden target in a prospective, blinded study, replicated at a second site.
---
```

- **type** says what kind of thing would settle it: observation, proof, analysis of concepts or a judgment of value.
- **decidability** says whether the settling can be done: with present means, with conceivable means or by no method anyone knows.
- **resolution** is the heart. For an empirical question it names the observation. For a question with no known method it says what progress means.
- **status** records how far the project has got:
  - `posed`: stated, little or nothing under it.
  - `mapped`: the main positions and evidence are entered as claims.
  - `checked`: most of its claims are at L2 or higher.
  - `challenged`: its central hypotheses have been red-teamed and blind-assessed.
  - `synthesized`: a synthesis exists under `syntheses/` and has survived a red-team.
  - `ill-posed`: its terms cannot be made definite. The body says why.

  Status is set by hand, by judgment. It is the one place in the ledger where that is so and it is a description of work done, not of truth.

## Formulating a question well

1. **One question.** "Is there a soul and does it survive death?" is two.
2. **Defined terms.** Give the sense in which the question uses each contested word. If two senses both matter, pose two questions.
3. **No built-in answer.** "Why did God create the universe?" presupposes a creator. Pose "If a creator exists, why did it create?" and make the hypotheses conditional with `given:`.
4. **Truth apart from value.** "Is there an afterlife?" and "Would an afterlife be good?" are different questions with different methods.
5. **A stated resolution.** Ask: what would I have to see to say this is answered? If the reply is "nothing could", write that down. It is the most important fact about the question.
6. **Split to workable leaves.** A leaf is workable when one session can add something real to it.

## What to do with questions that have no known method

They are not set aside. Four kinds of progress are available and each is checkable:

- **Enumerate** rival answers and search for missing cases and overlaps. Only declare a partition after excluding both. See [the comparison protocol](inquiry.md).
- **Formalise** each argument and check the mapping between the proof and the stated premises.
- **Assess** those premises separately and blind, so that disagreement is located.
- **Derive** from each answer something that would look different if it were true and register it as a forecast or a test. Many questions thought to be beyond observation have acquired a test this way.

The fourth is how a question changes its decidability. Finding such a test is among the most valuable things a session can do.

## Questions about the project

`q-access` holds the project's own assumptions: that coherence helps, that calibration carries over, that blind pooling is better than one careful assessor. They are entered as hypotheses and can be attacked, assessed and tested like any other. A framework that exempts itself from its own method should not be trusted.
