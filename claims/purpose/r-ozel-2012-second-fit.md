---
id: r-ozel-2012-second-fit
kind: record
question: q-purpose-optimal-blackholes
statement: Özel and colleagues (2012) give a second fit for the accreting and slow pulsars, the class their abstract describes as believed to be near their birth masses. Using their own analytic mass estimates in place of the numerical results of Rawls and colleagues, they find most likely values of 1.24 solar masses for the central mass and 0.20 for the dispersion. They write that the central mass remains unchanged but the dispersion becomes less constrained and is even statistically consistent with that of double neutron stars. The class is six eclipsing X-ray pulsars and two slow pulsars.
evidence:
- source: ozel2012
  locator: Abstract; Section 3.1, p. 10, for the make-up of the sample; Section 3.1.2, p. 12; category IV (eclipsing X-ray pulsars), p. 7, with Table 6, p. 8; caption of Figure 5, p. 9, for the two slow pulsars; arXiv version 2
  quote: the dispersion becomes less constrained and is even statistically consistent with that of double neutron stars
created:
  session: 20261223-116603
  by: founder
  date: '2026-12-23'
checks:
  - type: source-verified
    result: fail
    of: s45dfefd18
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: 'Fresh-context subagent opened the arXiv listing of 1201.1006 and the PDF of version 2. One clause fails: the statement says the abstract describes the class as near their birth masses, where the abstract says ''which are all believed to be near their birth masses'' and Section 3.1.2 says ''likely to be''. The hedge was dropped. Everything else matches: 1.24 and 0.20 and the quote on p. 12, the sample on p. 10, the six eclipsing pulsars on p. 7 with Table 6 on p. 8, and the two slow pulsars in the caption of Figure 5 on p. 9. Every page number in the locator is right.'
  - type: source-verified
    result: pass
    of: s454e18a35
    session: 20261223-116603
    by: founder
    date: '2026-12-23'
    fresh_context: true
    note: 'Fresh-context subagent opened the listing and the PDF of arXiv 1201.1006 version 2. The abstract reads ''which are all believed to be near their birth masses'', so the hedge an earlier check found missing is now kept. Page 12 gives 1.24, 0.20 and the quote verbatim; the sample is on p. 10, the six eclipsing pulsars on p. 7, Table 6 on p. 8 and the caption of Figure 5 on p. 9 names both slow pulsars. Judgment calls: the abstract does not use the label ''accreting and slow pulsars'', accepted because Section 3.1.2 gives the abstract''s 1.28 and 0.24 under that label; ''six and two'' is assembled, the paper prints no total. No journal page was opened.'
---

Found by a fresh-context checker of r-ozel-2012-birth-masses, which rests on the abstract alone, and then opened here in the full text.

Why it matters. c-black-hole-gain-lower-limit asks what share of neutron stars born would be black holes under a limit of 1.5 solar masses. The abstract's fit, a mean of 1.28 and a dispersion of 0.24, puts about 18 in 100 of this class above 1.5. This second fit puts about 10 in 100 there. Those two shares are this project's arithmetic on a normal curve and are in the calculation. The paper itself draws no such conclusion.

The class is small: eight objects. The masses of the six eclipsing pulsars carry errors of 0.12 to 0.36 solar masses in the paper's own analysis, and 0.05 to 0.36 in the column of the same table that gives the numerical results of Rawls and colleagues. A share above 1.5 read off a normal curve fitted to eight uncertain masses is a weak number on either fit.

The paper says the central mass "remains unchanged" between the two fits while printing 1.28 for one and 1.24 for the other. The record reports both as printed.
