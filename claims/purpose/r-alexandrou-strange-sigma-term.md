---
id: r-alexandrou-strange-sigma-term
kind: record
question: q-purpose-optimal-blackholes
statement: Alexandrou and colleagues (2020) report, from lattice quantum chromodynamics with gauge ensembles simulated at approximately the physical value of the pion mass, a strange sigma term of the nucleon of 45.6 MeV with an error of 6.2 and a light-quark sigma term of 41.6 MeV with an error of 3.8. They quote as final values those of an ensemble that includes strange and charm quarks in the sea.
evidence:
- source: alexandrou2020
  locator: Abstract, as shown on the arXiv listing
  quote: In addition, we extract the nucleon $\sigma$-terms and find for the light quark content $\sigma_{\pi N}=41.6(3.8)$~MeV and for the strange $\sigma_{s}=45.6(6.2)$~MeV.
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks:
  - type: source-verified
    result: fail
    of: s439f7328b
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: 'Fresh-context subagent opened the listing and the PDFs of arXiv 1909.00485 versions 1 and 2. The abstract, the quote, the year and the journal reference match the listing. The numbers are also in the full text, Table XII. Fail on the author count only: the listing''s author field has seven names, but both PDFs print eight, with J. Finkenrath fourth, so ''six co-authors'' in the statement and the citation both omit one author.'
  - type: source-verified
    result: pass
    of: s867e695f2
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: 'Fresh-context subagent, after the correction of the author count, opened the arXiv listing of 1909.00485 and the PDFs of versions 1 and 2. The quote is verbatim in the listing''s abstract. Both sigma terms with their errors, ''approximately physical value of the pion mass'', the sentence on the final ensemble, the eight authors in the order of the title page, the year, the journal reference, the DOI and the URL match, and Table XII repeats both values. Judgment calls: the year and the journal reference come from the listing''s journal-reference field; the title in the citation follows the listing, while the title page prints ''tensor, and scalar''. The journal page is on a blocked host, so the journal''s own author list is unconfirmed.'
---

Why it is here. The kaon condensation model of [Thorsson, Prakash and Lattimer (1994)](r-thorsson-kaon-model-thresholds.md) has one coupling that its authors could not fix, and they bracket it between a value for a proton without strangeness and a value for a proton with a great deal of it. c-kaon-strange-quark-mass-limit found that the sign of its result follows that coupling. A direct calculation of the nucleon's strangeness content says where in the bracket nature sits.

The mapping is this project's reading and not a statement of either paper. The 1994 paper writes that the strange quark mass times the derivative of the proton mass with respect to it equals minus twice the sum of its second and third coefficients times the strange quark mass, and that this equals the strange quark mass times the proton's strange scalar density. That product is what the lattice paper calls the strange sigma term. With the 1994 paper's second coefficient times the strange quark mass at 134 MeV, a strange sigma term of 45.6 MeV puts the third coefficient times the strange quark mass at -134 - 45.6/2 = -156.8 MeV, and the quoted error moves that by 3.1 either way. The 1994 paper's weakest value is -134, the one this ledger calls the stronger is -222, which is the paper's middle value, and the upper end of its bracket is -310. So on this one determination the coupling lies about a quarter of the way from the weakest value to the stronger one and about an eighth of the way to the end of the bracket.

What limits it. The statement rests on the abstract. A fresh-context checker opened the full text and reports that its Table XII gives the same two values for the final ensemble, and the author then opened the PDF for the title page and the two values. This is one lattice collaboration with one final ensemble, and other determinations of the same quantity exist that were not opened and may differ. The mapping uses a lowest-order relation of the 1994 model.

A later value exists and is lower. The second fresh-context checker reported it and the author then opened the arXiv listing to confirm: a paper of December 2024 by a partly different set of authors from the same group (arXiv 2412.01535, listing and abstract only) gives 30 MeV with an error of 17 for the strange sigma term, from three ensembles with a continuum extrapolation. Its range runs from a coupling close to the weakest value up to the value used here. It is not entered as a record. Whoever continues should enter it and decide which of the two the calculation should use.

A first version of this record said six co-authors, following the author field of the arXiv listing. The title page of the paper has eight authors. The check that found this is recorded as a fail and the statement and the citation were corrected.
