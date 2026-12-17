---
id: r-hsu-zee-cmb-capacity
kind: record
question: q-agency-message
statement: Hsu and Zee argued that a creator could encode a message of up to about 100,000 bits in the cosmic microwave background.
evidence:
- source: hsu2006
  locator: arXiv version 3, p. 2, the sentence after Eq. (3)
created:
  session: 20261217-seed
  by: founder
  date: '2026-12-17'
checks:
  - type: source-verified
    result: pass
    of: sbf3872650
    session: 20261217-seed
    by: founder
    date: '2026-12-17'
    fresh_context: true
    note: 'Fresh-context subagent, which had not seen the record being written, opened the arXiv PDF (physics/0510102, version 3) and matched, on p. 2 after Eq. (3): "Taking lmax ~ 10^4, we estimate no more that 10^5 bits of information can be encoded." The figure is an upper bound and is not in the abstract.'
  - type: source-verified
    result: pass
    of: sbf3872650
    session: 20261217-30d7f4
    by: founder
    date: '2026-12-17'
    note: Opened https://arxiv.org/pdf/physics/0510102 (v3), abstract and p. 2 after Eq. (3). The estimate is an upper bound of ten to the fifth bits for lmax about ten thousand. Rechecked the prior pass. Scott and Zibin, physics/0511135 p. 2, dispute the capacity. Footnote 8 in Hsu and Zee concerns measuring constants, so the body overextends that caveat to the spectrum. No withdrawal seen in arXiv history.
---

The figure is an upper bound. The paper adds that measuring the spectrum that accurately may be hard, so a real message would have to be shorter.
