---
id: r-thorsson-kaon-condensate-masses
kind: record
question: q-purpose-optimal-blackholes
statement: Thorsson, Prakash and Lattimer (1994) study kaon condensation in neutron stars in a model where the kaon-nucleon sigma term is proportional to the strange quark mass through a coefficient tied to the poorly known strangeness content of the proton. They find a critical density of 2.30 to 4.95 times nuclear density and write that a larger sigma term lowers the threshold. Their tabulated maximum masses are 1.405 to 1.953 solar masses without a condensate and 0.877 to 1.782 with one at the weakest coupling considered. They call the maximum mass only slightly sensitive to the coupling.
evidence:
- source: thorsson1994
  locator: Section 2 (sigma term and critical density); Section 3; Tables 6 and 7; TeX source of arXiv version 1
  quote: It is somewhat surprising that the maximum mass is only
created:
  session: 20261223-ccb977
  by: founder
  date: '2026-12-23'
checks:
  - type: source-verified
    result: pass
    of: s09a2c0011
    session: 20261223-ccb977
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: Fresh-context subagent opened the arXiv listing and the TeX source of nucl-th/9305006 v1 (no PDF exists for it). Sections 2.1, 2.3 and 3.2 and Tables 1, 6 and 7 support every number in the statement and the quote is exact. The sigma term is the strange quark mass times a sum of three coefficients of which one is tied to the strangeness content, so 'through a coefficient' is loose. The figures were not rendered. The erratum, Nucl Phys A574:851, and the publisher page could not be opened. Three errors in the body were reported and corrected afterwards.
---

A source by other authors than the proposer and than the 2008 letter, for the step the neutron star test rests on. It is not independent of the line of work the proposal used: it says it improves and extends an analysis by Brown and co-workers and thanks Brown and Rho. Two of its authors wrote the review in r-lattimer-prakash-two-solar-mass, which cites this paper for kaon-condensed stars of 2 solar masses. Read as the TeX source of the arXiv version. The figures were not rendered, so the figure that review cites was not seen.

What it supports. A condensate lowers the maximum mass: at the same stiffness of nuclear matter the tabulated maximum falls by between 0.1 and 0.6 solar masses. The paper says that even the smallest coupling permitted in the model "has large consequences" and that the maximum masses "are considerably reduced".

What it adds. The tabulated maximum with a condensate reaches 1.78 for the stiffest nuclear matter in the tables. Read against the proposal, and this is the project's inference since the paper does not discuss a limit of 1.5, the limit the proposal used was one choice inside a range. The mirror point: no star with a condensate in these tables exceeds 1.78, which is far below the 1.937 ± 0.014 measured by radio timing. The tables stop at one stiffness of nuclear matter and the review cited above says a figure of this paper, not rendered here, shows such stars at 2 solar masses.

On the strange quark mass. The quantity the paper varies is a product of a coefficient and the strange quark mass, and it varies it to cover the unknown strangeness content of the proton. It does not vary the strange quark mass itself and does not say which way a lighter strange quark would move the threshold. In the model's formulas one of the two attractive terms that drive condensation is proportional to the strange quark mass and the other is not, and the kaon's own mass also falls when that quark is lighter. So this paper shows that the strange quark mass enters the condition for condensation. It does not confirm the proposer's statement that a lighter strange quark produces a condensate. Which effect wins was later computed from the paper's own formulas in c-kaon-strange-quark-mass-limit, which is this project's calculation and not a result of the paper.

A third table gives maximum masses of 1.441 and 1.576 at a stronger coupling. For the strongest coupling the paper found no solution it accepts at any stiffness in its tables and does not consider that case further.

Later work bears on it. [A 1995 paper of which this paper's first author is a co-author](r-pandharipande-kaon-threshold.md) finds that correlations raise the threshold, possibly beyond the densities of stable neutron stars. A fresh-context checker reports a 1998 paper arguing that the construction this paper uses for its softer cases fails to assure equilibrium. That paper was not opened here.
