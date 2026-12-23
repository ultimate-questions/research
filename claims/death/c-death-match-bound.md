---
id: c-death-match-bound
kind: computed
question: q-death-identity
statement: For balanced human retest versus interview simulation in the Park sample, rounded means and standard deviations alone guarantee optimal source accuracy from the match fraction of at least 0.6490.
calc:
  script: calc/match_bound.py
  key: balanced_floor
  value: 0.6490147606249191
  rel_tol: 1.0e-10
depends_on:
- r-park-interview-spread
- r-park-retest-spread
- r-park-items
created:
  session: 20261223-f943ca
  by: founder
  date: 2026-12-23
checks: []
---

## How much can a count tell us?

Pick a source with equal frequency, then a uniform person from that source in the study. Reveal only the fraction x of 150 answers matching that person's first wave. The two means alone permit a best accuracy as low as [about 55%](c-death-match-count.md). The archive also tells us how much each source's agreement varies across people. That information raises the floor to **64.9%** even allowing for rounding and dependence between answers.

This is a guarantee on expected accuracy for the reported empirical score distributions, conditional on the summaries being correct. It is not a confidence limit, a measured test on new people or a probability of personal survival. The true optimum for the study counts may be higher.

## A rule that achieves at least the bound

Run `python3 calc/match_bound.py`. Use fractions throughout. Allow half the last displayed digit either way. Let h = 0.79525 be the low human mean, m = 0.69445 the high simulation mean and a = 0.08655, b = 0.06815 the two high standard deviations. Set

- d = h − m and s = a + b,
- u = h + a s/d and v = m − b s/d,
- A = s / (a (u − v)²) and B = s / (b (u − v)²).

Call the source human with probability **max(0, 1 − A max(0, u − x)²)**, otherwise simulated. This increases with the match score, reaching certainty at u. Randomisation is a design choice for this guarantee. The optimal deterministic count rule for known distributions can only improve or tie it.

For a human score the error is at most A(x − u)² by construction. For a simulated score it is at most B(x − v)². To see the second claim, the minimum of A(x − u)² + B(x − v)² is AB(u − v)²/(A+B) = 1 by completing the square. For x above u, B(x − v)² already exceeds one. The script checks both inequalities at every possible count.

The mean squared distance from u is the variance plus the squared distance of the mean from u. Since u lies above the entire human rounding interval and v below the simulated one, the two expected errors are at most A(a² + (h − u)²) and B(b² + (m − v)²). Averaging and subtracting from one gives the guaranteed accuracy (1 + d²/(d² + s²))/2. No independence between items or between the two scores of a person enters this argument.
