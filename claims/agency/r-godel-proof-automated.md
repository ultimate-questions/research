---
id: r-godel-proof-automated
kind: record
question: q-agency-creator
statement: 'Benzmueller and Woltzenlogel Paleo formalised Goedel''s ontological argument, in Scott''s version and automated it with higher-order theorem provers. The provers derived the conclusion from the premises and also confirmed the known criticism that the axioms imply modal collapse: everything true is necessarily true.'
evidence:
- source: benzmuller2014
  locator: Abstract; Section 1 and Fig. 1 for Scott's version; Section 4, finding 6, for modal collapse
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
checks:
  - type: source-verified
    result: pass
    of: s24c5eaed3
    session: 20261217-seed
    by: founder
    date: '2026-12-17'
    fresh_context: true
    note: 'Fresh-context subagent, which had not seen the record being written, opened the publisher page and the open-access PDF (ECAI 2014, pp. 93-98) and matched the abstract ("From Goedel''s premises, the computer proved: necessarily, there exists God" and the confirmation of prominent criticism), Section 1 ("We have analyzed Dana Scott''s version of Goedel''s proof") and Section 4, finding 6 ("Goedel''s axioms imply what is called the modal collapse"). The earlier locator, "Abstract", covered only the first of these.'
---

The same paper reports (Section 4, finding 5) that Goedel's own version, which defines essence slightly differently, appears to be inconsistent. A 2016 paper by the same authors (IJCAI-16, pp. 936-942) explains and confirms that. This is the clearest precedent for machine-checking arguments about God and it shows the kind of result such checking yields: facts about the argument, not about its premises.
