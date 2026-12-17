# Validation

This document answers the question the whole project rests on: when the subject is the origin of the universe, the nature of mind or the existence of God, what can check that an answer is right?

## The problem

In mathematics a proof assistant such as Lean decides whether a proof is correct. It does so mechanically and it does not matter whether any human can follow the proof. That is why an AI system can produce mathematics that people trust: the trust rests on the checker and not on the system.

Nothing plays that role for "does a creator exist". No program, experiment or authority can take a premise about ultimate reality and return true or false. A project that pretends otherwise will produce confident prose and nothing else.

## Can a conclusion be reached without validation?

No. What can be reached without validation is an opinion.

The useful observation is that validation is not one thing. A claim about ultimate reality is surrounded by other claims that can be checked: that an argument is valid, that a number follows from its inputs, that a study reported what is said of it, that a set of beliefs is consistent, that a forecaster has been right before, that independent reviewers reach the same result. This framework checks each of those with the strongest tool available and then states what is left over as a probability with its provenance attached. It never rounds what is left over up to a conclusion.

Recent AI research is sometimes summarised as showing that models can reach answers without validation. The cases looked at so far show validation being moved, not removed. A model trained on its own mutually consistent labels was scored against benchmarks with known answers (`r-unsupervised-elicitation-2025`). A system for research mathematics worked in natural language throughout, with a verifier built into the system and grading by human experts where a proof assistant would have been (`r-autonomous-math-2026`). Debate between models helped weaker judges on questions whose answers the experimenters knew (`r-debate-helps-judges-2024`). In each case something outside the answering model did the checking. Those records are in the ledger and are open to the same checks as everything else. The summary above is this project's reading of them and it is a hypothesis like any other.

## Six validators

| | Validator | What it establishes | What it cannot establish | Where |
|---|---|---|---|---|
| 1 | **Proof checking** | An argument is valid. Exactly these premises and this logic are needed. | That any premise is true. That the formal text means what the English says. | `formal/`, `arguments/` |
| 2 | **Recomputation** | A number follows from stated inputs by a stated method. | That the model behind the method is right. | `calc/`, computed claims |
| 3 | **Source verification** | A source says what the ledger reports it as saying. | That the source is right. | records |
| 4 | **Coherence** | A set of probabilities does not contradict itself or a proved theorem. | That a coherent set is true. Coherent error is possible. | `constraints/`, `uq.py validate` |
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
| L3 | challenged | source-verified at tier 2 or more and a red-team pass at tier 2 or more | recomputed, tier 2 or more | 3 sessions, 2 contributors, 2 blind, red-team pass at tier 2 or more | faithfulness check, tier 2 or more |
| L4 | settled | as L3, with the source check at tier 3 | recomputed at tier 3 and every input at L2 or more | 5 assessments from 3 contributors, all above 0.95 or all below 0.05, pooled beyond 0.99 or 0.01, red-team pass at tier 3 | faithfulness check at tier 3 |

So the top level always needs more than one person: two contributors for a record, a calculation or an argument and three for a hypothesis.

Read the levels by kind. "L4" for a record means the source says so and the claim survived attack. "L4" for an argument means it is valid and faithfully formalised. Neither means its content is true of the world. Only a hypothesis at L4 asserts that and the bar for it is the same for every hypothesis: common descent has to clear it in the same way a claim about angels would.

Most hypotheses about ultimate questions will never reach L4. That is the honest outcome, not a defect. For them the product of the project is the pooled credence, its spread, the located disagreement and the list of what would move it.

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

- for a record, its statement, its evidence entries and the registry entries of the sources it cites,
- for a hypothesis, its statement and the hypothesis it is conditional on,
- for a calculation, the stated value and the script,
- for an argument, its premises, its conclusion and all the Lean code its theorem rests on, imported files included, with comments and layout left out.

If that content changes, the check or assessment stops counting and the tool says so. Nothing can be approved and then altered. Whoever revises an item is added to its authors, so they cannot approve their own revision. CI refuses a change to checked content that comes without a `revisions` entry.

### Failed checks

A `fail` blocks an item at L1, whoever recorded it. The block ends when the content is corrected, which voids the fail along with every other check, or when a later check of the same type from another session passes on the same content. A pass from a session that wrote the item does not clear it. Passes recorded before the fail stop counting. A pass that clears a fail should say in its note why the fail was wrong.

## What a proof checker does for an argument about God

`formal/UQ/Ontological.lean` contains the modal ontological argument: if it is possible that a maximally great being exists and such a being would exist necessarily, then it exists. Lean accepts the proof. That settles the argument's validity for good and it settles nothing about God, because the same file contains the mirror argument: if it is possible that no such being exists, then none does. Lean accepts that too.

The formalisation still produced knowledge that reading the argument does not:

- The forward argument needs the accessibility relation between possible worlds to be **symmetric** (axiom B). The file gives a two-world countermodel showing it fails without that, even in the modal system S4.
- The mirror argument needs **reflexivity** (axiom T) and does not need symmetry. The two conditions are independent: neither implies the other. Nearly every account of necessity accepts T while B is disputed, so the mirror argument rests on the less contested of the two.
- Given both conditions and the premise about necessity, the two possibility premises are **jointly inconsistent**. This is a theorem (`UQ.possibility_premises_clash`).
- None of the three proofs uses any axiom, classical or otherwise. `uq.py validate --lean` asks Lean for the axioms behind every theorem the ledger cites and accepts only the three standard ones.

So the entire dispute is located: it is the choice between two possibility premises and no amount of work on the rest of the argument can help either side. That is what "validation" means for a deductive argument here. The same was done for the kalam argument, whose formal conclusion turns out to be only "the universe has a cause" and for the logical problem of evil, which stands or falls with a single bridge premise.

Others have done this at greater depth. Gödel's ontological proof was verified by automated theorem provers, which also confirmed that its axioms make every truth a necessary truth (`r-godel-proof-automated`).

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
| A calculation reproduces its stated value, twice, identically | `uq.py validate` |
| A cited theorem exists, builds and uses no extra axiom | `uq.py validate --lean`, run in CI |
| Your own session's credences are coherent | `uq.py validate --session`, `uq.py guard` |
| Logs and assessments of merged sessions are never rewritten | `uq.py guard`, run in CI from the default branch's copy of the tool |
| Checks and revisions are only ever appended and `created` never changes | `uq.py guard` |
| New items, checks and assessments belong to a session the change itself adds | `uq.py guard` |
| Changed content carries a `revisions` entry | `uq.py guard` |
| A check was really carried out, an assessment was really blind, a handle is one person | nothing. See below. |

## What is not validated

- **The truth of metaphysical premises.** Nothing here checks it. Credences about them are judgments.
- **Blindness.** An assessor is told not to look at other estimates and the tool hides them. Nothing enforces it. The one thing the tool does refuse is to count as blind an estimate made in the session that wrote the hypothesis.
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
