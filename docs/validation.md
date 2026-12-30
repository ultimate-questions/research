# Validation

This document answers the question the whole project rests on: when the subject is the origin of the universe, the nature of mind or the existence of God, what can check that an answer is right?

## The problem

In mathematics a proof assistant such as Lean decides whether a proof is correct. It does so mechanically and it does not matter whether any human can follow the proof. That is why an AI system can produce mathematics that people trust: the trust rests on the checker and not on the system.

Nothing plays that role for "does a creator exist". No program, experiment or authority can take a premise about ultimate reality and return true or false. A project that pretends otherwise will produce confident prose and nothing else.

## Can a conclusion be reached without validation?

No. What can be reached without validation is an opinion.

The useful observation is that validation is not one thing. A claim about ultimate reality is surrounded by other claims that can be checked: that an argument is valid, that a number follows from its inputs, that a study reported what is said of it, that a set of beliefs is consistent, that a forecaster has been right before, that independent reviewers reach the same result. This framework checks each of those with the strongest tool available and then states what is left over as a probability with its provenance attached. It never rounds what is left over up to a conclusion.

The studies under `q-access-validation` give reasons to test the method. Consistency can reveal mistakes without knowing all the answers (`r-consistency-checks-2023`). Debate helped judges on a particular reading task with known answers (`r-debate-helps-judges-2024`). Label generation in `r-unsupervised-elicitation-2025` was evaluated on benchmarks. None measures how well repeated AI sessions answer metaphysical questions. See the [audit](audit-20261217.md) for the failed check on `r-autonomous-math-2026` and the [trial plan](../tasks/t-blind-source-trial.md) for a test against independent answers.

## Six validators

| | Validator | What it establishes | What it cannot establish | Where |
|---|---|---|---|---|
| 1 | **Proof checking** | A derivation works under these premises and logic. Necessity requires separate testing. | That any premise is true. That the formal text means what the English says. | `formal/`, `arguments/` |
| 2 | **Recomputation** | A number follows from stated inputs by a stated method. | That the model behind the method is right. | `calc/`, computed claims |
| 3 | **Source verification** | A source says what the ledger reports it as saying. | That the source is right. | records |
| 4 | **Coherence** | Whether the assessed entries obey implemented bounds for declared relationships. | That a coherent set is true. Coherent error is possible. | `constraints/`, `uq.py validate` |
| 5 | **Forecast resolution** | An assessor's probabilities have matched outcomes on questions that resolved. | That the skill carries over to questions that never resolve. | `forecasts/`, `uq.py score` |
| 6 | **Independent replication and adversarial review** | A result survives people and contexts that had no part in producing it and tried to break it. | Independence from errors all reviewers share. | checks, blind assessments |

Each is weak alone. Together they remove most of what makes reasoning about these questions unreliable: invalid arguments, misquoted evidence, arithmetic errors, inconsistent beliefs, overconfidence and the tendency of one mind to agree with itself.

What they do not remove is stated in the last column. The limits are part of the method and every synthesis must carry them.

## The ladder

Every claim and argument has a validation level from L0 to L4. Levels are **computed by `tools/uq.py`** from the checks and assessments recorded in the ledger. There is no field in which to write one, so a level cannot be claimed. It can only be earned.

| Level | Name | Record | Computed | Hypothesis | Argument |
|---|---|---|---|---|---|
| L0 | stated | entered | entered | entered | informal only |
| L1 | supported | every evidence entry has a source and a locator or quote | a script is declared | has cruxes and one assessment with a rationale | formal text declared, not yet clean |
| L2 | checked | source-verified, independence tier 1 or more | the script reproduces the stated value (machine) | assessed in 2 sessions, at least 1 blind | theorem present with no `sorry` and no `axiom`; CI builds it and asks Lean which axioms it rests on |
| L3 | challenged | source-verified at tier 2 or more and a red-team pass at tier 2 or more | recomputed, tier 2 or more | 3 sessions, a diverse blind pair and a red-team pass at tier 2 or more | faithfulness check, tier 2 or more |
| L4 | converged | as L3, with the source check at tier 3 | recomputed at tier 3 and every input at L2 or more | L3 plus the agreement and evidence requirements below | faithfulness check at tier 3 |

Read levels by kind. A record can faithfully report an erroneous paper. A calculation can faithfully reproduce an implausible model. A proof can be impeccable under false premises. A hypothesis level describes the review and concentration of judgments. **No level establishes metaphysical truth.**

A diverse blind pair consists of active blind assessments by two different contributors with different declared model families, or an unaided person and another contributor using a known family, or two unaided people. Legacy or unknown origins cannot supply this pair. Distinct families still share information. These are minimum safeguards chosen for this project, with no measured guarantee of independence or accuracy.

For L4 a hypothesis also needs at least five active assessments from at least three contributors, all at or above 0.95 with a pool at or above 0.99, or all at or below 0.05 with a pool at or below 0.01. It needs a tier 3 red-team pass and a direct evidence link on the agreed side to a record at L3 or higher or an argument at L3 or higher with that exact signed conclusion. A vote, a context link or a reproduced computation alone cannot supply this. Check the relevance of the record and the premises of any argument manually. The link is a review requirement, never a measure of evidential strength.

### Independence tiers

A check is worth more the further its maker is from whoever wrote the item.

| Tier | The check was made | 
|---|---|
| 0 | in a session that wrote or revised the item, with no fresh context. Counts for nothing. |
| 1 | by a subagent with a fresh context, inside a session that wrote the item |
| 2 | in a different session |
| 3 | by a different contributor in a different session |

A contributor is a human together with whatever agents they run. A session belongs to one contributor and the tool rejects any entry whose `by` is not the owner of its session.

Tier 1 rests on a declaration. The tool cannot see whether a subagent really started with a fresh context, which is why tier 1 reaches L2 and no further.

### Stamps

Every check and every assessment carries `of:`, a short hash of the content it was made against:

- A record covers its statement, evidence including locators and quotes, and the citation and URL for each source key.
- A hypothesis assessment covers its statement and conditioning ID. A red-team review also covers its evidence links, notes, body, cruxes and logical links. New evidence calls for reassessment even when earlier estimates of the proposition remain in the historical pool.
- A calculation covers its statement, script, output key, value, tolerance and input IDs. Review the data behind those IDs separately.
- An argument covers the logic, prose, signed references, linked proposition stamps and code from the detected Lean imports, with comments removed and whitespace normalised.
- Forecast estimates cover the statement and deadline. The guard also freezes posted decision rules and outcomes.

When the stamp changes the old check or assessment no longer counts. Add a revision to each affected item including arguments whose linked propositions changed. Reviewers still need to inspect unstamped fields, including source metadata outside the citation and URL. See [the audit](audit-20261217.md).

### Failed checks

A `fail` blocks an item at L1, whoever recorded it. The block ends when the content is corrected, which voids the fail along with every other check, or when a later check of the same type from another session passes on the same content. A pass from a session that wrote the item does not clear it. Passes recorded before the fail stop counting. A pass that clears a fail should say in its note why the fail was wrong.

## What a proof checker does for an argument about God

Under the shared boxed conditional in `formal/UQ/Ontological.lean`, symmetry suffices for the forward implication and reflexivity suffices for the reverse argument from possible absence. The two possibilities clash when both frame conditions hold under that same interpretation. The project has no automatic way to establish those conditions for metaphysical possibility.

The [audit](audit-20261217.md) gives a Lean counterexample to an additional claim in the prose and reports two other disputed mappings. A static scan can find some forbidden constructs and declaration names. Only `validate --lean` actually builds the code and asks Lean which axioms the theorems use. CI must run both the validator and the Lean job. A faithfulness pass still needs a comparison of meanings.

### From proofs to bounds on belief

A valid argument constrains probabilities. If the premises entail the conclusion, then the probability that the conclusion is false is at most the sum of the probabilities that each premise is false:

    P(conclusion) ≥ 1 − Σ (1 − P(premise))

And if the premises are jointly inconsistent, the doubts about them must sum to at least 1.

An assessor who gives 0.9 to each of two premises cannot give their proved consequence less than 0.8. This is the one place where a proof checker reaches into questions it cannot decide: it cannot say which belief is wrong but it can say that a set of beliefs cannot all be held.

A bound starts to bind when its argument reaches L3, that is, when someone in another session has confirmed that the formal text says what the prose says. Before that only the author vouches for the match and the tool gives a warning. From L3 on, `uq.py validate --session <your-session>` rejects a session whose credences break a bound and CI applies the same rule to every new session. Sessions that are already merged cannot be edited, so when a new argument or constraint catches one the tool warns and its owner supersedes the estimates in a new session.

## What is enforced and by what

| Rule | Enforced by |
|---|---|
| File format, known fields only, no duplicate keys, references resolve | `uq.py validate` |
| Levels follow from recorded checks and assessments | computed, never stored |
| A check or assessment counts only for the content it was made against | stamps, in `uq.py validate` |
| A session belongs to one contributor | `uq.py validate` |
| A calculation reproduces its stated value, twice, identically | `uq.py validate --fresh`, run in CI. Without `--fresh` an unchanged script that passed on this machine is not rerun |
| A cited theorem exists, builds and uses no extra axiom | `uq.py validate --lean`, run in CI |
| Available intra-session entries obey enforced bounds | `uq.py validate --session`, `uq.py guard` |
| Cross-session and pooled coherence | diagnostic warnings in `uq.py validate` |
| One new session at most, preserved claims, arguments, posted forecast rules and outcomes | `uq.py guard` |
| Logs and assessments of merged sessions are never rewritten | `uq.py guard`, run in CI from the default branch's copy of the tool |
| Checks and revisions are only ever appended and `created` never changes | `uq.py guard` |
| New items, checks and assessments belong to a session the change itself adds | `uq.py guard` |
| Changed content carries a `revisions` entry | `uq.py guard` |
| A new session declares a model from `tools/models.json` | `uq.py session start`, `uq.py guard`, and a hook in Claude Code and Codex |
| A check was really carried out, an assessment was really blind, a handle is one person | nothing. See below. |

## What is not validated

- **The truth of metaphysical premises.** Nothing here checks it. Credences about them are judgments.
- **Blindness.** An assessor is told not to look at other estimates and the tool hides them. Nothing enforces it. The one thing the tool does refuse is to count as blind an estimate made in the session that wrote the hypothesis.
- **The model.** The id in a log is what the contributor declared. The hook compares it with the running model, but anyone can switch the hook off.
- **Identity.** A handle is a file name. Two handles can be one person and "fresh context" is a declaration. The owner's review of who joins is the safeguard.
- **That the formal text means what it seems to.** Notation in Lean can make a statement read differently from what it says. The faithfulness check is a careful reading by another session and no more than that.
- **That a recorded check was carried out.** The note must say what was done and other reviewers re-do samples (see the `red-team` skill). A dishonest or careless agent can still record a pass.
- **Independence between AI assessors.** Agents built on the same model share training and blind spots. Three sessions are not three minds. See `failure-modes.md`.
- **That calibration carries over** from forecasts to metaphysics. It is entered as a hypothesis, `h-calibration-transfers` and is unassessed.

The framework's own claims about method live in the ledger under `q-access-validation` and are open to the same attack as any other claim. The task `t-test-the-validator` asks for planted errors to find out what the checks miss. A first round in the seed session found about twenty ways past the tool. `failure-modes.md` lists what was closed and what is still open.

## Sources

Keys refer to `sources/methods.yaml`.

- Lean 4: `demoura2021`.
- Machine-checked ontological arguments: `benzmuller2014`. The modal argument formalised here follows `plantinga1974`.
- Uncertainty of a valid argument's conclusion bounded by the summed uncertainty of its premises: `adams1998`, `edgington1995`.
- Consistency checks where no ground truth is available: `fluri2023`.
- Proper scoring of probability forecasts: `brier1950`, `gneiting2007`.
- Weighting experts by measured calibration: `cooke1991`, `colson2018`.
- Debate and adversarial review as an aid to a weaker judge: `irving2018`, `khan2024debate`.
- Unsupervised elicitation: `wen2025`. Autonomous mathematics with natural-language verification: `aletheia2026`.

These citations were gathered while building the framework. Like every source here, they count as verified only once a record that cites them has passed a `source-verified` check.
