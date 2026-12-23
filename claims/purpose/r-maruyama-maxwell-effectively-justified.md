---
id: r-maruyama-maxwell-effectively-justified
kind: record
question: q-purpose-optimal-blackholes
statement: Maruyama and five co-authors (2006) study the mixed phase at the first-order transition to charged kaon condensation with a density functional theory in a relativistic mean field model. They include the electric field, apply the Gibbs conditions and compute the density profiles of nucleons, electrons and condensed kaons. They write that charge screening is important and that they thereby show the Maxwell construction to be effectively justified.
evidence:
- source: maruyama2006
  locator: Abstract, p. 1; Section I, p. 2; Section IV A, p. 7; pages of the PDF of arXiv version 2
  quote: Importance of charge screening effects is elucidated and thereby we show that the Maxwell construction is effectively justified.
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks:
  - type: source-verified
    result: fail
    of: se235371de
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: Fresh-context subagent opened the listing and the PDF of arXiv nucl-th/0505063 version 2 (11 pages). Authors, title, journal reference and DOI are right and the quote is word for word in the abstract. The statement follows from the abstract. The locator is wrong in one part. The passage on p. 7 is in Section IV A (Charge screening effect) and not in Section III. The body overstates in saying the Maxwell construction is effectively what results. The paper says its curves lie between the two constructions and are more similar to the Maxwell one, with a structured mixed phase remaining.
  - type: source-verified
    result: pass
    of: s1e3ab3064
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: Fresh-context recheck after the failed check. The locator now names Section IV A for the passage on p. 7 and the checker confirmed it (heading of IV A on p. 6, IV B begins on p. 7). Six authors in order, journal reference and DOI match the arXiv listing, PDF of version 2 has 11 pages. The quote is word for word in the abstract and every clause of the statement is in the abstract. The earlier overstatement in the body is gone. Journal page not reachable. Three small corrections to the body were reported and applied after this check.
---

Why it is here. [A 1999 paper](r-glendenning-first-order-kaon.md) argues that the Maxwell construction is wrong for matter with two conserved charges and that the Gibbs conditions should be used. The ledger has the same model computed both ways, and the two give different answers about the strange quark mass: [mixed signs with the Maxwell construction](c-kaon-strange-quark-mass-limit.md) and [one sign with the Gibbs conditions in bulk](c-kaon-gibbs-strange-quark-mass-limit.md). Which construction is nearer to real matter therefore matters. This paper is by other authors, comes later and says that once the electric field between the two phases is taken into account the result is closer to the Maxwell construction. Its own words on p. 7 are that the curves of its full calculation "lie between “Gibbs” and “Maxwell”" and that the full calculation "is more similar to the one given by the Maxwell construction". The paper does not say more similar than what. That it means than to the bulk Gibbs curve is this project's reading. A mixed phase with structure remains: on p. 5 droplets begin to appear above 0.41 baryons per cubic femtometre and the mixed phase disappears above 0.74, so the Maxwell construction is not recovered exactly.

What it says about chiral models. On p. 2 the authors explain their choice of model: "we will exploit here a non-chiral model since the bulk calculations performed within chiral models do not allow the mixed phase", citing three reference numbers that cover four papers. The same is said again near the end of the paper. [One of the three references is a study of the 1994 model itself](r-kubis-gibbs-not-possible-chiral.md) and [another is by a group that includes two of that model's authors](r-pons-gibbs-depends-on-interaction.md). This sentence is how this project learned of both.

What it does not say. It works in a relativistic mean field model and not in the chiral model of the ledger calculations. It says nothing about the strange quark mass. "Effectively justified" is the authors' phrase and is a statement about their model. Only the abstract, the passages named in the locator, the two passages on chiral models and the sentences on p. 5 quoted above were read by the author. The body of the paper was not studied.
