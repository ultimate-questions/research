---
id: c-ft-model-sensitivity
kind: computed
question: q-cosmos-laws
statement: 'In a four-answer Bayes model that starts from equal weight on the answers as a convention, shrinking the life-permitting share of the constants from 0.38 to 10⁻⁶⁰ moves the posterior for design by 0.53 to 0.99 when neither a multiverse nor necessity is taken to make such constants certain and by at most 0.14 when either one is, over the three designer likelihoods on the grid that do not depend on the share; when a multiverse is taken to make them certain, design ends above one half in none of the 40 such combinations.'
calc: {script: calc/fine_tuning_model.py, key: window_swing_fixed_rival_max, value: 0.138275, rel_tol: 1.0e-05}
depends_on: [r-adams-stellar-window, c-stellar-inner-window, c-stellar-window, c-stellar-linear-window, r-barnes-tuned-likelihood, r-barnes-multiverse-likelihood, r-landsman-this-universe, r-landsman-design-bound]
created: {session: 20261222-6550d1, by: founder, date: 2026-12-22}
revisions:
  - {session: 20261222-6550d1, by: founder, date: 2026-12-22, note: 'Renamed from c-ft-readings-outweigh-window and restated after the first check failed. The old statement compared swings taken from one unstated reference cell. The script now reports each swing as a range over every cell, the statement names its conditions, the pinned key changed and the three stellar claims whose values the script copies were added to depends_on.'}
checks:
  - type: recomputed
    result: fail
    of: sd48278857
    session: 20261222-6550d1
    by: founder
    date: '2026-12-22'
    fresh_context: true
    note: 'Subagent with a fresh context reproduced every number with its own exact-fraction code: 80 cells, counts 78/0/10/13/13/44/5, both ceilings 0.5, swings 0.138275, 0.0005, 0.5, 0.490099 and 0.166667. The statement fails as worded because the comparison depends on choices it does not state: the reference cell d = 1, m = 1, q = f, the reading swings taken at f = 2.37806e-14 and the aim swing from 1 to 0.01. At f = 0.382265 two reading swings fall below the window swing. From the cell m = q = f the window swing is 0.534 to 0.991, and below one in a thousand it reaches 0.231. The body sentence that a smaller window removes nothing more fails wherever m, q or d equals f.'
  - type: recomputed
    result: pass
    of: sfd63340f2
    session: 20261222-6550d1
    by: founder
    date: '2026-12-22'
    fresh_context: true
    note: 'Second subagent with a fresh context recomputed with its own exact-fraction code before reading the script and found the statement true as worded. Window swings for design: 0.534189 to 0.991355 with m = q = f, 0.000795 to 0.138275 with m or q equal to 1, 0.138275 to 0.178063 downward with d = f. Design above one half in 0 of the 40 cells with m = 1. Counts 78/0/10/13/13/44/5 of 80. Reading swings 0 to 0.990099 for m and for q and 0.157385 to 0.75 for d. The three inputs match the c-stellar claims. Body problems: the prior-needed figures 0.4 and 0.97 hold only as f goes to zero; ''helps design without limit'' needs d not equal to f and is bounded by 1; ''no input dominates in every cell'' is not computed by the script; the Landsman check is an identity and applies only to the 40 cells with d at one half or more.'
---

Run `python3 calc/fine_tuning_model.py`. Nothing below is an estimate. Each number is what Bayes' theorem returns for the inputs named beside it.

![When the size of the window matters](../../docs/examples/fine-tuning-model.svg)

**The model.** The evidence E is that the constants permit life. The four answers to the question are a multiverse with selection, design, necessity and brute fact. The posterior of each is its prior times its likelihood P(E | answer), divided by the sum over the four. The likelihoods are the hypotheses [h-permit-given-multiverse](h-permit-given-multiverse.md) (m), [h-permit-given-design](h-permit-given-design.md) (d), [h-permit-given-necessity](h-permit-given-necessity.md) (q) and [h-permit-given-brute](h-permit-given-brute.md) (f). The priors are one quarter each, as a convention.

**The grid.** 80 cells, every combination of:

| Input | Values | Where they come from |
|---|---|---|
| f, brute fact | 0.38, 0.20, 10⁻³, 2.4 × 10⁻¹⁴, 10⁻⁶⁰ | Three are the ledger's areas for one stellar window ([inner range](c-stellar-inner-window.md), [full range](c-stellar-window.md), [linear axes](c-stellar-linear-window.md)), copied into the script. Two are fill-ins and not measurements. |
| d, design | 1, 0.5, 0.01, f | 0.5 is the value [Landsman reports](r-landsman-design-bound.md) one proponent as using. 0.01 is a fill-in. f stands for knowing nothing of a designer's aims. |
| m, multiverse | 1, f | [Some universe](r-barnes-multiverse-likelihood.md) against [this universe](r-landsman-this-universe.md). |
| q, necessity | 1, f | The theory fixes the values we see, against [it is open which values a theory fixes](r-barnes-tuned-likelihood.md). |

**When the size of the window matters.** The script shrinks f from 0.38 to 10⁻⁶⁰ in every cell and reports how far the posterior for design moves.

| Readings of the rivals | Designer's likelihood | Design moves by | Of that, below f = 10⁻³ |
|---|---|---:|---:|
| Neither a multiverse nor necessity makes E certain (m = q = f) | 1, 0.5 or 0.01 | 0.53 to 0.99, upward | 0.003 to 0.23 |
| At least one of them does (m = 1 or q = 1) | 1, 0.5 or 0.01 | 0.001 to 0.14, upward | at most 0.001 |
| At least one of them does | unknown aims (d = f) | 0.14 to 0.18, downward | at most 0.001 |
| All three share brute fact's likelihood (d = m = q = f) | unknown aims | 0 | 0 |

The window works by removing every answer whose likelihood shrinks with it. If each rival of design shrinks with it and the designer's likelihood does not, the window is the whole argument and a smaller one carries design all the way to certainty. If one rival does not, that rival survives a window of any size, and what is left is a contest between d and that rival's likelihood in which f no longer appears. This is arithmetic. Which row applies is a matter of the three readings and not of physics.

**How far one reading can move it.** Changing the multiverse reading alone moves design by anything from 0 to 0.99, depending on the other inputs. So does changing the reading of necessity. Changing the designer's likelihood from 1 to f moves it by 0.16 to 0.75. The effect of each rival's reading depends on the others and can vanish.

**Which conclusions survive.**

| Conclusion | Cells of 80 | Holds when |
|---|---:|---|
| Brute fact does not gain | 78 | Always, unless a designer is taken to want life less than chance gives it (d = 0.01 against f of 0.38 or 0.20, with m = q = f). |
| Brute fact ends above one half | 0 | Never on this grid. |
| Design ends above one half | 10 | Only with the this-universe reading, necessity open and d well above f. |
| Multiverse ends above one half | 13 | Only with the some-universe reading, necessity open and d at 0.5 or below. |
| Necessity ends above one half | 13 | Only if the theory is taken to fix these values, with the this-universe reading and d at 0.5 or below. |
| No answer ends above one half | 44 | Everywhere else. |
| The evidence changes nothing | 5 | d = m = q = f: all three objections at once. |

**Two ceilings.** With the some-universe reading (m = 1) design never ends above one half in any cell, however small f is. With d = 1 the multiverse never does. In general the evidence multiplies the odds of design against the multiverse by d/m, which cannot exceed 1/m. Fine-tuning alone cannot lift design over a multiverse whose likelihood is near one. Only the priors or other evidence can. The mirror holds with the letters exchanged.

**A check on one objection.** [Landsman's inequality](r-landsman-design-bound.md) holds in each of the 40 cells where d is one half or more, as it must, being an identity: the prior probability of life over all four answers is never below half the prior of design (smallest ratio 0.5, so at least 0.125 here). It bites only if life is improbable over all answers together. The argument's premise is that life is improbable under brute fact alone, and in the model the two differ. This is arithmetic inside the model and not a verdict on the objection's other parts.

**Prior needed.** The script also reports, for each cell, the prior on design at which its posterior is one half when the other three share the rest equally. As f goes to zero it is 0.25 with d = 1, m = 1 and q = f, 0.4 with d = 1 and m = q = 1, and 0.97 with d = 0.01, m = 1 and q = f. At f = 0.38 the three are 0.37, 0.44 and 0.98.

**What it does not show.** It does not say which reading of m, d or q is right. That is what the four likelihood hypotheses are for. Equal priors are a convention and nobody's view, and every figure above changes with them. The values 1 and f are the ends of each reading and an assessor may sit between them. The model takes the four answers as exclusive and exhaustive, as the ledger declares them, and it uses one piece of evidence. Evidence that separates design from a multiverse, such as [whether a constant is typical of what observers would see](r-martel-lambda-likely.md), is not in it. The likelihood under brute fact [may be undefined](r-landsman-flat-measure.md), in which case the model has nothing to say about that answer.
