---
id: r-flag-2024-strange-sigma-term
kind: record
question: q-purpose-optimal-blackholes
statement: "The FLAG Review 2024 gives lattice averages for the strange sigma term of the nucleon of 41.0 MeV with an error of 8.8 for four flavours of sea quarks, taken from one calculation, and of 44.9 MeV with an error of 6.4 for three flavours, a weighted average of seven calculations whose error it enlarged by about a tenth because they scatter. The single results its two tables give in MeV run from 16 to 105. The value of 45.6 MeV with an error of 6.2 from ETM 19 is listed and is not among the results the review says satisfy its criteria for four flavours."
evidence:
  - source: flag2024
    locator: "Section 10.4.4, p. 273, equations 446 and 447; Table 71, p. 268; Table 72, p. 271; page numbers of the arXiv PDF, version 3"
    quote: "This gives our result for four flavours, which is unchanged since the last FLAG report"
created: {session: 20261224-e9c2cd, by: founder, date: 2026-12-24}
checks:
  - type: source-verified
    result: pass
    of: se16183b11
    session: 20261224-e9c2cd
    by: founder
    date: '2026-12-24'
    fresh_context: true
    note: Fresh-context fact-checker fetched arXiv 2411.04268 version 3 itself, read pp. 267 to 275 and rendered Tables 71 and 72 to images. Both averages, the seven results, the range 16 to 105 and the ETM 19 row match, quote word for word on p. 273. Versions 1 and 2 give the same numbers under other equation and reference numbers. The source note gave 438 pages for a file of 437 and was corrected, and a second citation of reference 1037 on p. 270 was added to the body after the reading. Journal page not opened.
---

Why it is here. In [the sixth calculation on the strange quark mass](c-njl-strange-quark-mass-limit.md) the sign of the response of the neutron star mass limit turns at a strange content of the nucleon of 27 to 61 MeV. The ledger held two values, [45.6 MeV](r-alexandrou-strange-sigma-term.md) and [21 MeV](r-shanahan-hyperon-sigma-terms.md). This is the averaging group's own summary of the lattice results. It was opened after the planned numbers of that calculation were seen.

The averages (Section 10.4.4, p. 273). For four flavours: "for Nf = 2 + 1 + 1 MILC 12C (hybrid) and BMW 20A satisfy the quality criteria, however, the latter is a preprint and is not considered for averaging." The matrix element of MILC 12C is multiplied by the group's average for the strange quark mass. "This gives our result for four flavours, which is unchanged since the last FLAG report", equation 446: 41.0(8.8) MeV. For three flavours: "we perform a weighted average of BMW 11A (FH), MILC 12C (hybrid), Junnarkar 13 (FH), BMW 15 (FH), χQCD 15A (direct), RQCD 22 (FH) and Mainz 23 (direct)", with the statistical errors of two pairs of studies taken as fully correlated. Equation 447: 44.9(6.4) MeV, "where the error has been increased by around 10% because" the weighted average has a chi-squared per degree of freedom of 1.2317. The PDF text prints the symbols of that phrase as "χ2 /dof = 1.2317".

The single results (Table 71, p. 268, direct and hybrid approach. Table 72, p. 271, Feynman-Hellmann approach). In MeV: ETM 19 45.6(6.2), Mainz 23 28.6(9.3), JLQCD 18 17(18)(9), χQCD 15A 40.2(11.7)(3.5), MILC 09D 59(6)(8), RQCD 22 16 with errors of plus 58 and minus 68, BMW 15 105(41)(37), Junnarkar 13 48(10)(15), BMW 11A 67(27) with a further error of plus 55 and minus 47. Two are given in other units: MILC 12C as 0.44(8)(5) and 0.637(55)(74) times the strange quark mass for four and three flavours, and BMW 20A as 0.0577(46)(33) times the nucleon mass. ETM 19 is the paper of [the ledger's record of 45.6 MeV](r-alexandrou-strange-sigma-term.md): the review's reference 989, arXiv 1909.00485. Its row in Table 71 carries one red square.

Why the number is hard (p. 272). "This quantity is difficult to access via the Feynman-Hellmann method since in most simulations the physical point is approached by varying the light-quark mass, keeping ms approximately constant." And: "it is hard to resolve a small slope with respect to ms. Such problems are illustrated by the large uncertainties in the results from BMW 11A and BMW 15."

The other value in the ledger. The paper of [the record of 21 MeV](r-shanahan-hyperon-sigma-terms.md) is the review's reference 1037. The review cites it on p. 272 among works that "fit to the whole baryon octet and apply SU(3) flavour-symmetry constraints". It also names it on p. 270, among six references: "For details of earlier works (published before 2014) with at least one red square [878, 897, 964, 1035–1037] and all Nf = 2 [718, 896] works we refer the reader to the FLAG 21 report." So the review counts it among works with at least one red square. It is in neither table and in no average. The report of 2021 was not opened.

The review's own caution (p. 274). "We caution the reader that as more results for both σπN and σs become available the averages may change."

Limits. These are averages of lattice calculations only, by the group's own criteria. The review compares the light-quark sigma term with analyses of pion-nucleon scattering in its Figure 46 and gives no such comparison for the strange one. Determinations of the strange sigma term that do not come from the lattice were not looked for here. The four-flavour average rests on a single calculation.

Not opened: the journal version, on a host this session cannot reach. The single papers behind the tables were not opened, except the one the ledger already holds.
