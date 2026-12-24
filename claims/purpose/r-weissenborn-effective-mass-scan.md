---
id: r-weissenborn-effective-mass-scan
kind: record
question: q-purpose-optimal-blackholes
statement: Weissenborn, Chatterjee and Schaffner-Bielich (2012) derive the nucleon couplings of their mean field model from the saturation properties of nuclear matter, with a density of 0.153 per cubic fm, a binding energy of 16.3 MeV and an asymmetry coefficient of 32.5 MeV, and vary the effective nucleon mass from 0.55 to 0.8 and the compression modulus from 200 to 300 MeV. At an effective mass of 0.8 they report maximum masses of 1.87 to 2.01 solar masses for stars of nucleons and about 1.39 to 1.63 with hyperons.
evidence:
  - source: weissenborn2012
    locator: "Section 3.1, pp. 6 to 7; Figure 7, p. 17; Section 4.2, pp. 18 to 19; pages of the PDF of arXiv version 3"
    quote: We see that the maximum masses for the nucleonic case (upper bunch of curves) show a strong dependence on the effective nucleon mass
created: {session: 20261223-116603, by: founder, date: 2026-12-23}
checks:
  - type: source-verified
    result: pass
    of: sd370cfe50
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: Fresh-context subagent opened arXiv 1111.6049 version 3, 25 pages. Quote is word for word on p. 18. The saturation values and the analytic derivation are on p. 6, the range 0.55 to 0.8 on p. 7 and p. 18, the five compression moduli in the key of Figure 7 on p. 17, and 1.87-2.01 and about 1.39-1.63 on p. 18. The hyperon range belongs to the model without the phi, which the statement leaves unsaid and the body now says. Four slips in the body were reported and corrected. Journal version not opened.
---

Why it is here. [The fourth calculation](c-hyperon-strange-quark-mass-limit.md) needs a nucleon part stiff enough for a star of hyperons to reach the heaviest measured masses. No published table of such a set has been opened in this ledger. This paper builds a whole family of nucleon parts from the saturation properties and prints highest masses at both ends of the family, so the calculation can build the same family and test itself at the end it can run. [Another record](r-weissenborn-hyperon-phi-model.md) covers the paper's model and its hyperon couplings.

The procedure. Section 3.1, p. 6: the five nucleon parameters "are determined from the saturation properties of nuclear matter in an analytic way", from the saturation density, the binding energy per baryon, the effective nucleon mass, the compression modulus and the asymmetry coefficient. Three are held at 0.153 per cubic fm, -16.3 MeV and 32.5 MeV. The other two are the ones varied. The same page gives GM1 as the member with a compression modulus of 300 MeV and an effective mass of 0.7, and GM3 as the one with 240 MeV and 0.78. P. 7 gives the range of the effective mass as 0.55 to 0.8. The key of Figure 7 on p. 17 lists compression moduli of 200, 225, 250, 275 and 300 MeV.

The numbers. Section 4.2, p. 18: for stars of nucleons the highest masses "drop from 2.88" solar masses at an effective mass of 0.55 "to 1.87-2.01" at 0.8, and at 0.8 the compression modulus makes a difference of "about 0.1". With hyperons and without the phi "the maximum masses range from 2.0-2.1" at 0.55 "to about 1.39-1.63" at 0.8. So the numbers with hyperons in this record's statement belong to the model without the phi, which the statement does not say. With the phi they run from 2.4 at about 0.55 to 1.6 at about 0.8. The summary on p. 21 gives the two ranges in words, a compression modulus of 200 to 300 MeV and an effective mass of 0.55 to 0.8, and names the model for each set of numbers. P. 19: without the phi the pulsar mass of 1.97 ± 0.04 is reached with hyperons only for an effective mass of 0.6 or less, with the phi for 0.7 or less.

What the paper leaves open, and how the calculation reads it. The text gives the masses at 0.8 as ranges over the compression modulus and does not say which end belongs to which value. The calculation sets 1.87 and 1.39 beside its results for 200 MeV and 2.01 and 1.63 beside those for 300 MeV. For stars of nucleons p. 19 supports this: above an effective mass of 0.7 "a higher compression modulus then slightly stiffens the EoS". For stars with hyperons the text says nothing. The checker of this record read the colour key and the curves of Figure 7 and reports that the curve for 300 MeV is the upper one and the curve for 200 MeV the lower one in both bunches at 0.8. The author did not read the curves. Section 4.2, the caption of Figure 7 and the summary do not name the hyperon potentials of this part of the study. The calculation takes about -30 MeV for the Lambda, which p. 7 calls the best known hyperon potential, and the +30 MeV for the Sigma and -18 MeV for the Xi that the same page calls generally adopted. That choice is this project's. The paper offers another Xi depth: its Section 4.1.1 on p. 8 works with a fixed -28 MeV. Which of the two Figure 7 used is not stated. The numbers with hyperons carry the paper's own "about".

Two small things in the source. P. 18 calls the difference the compression modulus makes at 0.8 "about 0.1" and p. 21 calls it less than 0.1, while the printed 1.87 and 2.01 differ by 0.14. And the model's Lagrangian has one more term, a self-interaction of the vector field (equation 3, p. 4), whose constant is not among the five of Section 3.1 and whose value for the family is not given. The calculation has no such term. Its masses for the nine cases set beside this paper come out within −0.004 to +0.029 of the printed ones without it.

Not opened: the journal version, Nucl Phys A 881:62, whose host is not reachable from this environment. The pages above are those of the arXiv PDF.
